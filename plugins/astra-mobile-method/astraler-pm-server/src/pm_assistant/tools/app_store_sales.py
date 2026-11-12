"""App Store Connect Sales Reports — Phase 1c of docs/plans/app-store-connect.md.

GET /v1/salesReports returns one gzipped TSV per (type, subtype, frequency, date). Needs a Team
key (Apple docs, Sales and Finance) with Admin, Sales and Reports, or Finance, plus the team's
vendor number. Finance reports are out of scope on purpose (plan, Phase 1c).

Two rules this module enforces rather than leaves to the reader:
  - **Money is summed per currency.** A report mixes currencies row by row; adding proceeds in
    USD to proceeds in EUR gives a number that means nothing. Whenever a money column is summed,
    the currency column is added to the grouping.
  - **Proceeds here are Apple's pre-adjustment figure.** Refunds, tax and currency conversion are
    only final in finance reports, so the result is labelled "proceeds per Apple Sales Reports".

Parameters follow asc-cli (github.com/rudrankriyam/App-Store-Connect-CLI, MIT),
internal/asc/analytics.go and internal/cli/analytics/analytics_sales.go: types SALES,
PRE_ORDER, NEWSSTAND, SUBSCRIPTION, SUBSCRIPTION_EVENT; subtypes SUMMARY, DETAILED; frequency
DAILY, WEEKLY, MONTHLY, YEARLY; report version 1_0 (default), 1_1, 1_3 — but Apple had moved subscription reports to 1_4 by
2026-09-22, so the version is not a fixed list: on Apple's "latest version for this report is X"
the request is retried once with X. Code written fresh.

Verified 2026-09-22 against real SALES, SUBSCRIPTION and SUBSCRIPTION_EVENT reports of two teams
(Account 1, then Kainsuite), read-only. Real reports caught what synthetic rows didn't:
  - all-empty text columns passing as numeric; the 1_4 version; Units mixing product types;
  - prices are per unit (Apple: "Developer Proceeds (per unit)"), so they are multiplied by Units;
  - a refund row has negative Units AND a negative Customer Price, so price × Units uses the
    price's size and the units' sign — otherwise a refund adds to spend;
  - in SALES an in-app purchase row's Apple Identifier is the purchase's own id; its app is only
    in Parent Identifier, as the app's SKU. Filtering by app id alone drops every IAP row.
"""

import csv
import datetime as dt
import gzip
import io
import json
import logging
import os
import re
from typing import Any

import httpx
from fastmcp import FastMCP

from pm_assistant.tools.app_store_connect import API_BASE, CREDENTIALS_FILE, _data_dir, _explain_http_error, _load_credentials, _token

logger = logging.getLogger("pm-assistant.app_store_sales")

TYPES = {"SALES", "PRE_ORDER", "NEWSSTAND", "SUBSCRIPTION", "SUBSCRIPTION_EVENT"}
SUBTYPES = {"SUMMARY", "DETAILED"}
FREQS = {"DAILY", "WEEKLY", "MONTHLY", "YEARLY"}
VERSION_RE = re.compile(r"^\d+_\d+$")
LATEST_RE = re.compile(r"latest version for this report is (\d+_\d+)", re.I)
# Per-unit prices, never summed (Apple, Summary Sales Report: "Developer Proceeds (per unit)",
# "Customer Price: The price per unit billed"; Subscription Report: "The proceeds for each
# subscription"). In SALES they are multiplied by Units; in SUBSCRIPTION they are dropped.
PER_UNIT = ("Developer Proceeds", "Customer Price")
APP_ID_COLUMNS = ("Apple Identifier", "App Apple ID", "Apple ID")
# Numeric-looking columns that are labels or durations, not counts. Named narrowly: "Grace Period" and
# "… Offer Code Subscriptions" in the subscription report ARE counts.
NOT_MEASURES = re.compile(r"(identifier|\bid\b|date|version|sku|country code|promo code|consecutive paid periods|days|duration)", re.I)
DAILY_ONLY = {"SUBSCRIPTION", "SUBSCRIPTION_EVENT"}  # Apple publishes these daily only
MONEY = re.compile(r"(proceeds|customer price)", re.I)  # not "Active Standard Price Subscriptions"


def _vendor(explicit: str) -> str | None:
    if explicit.strip():
        return explicit.strip()
    if os.environ.get("ASC_VENDOR_NUMBER"):
        return os.environ["ASC_VENDOR_NUMBER"].strip()
    path = _data_dir() / CREDENTIALS_FILE
    if path.exists():
        try:
            v = json.loads(path.read_text()).get("vendorNumber")
            return str(v).strip() if v else None
        except (ValueError, OSError):
            return None
    return None


def _default_date(freq: str) -> str | None:
    today = dt.date.today()
    if freq == "DAILY":
        return (today - dt.timedelta(days=2)).isoformat()
    if freq == "WEEKLY":   # Apple's weeks end on Sunday; the last complete one
        last_sunday = today - dt.timedelta(days=today.weekday() + 1)
        return last_sunday.isoformat()
    if freq == "MONTHLY":
        first = today.replace(day=1)
        return (first - dt.timedelta(days=1)).strftime("%Y-%m")
    return None


def _num(v: str) -> float | None:
    try:
        return float(v.replace(",", "")) if v.strip() else 0.0
    except ValueError:
        return None


def _filter_app(rows: list[list[str]], header: list[str], app_col: str, app_id: str) -> tuple[list[list[str]], str | None]:
    """The app's own rows, plus — in SALES — its in-app purchases, which point to it by SKU in Parent Identifier."""
    ai = header.index(app_col)
    own = [r for r in rows if r[ai].strip() == app_id]
    if "Parent Identifier" not in header or "SKU" not in header:
        return own, None
    si, pi = header.index("SKU"), header.index("Parent Identifier")
    skus = {r[si].strip() for r in own if r[si].strip()}
    if not skus:
        return own, ("No row carries this app's own id in this period, so its SKU is unknown and its in-app "
                     "purchases (listed under the SKU in Parent Identifier) could not be included.")
    ids = {id(r) for r in own}
    return own + [r for r in rows if id(r) not in ids and r[pi].strip() in skus], None


def aggregate(rows: list[list[str]], header: list[str], app_id: str, group_by: list[str], top: int) -> dict[str, Any]:
    notes = []
    skipped = sum(1 for r in rows if len(r) != len(header))
    rows = [r for r in rows if len(r) == len(header)]
    if skipped:
        notes.append(f"{skipped} rows had the wrong number of columns and were left out.")
    app_col = next((c for c in APP_ID_COLUMNS if c in header), None)
    if app_id:
        if not app_col:
            return {"error": f"This report has no app id column (looked for {list(APP_ID_COLUMNS)}); omit app_id.", "columns": header}
        rows, warn = _filter_app(rows, header, app_col, app_id)
        if warn:
            notes.append(warn)
    def is_measure(i: int, c: str) -> bool:
        # Every non-empty value numeric AND at least one of them present: an all-empty text column
        # (offer names, cancellation reasons on a quiet day) otherwise passes as "numeric".
        vals = [r[i].strip() for r in rows if r[i].strip()]
        return not NOT_MEASURES.search(c) and bool(vals) and all(_num(v) is not None for v in vals)
    measures = [c for i, c in enumerate(header) if is_measure(i, c) and c not in PER_UNIT]
    has_units = "Units" in header
    derived = [c for c in PER_UNIT if c in header and has_units]
    measures += [f"{c} × Units" for c in derived]
    money = [m for m in measures if MONEY.search(m)]
    currency_cols = [c for c in header if "currency" in c.lower()]
    dims = list(group_by)
    added = [c for c in currency_cols if money and c not in dims]
    dims += added
    unknown = [d for d in dims if d not in header]
    if unknown:
        return {"error": f"Unknown column(s) {unknown}.", "columns": header}
    base = measures[:len(measures) - len(derived)]
    di, mi = [header.index(d) for d in dims], [header.index(m) for m in base]
    ui, pi = (header.index("Units") if derived else -1), [header.index(c) for c in derived]
    ci = header.index("Customer Price") if "Customer Price" in header else -1
    groups: dict[tuple[str, ...], list[float]] = {}
    for r in rows:
        # Apple leaves a currency as a single space where there is no money (free downloads, updates).
        acc = groups.setdefault(tuple(r[i].strip() or "(none)" for i in di), [0.0] * len(measures))
        units = (_num(r[ui]) or 0.0) if derived else 0.0
        # Apple: Units "A value of 0 may indicate a partial refund" — the row carries the refunded price
        # with Units 0, so count it once, as money going out.
        if derived and units == 0 and ci >= 0 and (_num(r[ci]) or 0.0) < 0:
            units = -1.0
        for k, i in enumerate(mi):
            acc[k] += _num(r[i]) or 0.0
        for j, c in enumerate(derived):
            # Size from the price, sign from the units: a refund row has Units -1 and Customer Price -0.99,
            # and multiplying the two as given would add the refund to spend (Apple: "Negative values
            # indicate refunds" on both fields).
            acc[len(mi) + j] += abs(_num(r[pi[j]]) or 0.0) * units
    first = next((k for k, m in enumerate(measures) if not MONEY.search(m)), 0)
    ordered = sorted(groups.items(), key=lambda kv: -kv[1][first] if measures else 0)
    dropped = [c for c in PER_UNIT if c in header and not has_units]
    if dropped:
        notes.append(f"{dropped} are the price of each subscription, not totals, so they are not summed. "
                     "This report is a snapshot of subscriptions active on the date — it is not revenue for the period.")
    if "Subscribers" in measures:
        notes.append("Apple fills 'Subscribers' only for rows representing more than 3 subscriptions, so its sum undercounts.")
    if "Product Type Identifier" in header and "Product Type Identifier" not in dims and "Units" in measures:
        notes.append("Units mixes product types (first-time downloads, updates, in-app purchases…) unless grouped by "
                     "Product Type Identifier — see Apple's product type identifier table for what each code means.")
    if "Event" in header and "Event" not in dims:
        notes.append("Quantity adds up every kind of event (trial starts, renewals, cancellations, refunds…). "
                      "Group by Event before reading it.")
    return {"rows_in_report": len(rows), "warnings": notes or None, "app_column": app_col, "columns": header, "group_by": dims,
            "currency_added_to_grouping": added or None, "measures": measures,
            "groups": len(groups), "rows": [{**dict(zip(dims, k)), **{m: round(v[j], 2) for j, m in enumerate(measures)}}
                                             for k, v in ordered[:max(1, top)]],
            "truncated_to_top": len(groups) > max(1, top)}


def register_app_store_sales_tools(mcp: FastMCP) -> None:
    """Register App Store Connect Sales Reports tools."""

    @mcp.tool()
    def fetch_app_store_sales_report(
        report_type: str = "SALES",
        subtype: str = "SUMMARY",
        frequency: str = "DAILY",
        report_date: str = "",
        app_id: str = "",
        group_by: str = "",
        version: str = "1_0",
        vendor_number: str = "",
        top: int = 50,
    ) -> str:
        """Download one App Store Sales Report and return it aggregated.

        SALES: units and proceeds by product, country, device. SUBSCRIPTION: active subscriptions.
        SUBSCRIPTION_EVENT: trial starts, conversions, renewals, cancellations. Money is always summed per
        currency, and proceeds are Apple's pre-adjustment figure — call them "proceeds per Apple Sales
        Reports", never revenue received. Needs a Team key with Admin, Sales and Reports or Finance, and the
        team's vendor number (argument, ASC_VENDOR_NUMBER, or "vendorNumber" in app-store-connect.json).

        Args:
            report_type: SALES (default), SUBSCRIPTION, SUBSCRIPTION_EVENT, PRE_ORDER, NEWSSTAND.
            subtype: SUMMARY (default) or DETAILED.
            frequency: DAILY (default), WEEKLY, MONTHLY, YEARLY.
            report_date: DAILY/WEEKLY YYYY-MM-DD (weekly = the Sunday that ends the week), MONTHLY YYYY-MM,
                YEARLY YYYY. Empty = the latest complete period.
            app_id: Keep only this app's rows (numeric App Store id), including its in-app purchases in SALES.
                Empty = every app in the team — never compare that total with one app's analytics.
            group_by: Comma-separated columns. The currency column is added whenever money is summed.
            version: Report format version, default 1_0. If Apple answers with a newer "latest version", the
                call is retried once with that version and says so.
            vendor_number: The team's vendor number, if not configured.
            top: Max groups returned.
        """
        t, s, f, v = report_type.upper(), subtype.upper(), frequency.upper(), version.strip() or "1_0"
        for val, ok, name in ((t, TYPES, "report_type"), (s, SUBTYPES, "subtype"), (f, FREQS, "frequency")):
            if val not in ok:
                return json.dumps({"error": f"{name} must be one of {sorted(ok)}, got '{val}'"})
        if t in DAILY_ONLY and f != "DAILY":
            return json.dumps({"error": f"Apple publishes {t} reports daily only; use frequency DAILY."})
        if not VERSION_RE.match(v):
            return json.dumps({"error": f"version looks like 1_0 or 1_4, got '{v}'"})
        vendor = _vendor(vendor_number)
        if not vendor:
            return json.dumps({"error": "No vendor number. It is on App Store Connect → Payments and Financial Reports, top left. "
                               "Pass vendor_number, set ASC_VENDOR_NUMBER, or add \"vendorNumber\" to app-store-connect.json."})
        date = report_date.strip() or _default_date(f)
        if not date:
            return json.dumps({"error": "report_date is required for YEARLY (YYYY)."})
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        params = {"filter[reportType]": t, "filter[reportSubType]": s, "filter[frequency]": f,
                  "filter[vendorNumber]": vendor, "filter[reportDate]": date, "filter[version]": v}
        headers = {"Authorization": f"Bearer {_token(creds)}", "Accept": "application/a-gzip"}
        retried_from = None
        try:
            with httpx.Client(timeout=120) as client:
                r = client.get(f"{API_BASE}/v1/salesReports", params=params, headers=headers)
                # Apple moves report formats forward (subscription reports were at 1_4 on 2026-09-22, past the
                # 1_3 asc-cli knows). Its 400 names the latest version; retry once with exactly that.
                if r.status_code == 400:
                    m = LATEST_RE.search(r.text)
                    if m and m.group(1) != v:
                        retried_from, v = v, m.group(1)
                        params["filter[version]"] = v
                        r = client.get(f"{API_BASE}/v1/salesReports", params=params, headers=headers)
        except httpx.HTTPError as e:
            return json.dumps({"error": f"Network error talking to App Store Connect: {e}"})
        if r.status_code != 200:
            try:
                body = r.json()
            except ValueError:
                body = {}
            msg = _explain_http_error(r.status_code, body, "sales reports")
            if r.status_code == 403:
                msg += " Sales reports need a Team key with Admin, Sales and Reports, or Finance."
            if r.status_code == 500:
                msg += " Seen 2026-09-22: a wrong vendor number can make Apple answer 500 rather than 400 — check it first."
            if r.status_code == 404:
                msg += " Apple returns 404 when there is no report for that period yet, or no sales in it."
            return json.dumps({"error": msg, "request": params})
        try:
            text = gzip.decompress(r.content).decode("utf-8")
        except OSError:
            text = r.content.decode("utf-8", errors="replace")
        # QUOTE_NONE: Apple's TSV is not quoted, and a stray " in an app title would otherwise swallow rows.
        parsed = [row for row in csv.reader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE) if row]
        if not parsed:
            return json.dumps({"error": "Apple returned an empty report.", "request": params})
        header, rows = parsed[0], parsed[1:]
        dims = [g.strip() for g in group_by.split(",") if g.strip()]
        result = aggregate(rows, header, app_id.strip(), dims, top)
        result.update({"report": {"type": t, "subtype": s, "frequency": f, "date": date, "version": v,
                                  "version_retried_from": retried_from},
                       "note": "Money is summed per currency. Proceeds are per Apple Sales Reports, before the refund, "
                               "tax and currency adjustments that only finance reports carry — not revenue received."})
        logger.info("sales %s/%s/%s %s: %s", t, s, f, date, "error" if "error" in result else f"{result.get('groups')} groups")
        return json.dumps(result, indent=2, ensure_ascii=False)

"""App Store Connect Analytics Reports — Phase 1b of docs/plans/app-store-connect.md.

Apple's Analytics Reports API is asynchronous and file-based:
  report request (per app) → reports (by name/category) → instances (by granularity and
  processingDate) → segments (gzipped TSV files, each with an MD5 checksum).

Three things this module has to get right, each verified against live data on 2026-09-22:

1. **Late data.** One daily instance can carry rows for several dates — the 2026-09-21 instance
   of "App Store Discovery and Engagement Standard" held 2026-09-18, -19 and -20. Summing
   instances double-counts. Rule used here: for every Date, keep the rows from the latest
   instance that contains that Date (Apple: an instance "might contain data for that day, full
   data for past dates, or both").
2. **Unique columns do not add up.** "Unique Counts" and "Unique Devices" are unique within one
   row's slice; a device in two territories is in two rows. Summing them overcounts, so they are
   returned under a name that says so.
3. **Privacy.** Apple adds noise to some reports and withholds small totals, so small numbers are
   unreliable and a missing slice is not a zero.

Endpoint shapes were read from asc-cli (github.com/rudrankriyam/App-Store-Connect-CLI, MIT),
internal/asc/analytics.go; the code is written fresh.
"""

import csv
import datetime as dt
import difflib
import gzip
import hashlib
import io
import json
import logging
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import httpx
from fastmcp import FastMCP

from pm_assistant.tools.app_store_connect import API_BASE, _explain_http_error, _load_credentials, _token, _which_403

logger = logging.getLogger("pm-assistant.app_store_analytics")

ADDITIVE = {"Counts", "Sessions", "Total Session Duration"}
UNIQUE = {"Unique Counts", "Unique Devices"}
MAX_DAYS = 92
LATE_DAYS = 5          # instances processed up to this many days after end_date may still carry revisions
_CACHE: "OrderedDict[str, tuple[list[str], dict[str, list[list[str]]]]]" = OrderedDict()
_CACHE_MAX = 80        # parsed instances kept in memory; an instance never changes once Apple publishes it
NOTE = ("Per date, rows come from the latest instance that contains that date (late data is re-sent in later "
        "instances; summing them would double-count). Columns marked 'summed — overcounts' are per-row uniques "
        "and are not additive across rows. Apple adds noise to some reports and withholds small totals: treat "
        "small numbers as approximate and a missing slice as unknown, not zero.")


def _get(client: httpx.Client, headers: dict[str, str], path: str, params: dict[str, Any] | None = None) -> tuple[int, Any]:
    r = client.get(path if path.startswith("http") else f"{API_BASE}{path}", params=params, headers=headers)
    try:
        body = r.json()
    except ValueError:
        body = {}
    return r.status_code, body


def _paged(client, headers, path, params) -> tuple[int, list[dict[str, Any]], Any]:
    out, url, first = [], path, True
    while url:
        st, body = _get(client, headers, url, params if first else None)
        if st != 200:
            return st, out, body
        out.extend(body.get("data", []))
        url, first = body.get("links", {}).get("next"), False
    return 200, out, None


def _requests(client, headers, app_id) -> tuple[int, list[dict[str, Any]], Any]:
    return _paged(client, headers, f"/v1/apps/{app_id}/analyticsReportRequests", {"limit": 200})


def _pick_request(reqs: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Prefer an ONGOING request that Apple has not stopped; fall back to a one-time snapshot."""
    def rank(r):
        a = r.get("attributes", {})
        return (a.get("accessType") == "ONGOING", not a.get("stoppedDueToInactivity"))
    live = sorted(reqs, key=rank, reverse=True)
    return live[0] if live else None


def _error(client, headers, app_id, status, body) -> dict[str, Any]:
    msg = _explain_http_error(status, body or {}, "analytics reports")
    if status == 403:
        msg += (" Analytics reports need role Admin, Sales and Reports, or Finance — a Customer Support or "
                "App Manager key can read reviews but not these reports. ")
        msg += _which_403(client, headers, app_id, "analytics reports", "Admin, Sales and Reports, or Finance")
    return {"error": msg}


def _parse_date(s: str, name: str) -> dt.date:
    try:
        return dt.date.fromisoformat(s)
    except ValueError as e:
        raise ValueError(f"{name} must be YYYY-MM-DD, got '{s}'") from e


def _parse_filters(filters: str) -> list[tuple[str, set[str]]]:
    """'Territory=US,GB; Device=iPhone' → [('Territory', {'US','GB'}), ('Device', {'iPhone'})]."""
    out = []
    for part in filters.split(";"):
        if "=" not in part:
            continue
        col, vals = part.split("=", 1)
        out.append((col.strip(), {v.strip() for v in vals.split(",") if v.strip()}))
    return out


def _num(v: str) -> float:
    try:
        return float(v) if v else 0.0
    except ValueError:
        return 0.0


def _download_instance(client, headers, inst_id: str, pdate: str) -> tuple[list[str], dict[str, list[list[str]]]]:
    """Header plus rows grouped by Date for one instance; cached, since instances are immutable."""
    if inst_id in _CACHE:
        _CACHE.move_to_end(inst_id)
        return _CACHE[inst_id]
    st, segs, body = _paged(client, headers, f"/v1/analyticsReportInstances/{inst_id}/segments", {"limit": 200})
    if st != 200:
        raise RuntimeError(_explain_http_error(st, body or {}, "analytics reports"))
    header: list[str] = []
    per: dict[str, list[list[str]]] = {}
    for s in segs:
        a = s["attributes"]
        raw = httpx.get(a["url"], timeout=120).content
        if a.get("checksum") and hashlib.md5(raw).hexdigest() != a["checksum"]:
            raise RuntimeError(f"A file of the {pdate} instance failed its checksum — the download is incomplete. Retry.")
        parsed = list(csv.reader(io.StringIO(gzip.decompress(raw).decode("utf-8")), delimiter="\t"))
        if not parsed:
            continue
        header = header or parsed[0]
        if "Date" not in header:
            continue
        di = header.index("Date")
        for r in parsed[1:]:
            if len(r) == len(header):
                per.setdefault(r[di], []).append(r)
    _CACHE[inst_id] = (header, per)
    while len(_CACHE) > _CACHE_MAX:
        _CACHE.popitem(last=False)
    return header, per


def _rows_by_date(client, headers, report_id, granularity, since: dt.date, until: dt.date | None
                  ) -> tuple[dict[str, tuple[str, list[list[str]], list[str]]], list[str], str | None]:
    """Instances processed in [since, until]; per Date keep the latest instance's rows (late data wins)."""
    st, instances, body = _paged(client, headers, f"/v1/analyticsReports/{report_id}/instances",
                                 {"filter[granularity]": granularity, "limit": 200})
    if st != 200:
        return {}, [], _explain_http_error(st, body or {}, "analytics reports")
    lo, hi = since.isoformat(), (until.isoformat() if until else "9999-12-31")
    wanted = sorted((i for i in instances if lo <= i["attributes"].get("processingDate", "") <= hi),
                    key=lambda i: i["attributes"]["processingDate"])
    try:
        with ThreadPoolExecutor(max_workers=6) as pool:
            parsed = list(pool.map(lambda i: _download_instance(client, headers, i["id"], i["attributes"]["processingDate"]), wanted))
    except RuntimeError as e:
        return {}, [], str(e)
    by_date: dict[str, tuple[str, list[list[str]], list[str]]] = {}
    for inst, (header, per) in zip(wanted, parsed):   # ascending processingDate: later overwrites earlier
        for d, rs in per.items():
            by_date[d] = (inst["attributes"]["processingDate"], rs, header)
    return by_date, [i["attributes"]["processingDate"] for i in wanted], None


def fetch_analytics(client: httpx.Client, headers: dict[str, str], app_id: str, report: str, start: str, end: str,
                    group_by: str, filters: str, granularity: str, top: int) -> dict[str, Any]:
    st, reqs, body = _requests(client, headers, app_id)
    if st != 200:
        return _error(client, headers, app_id, st, body)
    req = _pick_request(reqs)
    if not req:
        return {"error": f"App {app_id} has no analytics report request. Call create_app_store_analytics_request "
                         f"first; Apple generates the first reports in 1–2 days."}
    st, reps, body = _paged(client, headers, f"/v1/analyticsReportRequests/{req['id']}/reports", {"limit": 200})
    if st != 200:
        return _error(client, headers, app_id, st, body)
    names = {r["attributes"]["name"]: r for r in reps}
    rep = names.get(report) or next((r for n, r in names.items() if n.lower() == report.lower()), None)
    if not rep:
        close = difflib.get_close_matches(report, list(names), n=5, cutoff=0.3)
        return {"error": f"No report named '{report}' for app {app_id}.", "did_you_mean": close,
                "hint": "list_app_store_analytics_reports shows every report name by category."}

    try:
        end_d = _parse_date(end, "end_date") if end else None
        start_d = _parse_date(start, "start_date") if start else None
    except ValueError as e:
        return {"error": str(e)}
    # Only the instances that can hold dates in the window: from start_date, up to LATE_DAYS after end_date.
    since = start_d or (end_d or dt.date.today()) - dt.timedelta(days=6 + LATE_DAYS)
    until = end_d + dt.timedelta(days=LATE_DAYS) if end_d else None
    by_date, used, err = _rows_by_date(client, headers, rep["id"], granularity, since, until)
    if err:
        return {"error": err}
    if not by_date:
        return {"error": f"'{report}' has no {granularity} data processed since {since}.",
                "request": req["attributes"]}
    all_dates = sorted(by_date)
    end_d = end_d or dt.date.fromisoformat(all_dates[-1])
    start_d = start_d or end_d - dt.timedelta(days=6)
    if (end_d - start_d).days > MAX_DAYS:
        return {"error": f"Range is {(end_d - start_d).days} days; keep it within {MAX_DAYS}."}
    dates = [d for d in all_dates if start_d.isoformat() <= d <= end_d.isoformat()]
    header = by_date[dates[0]][2] if dates else by_date[all_dates[-1]][2]

    dims = [g.strip() for g in group_by.split(",") if g.strip()]
    unknown = [c for c in dims + [f for f, _ in _parse_filters(filters)] if c not in header]
    if unknown:
        return {"error": f"Unknown column(s) {unknown} for '{report}'.", "columns": header}
    flt = [(header.index(c), vals) for c, vals in _parse_filters(filters)]
    measures = [c for c in header if c in ADDITIVE | UNIQUE]
    mi = [header.index(m) for m in measures]
    di = [header.index(d) for d in dims]

    groups: dict[tuple[str, ...], list[float]] = {}
    for d in dates:
        for r in by_date[d][1]:
            if all(r[i] in vals for i, vals in flt):
                key = tuple(r[i] for i in di)
                acc = groups.setdefault(key, [0.0] * len(measures))
                for k, i in enumerate(mi):
                    acc[k] += _num(r[i])

    label = {m: (f"{m} (summed — overcounts)" if m in UNIQUE else m) for m in measures}
    first_additive = next((k for k, m in enumerate(measures) if m in ADDITIVE), 0)
    ordered = sorted(groups.items(), key=lambda kv: (-kv[1][first_additive] if measures else 0))
    rows_out = [{**dict(zip(dims, k)), **{label[m]: round(v[j], 2) for j, m in enumerate(measures)}}
                for k, v in ordered[:max(1, top)]]
    totals = {label[m]: round(sum(v[j] for v in groups.values()), 2) for j, m in enumerate(measures)}
    missing = [d.isoformat() for d in (start_d + dt.timedelta(days=i) for i in range((end_d - start_d).days + 1))
               if d.isoformat() not in by_date]
    return {
        "app_id": app_id, "report": rep["attributes"]["name"], "category": rep["attributes"].get("category"),
        "request_access_type": req["attributes"].get("accessType"), "granularity": granularity,
        "date_range": [start_d.isoformat(), end_d.isoformat()], "dates_with_data": dates, "dates_missing": missing,
        "instances_downloaded": used, "group_by": dims, "filters": filters or None, "columns": header,
        "groups": len(groups), "rows": rows_out, "truncated_to_top": len(groups) > len(rows_out), "totals": totals,
        "note": NOTE,
    }


def register_app_store_analytics_tools(mcp: FastMCP) -> None:
    """Register App Store Connect Analytics Reports tools."""

    @mcp.tool()
    def list_app_store_analytics_reports(app_id: str, category: str = "") -> str:
        """List the Analytics Reports Apple generates for an iOS app, by category.

        Categories: APP_STORE_ENGAGEMENT (store funnel), COMMERCE (downloads, purchases), APP_USAGE
        (installs, deletions, sessions), PERFORMANCE, FRAMEWORK_USAGE. Most reports come as "… Standard"
        and "… Detailed"; Detailed has more columns and more privacy protection. Needs a key with role
        Admin, Sales and Reports, or Finance.

        Args:
            app_id: Numeric App Store id.
            category: Optional category to narrow the list.
        """
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        headers = {"Authorization": f"Bearer {_token(creds)}"}
        with httpx.Client(timeout=60) as client:
            st, reqs, body = _requests(client, headers, app_id)
            if st != 200:
                return json.dumps(_error(client, headers, app_id, st, body))
            req = _pick_request(reqs)
            if not req:
                return json.dumps({"app_id": app_id, "requests": [], "note": "No report request yet — call create_app_store_analytics_request."})
            params = {"limit": 200, **({"filter[category]": category.upper()} if category else {})}
            st, reps, body = _paged(client, headers, f"/v1/analyticsReportRequests/{req['id']}/reports", params)
            if st != 200:
                return json.dumps(_error(client, headers, app_id, st, body))
        by_cat: dict[str, list[str]] = {}
        for r in reps:
            by_cat.setdefault(r["attributes"].get("category", "?"), []).append(r["attributes"]["name"])
        return json.dumps({"app_id": app_id, "request": {"id": req["id"], **req["attributes"]},
                           "all_requests": [{"id": r["id"], **r["attributes"]} for r in reqs],
                           "reports_by_category": {k: sorted(v) for k, v in sorted(by_cat.items())}},
                          indent=2, ensure_ascii=False)

    @mcp.tool()
    def fetch_app_store_analytics(
        app_id: str,
        report: str = "App Store Discovery and Engagement Standard",
        start_date: str = "",
        end_date: str = "",
        group_by: str = "Event",
        filters: str = "",
        granularity: str = "DAILY",
        top: int = 50,
    ) -> str:
        """Download one Analytics Report for an iOS app and return it aggregated.

        Useful reports: "App Store Discovery and Engagement Standard" (store funnel: Event = Impression /
        Page view / Tap, by Source Type, Page Type, Territory), "App Downloads Standard" (Download Type =
        First-time download / Redownload / Restore / updates), "App Store Installation and Deletion
        Standard" (Event = Install / Delete), "App Sessions Standard" (Sessions, Total Session Duration).

        Handles late data (per date, the latest instance wins), checksums every file, and labels unique
        columns as non-additive. Needs a key with role Admin, Sales and Reports, or Finance.

        Args:
            app_id: Numeric App Store id.
            report: Exact report name — see list_app_store_analytics_reports.
            start_date: YYYY-MM-DD. Default: 6 days before end_date.
            end_date: YYYY-MM-DD. Default: latest date with data.
            group_by: Comma-separated columns, e.g. "Date,Event" or "Source Type,Event". Empty = totals only.
            filters: "Column=v1,v2; Column=v" — e.g. "Territory=US; Device=iPhone".
            granularity: DAILY (default), WEEKLY or MONTHLY.
            top: Max groups returned, largest first by the first additive measure.
        """
        g = granularity.upper()
        if g not in {"DAILY", "WEEKLY", "MONTHLY"}:
            return json.dumps({"error": f"granularity must be DAILY, WEEKLY or MONTHLY, got '{granularity}'"})
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        headers = {"Authorization": f"Bearer {_token(creds)}"}
        try:
            with httpx.Client(timeout=120) as client:
                result = fetch_analytics(client, headers, app_id, report, start_date, end_date, group_by, filters, g, top)
        except httpx.HTTPError as e:
            return json.dumps({"error": f"Network error talking to App Store Connect: {e}"})
        logger.info("analytics %s for %s: %s", report, app_id, "error" if "error" in result else f"{result.get('groups')} groups")
        return json.dumps(result, indent=2, ensure_ascii=False)

    @mcp.tool()
    def create_app_store_analytics_request(app_id: str, confirm: bool = False) -> str:
        """Ask Apple to start generating Analytics Reports for an app (ONGOING access).

        Only needed once per app, and only if list_app_store_analytics_reports shows no active request —
        this tool refuses to create a duplicate when an ONGOING request already exists and Apple has not
        stopped it. Apple generates the first reports in 1–2 days, then daily.

        Without confirm=True it only reports what it would do. Needs Admin, Sales and Reports, or Finance.

        Args:
            app_id: Numeric App Store id.
            confirm: True to actually create the request.
        """
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        headers = {"Authorization": f"Bearer {_token(creds)}"}
        with httpx.Client(timeout=60) as client:
            st, reqs, body = _requests(client, headers, app_id)
            if st != 200:
                return json.dumps(_error(client, headers, app_id, st, body))
            active = [r for r in reqs if r["attributes"].get("accessType") == "ONGOING"
                      and not r["attributes"].get("stoppedDueToInactivity")]
            if active:
                return json.dumps({"created": False, "reason": "An active ONGOING request already exists — use it.",
                                   "request": {"id": active[0]["id"], **active[0]["attributes"]}}, indent=2)
            if not confirm:
                return json.dumps({"created": False, "preview": f"Would create an ONGOING analytics report request for app {app_id}. "
                                   "First reports arrive in 1–2 days. Call again with confirm=True to create it."})
            payload = {"data": {"type": "analyticsReportRequests", "attributes": {"accessType": "ONGOING"},
                                "relationships": {"app": {"data": {"type": "apps", "id": app_id}}}}}
            r = client.post(f"{API_BASE}/v1/analyticsReportRequests", json=payload, headers=headers)
            if r.status_code not in (200, 201):
                try:
                    b = r.json()
                except ValueError:
                    b = {}
                return json.dumps(_error(client, headers, app_id, r.status_code, b))
            d = r.json().get("data", {})
        logger.info("created ONGOING analytics request %s for app %s", d.get("id"), app_id)
        return json.dumps({"created": True, "request": {"id": d.get("id"), **d.get("attributes", {})},
                           "note": "First reports in 1–2 days, then daily."}, indent=2)

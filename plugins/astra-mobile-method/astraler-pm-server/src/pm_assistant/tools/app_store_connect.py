"""App Store Connect — reviews, review summaries and ratings straight from Apple.

Endpoints, all signed with an App Store Connect API key (ES256 JWT) unless noted:
  GET /v1/apps/{id}/customerReviews               — customer reviews
  GET /v1/apps/{id}/customerReviewSummarizations  — Apple's own summary of those reviews
  GET https://itunes.apple.com/lookup             — public, no key: average rating and count

This replaces pasting a console export into `analyze_app_reviews` for iOS; it
does nothing for Google Play, which has no public feed and needs a Play
Developer API credential — say so rather than substituting.

Endpoint shapes for the summaries and the lookup were read from asc-cli
(github.com/rudrankriyam/App-Store-Connect-CLI, MIT): internal/asc/
customer_review_summarizations.go and internal/itunes/ratings.go. The code
here is written fresh; see docs/plans/app-store-connect.md for why asc-cli is
a reference and not a dependency.

Credentials, first match wins:
  1. env  ASC_KEY_ID, ASC_ISSUER_ID, and ASC_PRIVATE_KEY (PEM text) or
          ASC_PRIVATE_KEY_PATH (path to the .p8)
  2. file ~/.claude-astraler-pm/_shared/app-store-connect.json with
          {"keyId": ..., "issuerId": ..., "privateKey": "<PEM>" | "privateKeyPath": "..."}

The key must belong to a role that may read customer reviews (Admin, App
Manager, or Customer Support). A key that can list apps but gets 403 here is a
role problem, not a credential problem — the error text says which.
"""

from pm_assistant import storage
import json
import logging
import glob
import os
import re
import time
from pathlib import Path
from typing import Any

import httpx
import jwt
from fastmcp import FastMCP

logger = logging.getLogger("pm-assistant.app_store_connect")

API_BASE = "https://api.appstoreconnect.apple.com"
ITUNES_LOOKUP = "https://itunes.apple.com/lookup"
CREDENTIALS_FILE = "app-store-connect.json"
_SORTS = {"createdDate", "-createdDate", "rating", "-rating"}


def _data_dir() -> Path:
    # App Store config is account-wide, not per project: ~/.claude-astraler-pm/_shared/
    return storage.shared_dir()


NOT_CONFIGURED = (
    "App Store Connect is not configured. If the team shares a key, the PM needs the message from whoever manages it "
    "(Key ID, Issuer ID, vendor number, and the AuthKey_<KeyID>.p8 file attached): save the file (Downloads is fine) "
    "and call configure_app_store_connect(key_id, issuer_id, vendor_number=...) — the file is found and copied into "
    "place automatically. Walk the PM through this; never ask them to paste the file's contents. "
    "Otherwise: reviews are not public through Apple's API: every call is signed with a "
    "team API key, so the PM has to create one once. In App Store Connect open Users and Access → Integrations → "
    "Team Keys → Generate API Key, role Admin, App Manager or Customer Support, download the AuthKey_XXXXXXXXXX.p8 "
    "(Apple lets you download it exactly once), note the Key ID on that row and the Issuer ID at the top of the page. "
    "Then call configure_app_store_connect(key_id, issuer_id, private_key_path) — it verifies the key against "
    "Apple and lists the apps it can see, so a wrong team or role shows up immediately."
)


def _load_credentials() -> dict[str, str]:
    """Return {key_id, issuer_id, private_key, source}. Raise with a message that names where to put them."""
    key_id = os.environ.get("ASC_KEY_ID")
    issuer_id = os.environ.get("ASC_ISSUER_ID")
    pem = os.environ.get("ASC_PRIVATE_KEY")
    pem_path = os.environ.get("ASC_PRIVATE_KEY_PATH")
    source = "environment"
    if not (key_id and issuer_id and (pem or pem_path)):
        path = _data_dir() / CREDENTIALS_FILE
        if not path.exists():
            raise RuntimeError(NOT_CONFIGURED + f" (Looked for {path} and the ASC_KEY_ID / ASC_ISSUER_ID / ASC_PRIVATE_KEY_PATH variables.)")
        try:
            d = json.loads(path.read_text())
        except json.JSONDecodeError as e:
            raise RuntimeError(f"{path} is not valid JSON: {e}") from e
        key_id, issuer_id = d.get("keyId"), d.get("issuerId")
        pem, pem_path = d.get("privateKey"), d.get("privateKeyPath")
        source = str(path)
    if pem_path and not pem:
        p = Path(pem_path).expanduser()
        if not p.exists():
            raise RuntimeError(f"Private key file {p} (from {source}) does not exist.")
        pem = p.read_text()
    if not (key_id and issuer_id and pem):
        raise RuntimeError(f"App Store Connect credentials in {source} are incomplete: need keyId, issuerId and a private key.")
    return {"key_id": key_id, "issuer_id": issuer_id, "private_key": pem, "source": source}


def _list_apps(client: httpx.Client, headers: dict[str, str]) -> tuple[int, Any]:
    """GET /v1/apps — readable by every key role, so it answers 'which team is this key?'."""
    r = client.get(f"{API_BASE}/v1/apps", params={"fields[apps]": "name,bundleId,sku", "limit": 200}, headers=headers)
    try:
        body = r.json()
    except ValueError:
        body = {}
    if r.status_code != 200:
        return r.status_code, _explain_http_error(r.status_code, body)
    apps = [{"app_id": a.get("id"), "name": a.get("attributes", {}).get("name"),
             "bundle_id": a.get("attributes", {}).get("bundleId")} for a in body.get("data", [])]
    return 200, apps


def _token(creds: dict[str, str]) -> str:
    now = int(time.time())
    return jwt.encode(
        {"iss": creds["issuer_id"], "iat": now, "exp": now + 15 * 60, "aud": "appstoreconnect-v1"},
        creds["private_key"], algorithm="ES256", headers={"kid": creds["key_id"]},
    )


def _explain_http_error(status: int, body: dict[str, Any], what: str = "reviews") -> str:
    """what='reviews' keeps the review-specific wording; any other value is a label for a generic message."""
    detail = ""
    try:
        detail = body["errors"][0].get("detail") or body["errors"][0].get("title") or ""
    except (KeyError, IndexError, TypeError):
        pass
    if status == 401:
        return f"App Store Connect rejected the key (401): {detail}. The key id, issuer id or .p8 do not match, or the key was revoked."
    if status == 403 and what != "reviews":
        return (f"App Store Connect refused this request (403): {detail}. Either the key's role cannot do this "
                f"({what}), or the resource is not in the key's team.")
    if status == 404 and what != "reviews":
        return f"App Store Connect found nothing there (404): {detail}."
    if status == 403:
        return (f"App Store Connect refused this request (403): {detail}. Apple returns 403 both when the key's role "
                "cannot read customer reviews (needs Admin, App Manager or Customer Support) and when the app is not "
                "in the key's team.")
    if status == 404:
        return f"App Store Connect found no app with that id (404): {detail}. Use the numeric App Store id from the manifest's app_store_url, not the bundle id."
    if status == 429:
        return "App Store Connect rate limit hit (429). Wait a minute and retry with fewer pages."
    return f"App Store Connect returned {status}: {detail or json.dumps(body)[:300]}"


KEY_SEARCH_DIRS = ("Downloads", "Desktop", "Documents")
KEY_ID_RE = re.compile(r"[A-Z0-9]{10}")


def _find_key_file(key_id: str) -> list[Path]:
    """AuthKey_<key_id>.p8 in the data dir, then Downloads / Desktop / Documents. Exact names first in each
    folder; browsers add " (1)" to repeat downloads. Files only; key_id is escaped, never a pattern."""
    found = []
    for d in [_data_dir()] + [Path.home() / x for x in KEY_SEARCH_DIRS]:
        if d.is_dir():
            hits = [h for h in d.glob(f"AuthKey_{glob.escape(key_id)}*.p8") if h.is_file()]
            found += sorted(hits, key=lambda h: (h.name != f"AuthKey_{key_id}.p8", h.name))
    return found


def _write_private(path: Path, data: str) -> None:
    """Create or replace a file readable by the owner only, with no moment at the umask's mode."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(data)
    os.chmod(path, 0o600)


def _which_403(client: httpx.Client, headers: dict[str, str], app_id: str, what: str = "reviews",
               roles: str = "Admin, App Manager or Customer Support") -> str:
    """Apple's 403 does not say which. One cheap call does: the app itself is readable by any role."""
    try:
        r = client.get(f"{API_BASE}/v1/apps/{app_id}", params={"fields[apps]": "name,bundleId"}, headers=headers)
    except httpx.HTTPError:
        return "Could not tell which: the follow-up app lookup failed."
    if r.status_code == 200:
        name = r.json().get("data", {}).get("attributes", {}).get("name", app_id)
        return (f"Here it is the role: the key can read the app '{name}' but not its {what}. "
                f"Generate a team key with {roles}.")
    if r.status_code == 404:
        return (f"Here it is the team: this key's team has no app with id {app_id}. Check the numeric id in the "
                "manifest's app_store_url, or use a key from the team that owns the app.")
    return f"Follow-up app lookup returned {r.status_code}, so it could be either."


def _flatten(page: dict[str, Any]) -> list[dict[str, Any]]:
    responses = {inc["id"]: inc["attributes"] for inc in page.get("included", []) if inc.get("type") == "customerReviewResponses"}
    out = []
    for item in page.get("data", []):
        a = item.get("attributes", {})
        rel = item.get("relationships", {}).get("response", {}).get("data") or {}
        resp = responses.get(rel.get("id")) if rel else None
        out.append({
            "id": item.get("id"),
            "rating": a.get("rating"),
            "title": a.get("title") or "",
            "body": a.get("body") or "",
            "nickname": a.get("reviewerNickname") or "",
            "created": a.get("createdDate"),
            "territory": a.get("territory"),
            "developer_response": ({"body": resp.get("responseBody"), "state": resp.get("state"),
                                    "last_modified": resp.get("lastModifiedDate")} if resp else None),
        })
    return out


def _ratings(app_id: str, countries: list[str], client: httpx.Client) -> dict[str, Any]:
    """Average rating and count per storefront from the public iTunes lookup. No key involved.

    Ratings are per storefront: the US figure says nothing about Germany, and there is no global
    number in this API. Fields Apple leaves out come back as None rather than a guess.
    """
    rows, errors = [], []
    for cc in countries:
        try:
            r = client.get(ITUNES_LOOKUP, params={"id": app_id, "country": cc})
        except httpx.HTTPError as e:
            errors.append({"country": cc, "error": f"network error: {e}"})
            continue
        if r.status_code != 200:
            errors.append({"country": cc, "error": f"iTunes lookup returned {r.status_code}"})
            continue
        results = r.json().get("results") or []
        if not results:
            errors.append({"country": cc, "error": "app not found in this storefront (not sold there, or wrong id)"})
            continue
        a = results[0]
        rows.append({
            "country": cc,
            "app_name": a.get("trackName"),
            "version": a.get("version"),
            "average_rating": a.get("averageUserRating"),
            "rating_count": a.get("userRatingCount"),
            "current_version_average": a.get("averageUserRatingForCurrentVersion"),
            "current_version_count": a.get("userRatingCountForCurrentVersion"),
        })
    return {"app_id": app_id, "source": ITUNES_LOOKUP, "by_country": rows, "errors": errors,
            "note": "Public iTunes lookup, per storefront. No star histogram: asc-cli scrapes one from an HTML page "
                    "and its own code calls that best-effort, so it is left out rather than shipped fragile."}


def _review_summaries(app_id: str, platform: str, territory: str, client: httpx.Client,
                      headers: dict[str, str], max_pages: int = 5) -> dict[str, Any]:
    """Apple's summaries of customer reviews, optionally filtered by platform and territory."""
    # include=territory, or the relationship comes back empty and an unfiltered call can't say which market a summary is for
    params: dict[str, Any] = {"include": "territory"}
    if platform:
        params["filter[platform]"] = platform.upper()
    if territory:
        params["filter[territory]"] = territory.upper()
    url: str | None = f"{API_BASE}/v1/apps/{app_id}/customerReviewSummarizations"
    items: list[dict[str, Any]] = []
    pages = 0
    while url and pages < max_pages:
        r = client.get(url, params=params if pages == 0 else None, headers=headers)
        if r.status_code != 200:
            try:
                body = r.json()
            except ValueError:
                body = {}
            msg = _explain_http_error(r.status_code, body)
            if r.status_code == 403:
                msg += " " + _which_403(client, headers, app_id)
            return {"error": msg}
        page = r.json()
        for d in page.get("data", []):
            a = d.get("attributes", {})
            terr = ((d.get("relationships") or {}).get("territory") or {}).get("data") or {}
            items.append({"created": a.get("createdDate"), "locale": a.get("locale"),
                          "platform": a.get("platform"), "territory": terr.get("id") or (territory.upper() or None),
                          "text": a.get("text")})
        url = page.get("links", {}).get("next")
        pages += 1
    return {"app_id": app_id, "filters": {"platform": platform.upper() or "all", "territory": territory.upper() or "all"},
            "count": len(items), "summaries": items,
            "note": "Written by Apple from its own analysis of the reviews — quote it as Apple's summary, not as a finding "
                    "from the reviews this session read."}


def register_app_store_connect_tools(mcp: FastMCP) -> None:
    """Register App Store Connect tools."""

    @mcp.tool()
    def configure_app_store_connect(key_id: str = "", issuer_id: str = "", private_key_path: str = "",
                                    vendor_number: str = "") -> str:
        """Set, replace or inspect the App Store Connect API key every App Store Connect tool uses, and the
        team's vendor number that Sales Reports need.

        Why a key at all: Apple does not expose customer reviews without one. Every App Store Connect API
        call is signed with a team API key, and a key only sees the apps of the team that issued it.

        Where to get one (once): App Store Connect → Users and Access → Integrations → Team Keys →
        Generate API Key. Roles by area: reviews need Admin, App Manager or Customer Support; analytics and
        sales need Admin, Sales and Reports or Finance; review replies need Admin, App Manager or Customer
        Support; store text needs App Manager or Admin. One
        key can hold several roles. The vendor number is on Payments and Financial Reports, top left.
        Download the AuthKey_XXXXXXXXXX.p8 — Apple allows the download exactly once, so keep the file.
        Key ID is on that row; Issuer ID is at the top of the Team Keys page.

        With all three arguments: verifies the key against Apple, writes <data dir>/app-store-connect.json
        pointing at the .p8 (the key file is referenced, not copied), and returns the apps that key can see.
        Nothing is written if verification fails, so a bad key never replaces a working one.
        With no arguments: reports the current configuration and the apps it can see. Never returns the key.

        private_key_path may be left out: the tool then looks for AuthKey_<key_id>.p8 in the data dir,
        ~/Downloads, ~/Desktop and ~/Documents, and after Apple accepts the key copies it into the data dir
        (owner-only). The PM only has to save the file they were sent.
        With only vendor_number: saves it next to the current key and changes nothing else.
        Replacing the key keeps the saved vendor number when the new key is from the same team (issuer).

        Args:
            key_id: 10-character Key ID, e.g. "PUUG454598".
            issuer_id: UUID Issuer ID from the Team Keys page.
            private_key_path: Path to the downloaded AuthKey_<key_id>.p8. Optional — found automatically.
            vendor_number: The team's vendor number (digits), for fetch_app_store_sales_report.
        """
        vendor_number = vendor_number.strip()
        if vendor_number and not (vendor_number.isascii() and vendor_number.isdigit()):
            return json.dumps({"error": f"A vendor number is digits only, got '{vendor_number}'."})
        target = _data_dir() / CREDENTIALS_FILE
        def saved() -> dict:
            try:
                return json.loads(target.read_text()) if target.exists() else {}
            except (ValueError, OSError):
                return {}
        given = [bool(key_id), bool(issuer_id), bool(private_key_path)]
        if vendor_number and not any(given):
            cfg = saved()
            if not cfg.get("keyId"):
                return json.dumps({"error": "Set the key first (key_id, issuer_id, private_key_path), then the vendor number — or give all four at once. "
                                   "If the key comes from ASC_* environment variables, set ASC_VENDOR_NUMBER instead."})
            previous_vendor = cfg.get("vendorNumber")
            cfg["vendorNumber"] = vendor_number
            _write_private(target, json.dumps(cfg, indent=2))
            return json.dumps({"saved": str(target), "vendor_number": vendor_number, "replaced_vendor_number": previous_vendor})
        found_at = None
        leftovers: list[Path] = []
        if key_id and issuer_id and not private_key_path:
            if not KEY_ID_RE.fullmatch(key_id.strip()):
                return json.dumps({"error": f"A Key ID is 10 capital letters and digits, e.g. 2JD9V949YV — got '{key_id.strip()}'."})
            hits = _find_key_file(key_id.strip())
            if not hits:
                return json.dumps({"error": f"No AuthKey_{key_id.strip()}.p8 in {_data_dir()}, ~/Downloads, ~/Desktop or ~/Documents. "
                                   "Ask the PM to save the .p8 file they were sent (Downloads is fine) and try again, or give private_key_path."})
            private_key_path, found_at = str(hits[0]), str(hits[0])
            # Other copies outside the data dir (a second download, or the original after a previous setup).
            leftovers = [h for h in hits[1:] if h.parent.resolve() != _data_dir().resolve()]
            given = [True, True, True]
        if any(given) and not all(given):
            return json.dumps({"error": "Give key_id and issuer_id (the .p8 file is found automatically), or none to inspect the current one."})

        if not any(given):
            try:
                creds = _load_credentials()
            except RuntimeError as e:
                return json.dumps({"configured": False, "error": str(e)})
            with httpx.Client(timeout=30) as client:
                status, apps = _list_apps(client, {"Authorization": f"Bearer {_token(creds)}"})
            if status != 200:
                return json.dumps({"configured": True, "source": creds["source"], "key_id": creds["key_id"], "error": apps})
            return json.dumps({"configured": True, "source": creds["source"], "key_id": creds["key_id"],
                               # Same order fetch_app_store_sales_report uses: env first, then the file.
                               "vendor_number": os.environ.get("ASC_VENDOR_NUMBER") or saved().get("vendorNumber"),
                               "issuer_id": creds["issuer_id"], "apps": apps}, indent=2, ensure_ascii=False)

        given_path = Path(private_key_path).expanduser().absolute()   # unresolved: what the PM would delete
        p = given_path.resolve()
        if p.is_dir():
            return json.dumps({"error": f"{given_path} is a folder, not a .p8 file."})
        if not p.exists():
            return json.dumps({"error": f"No file at {p}. Download the .p8 from App Store Connect → Users and Access → Integrations → Team Keys; if the download was already used, generate a new key."})
        pem = p.read_text()
        if "PRIVATE KEY" not in pem:
            return json.dumps({"error": f"{p} does not look like a .p8 private key (no 'PRIVATE KEY' block)."})
        creds = {"key_id": key_id.strip(), "issuer_id": issuer_id.strip(), "private_key": pem}
        try:
            token = _token(creds)
        except Exception as e:  # cryptography raises several types for a malformed key
            return json.dumps({"error": f"Could not sign with {p}: {e}. The .p8 is damaged or is not an App Store Connect key."})
        with httpx.Client(timeout=30) as client:
            status, apps = _list_apps(client, {"Authorization": f"Bearer {token}"})
        if status != 200:
            return json.dumps({"error": f"Key not saved. {apps}"})

        target.parent.mkdir(parents=True, exist_ok=True)
        copied_from = None
        home_copy = target.parent / f"AuthKey_{creds['key_id']}.p8"
        if p != home_copy.resolve():
            _write_private(home_copy, pem)
            copied_from, p = str(given_path), home_copy
        stray = [str(x) for x in ([Path(copied_from)] if copied_from else []) + leftovers]
        old = saved()
        previous = old.get("keyId") or ("unreadable" if target.exists() and not old else None)
        # A vendor number belongs to a team: keep it only when the new key is from the same team.
        vendor = vendor_number or (old.get("vendorNumber") if old.get("issuerId") == creds["issuer_id"] else None)
        cfg = {"keyId": creds["key_id"], "issuer_id_note": "Issuer ID identifies the team, Key ID the key",
               "issuerId": creds["issuer_id"], "privateKeyPath": str(p)}
        if vendor:
            cfg["vendorNumber"] = vendor
        _write_private(target, json.dumps(cfg, indent=2))
        logger.info("App Store Connect key %s saved to %s (replaced %s)", creds["key_id"], target, previous)
        return json.dumps({"saved": str(target), "key_id": creds["key_id"], "replaced_key_id": previous,
                           "vendor_number": vendor,
                           "key_file": str(p), "found_automatically": bool(found_at),
                           "delete_original": (f"The key is now in {p}. Suggest the PM delete these other copies — a private key "
                                               f"should live in one place: {', '.join(stray)}" if stray else None),
                           "vendor_note": (None if vendor else "No vendor number saved — Sales Reports need one: "
                                           "call again with only vendor_number."),
                           "apps": apps,
                           "note": ("The environment variables ASC_KEY_ID / ASC_ISSUER_ID / ASC_PRIVATE_KEY_PATH take precedence over this file if set."
                                    if os.environ.get("ASC_KEY_ID") else None)},
                          indent=2, ensure_ascii=False)

    @mcp.tool()
    def fetch_app_store_reviews(
        app_id: str,
        limit: int = 200,
        sort: str = "-createdDate",
        territory: str = "",
        rating: str = "",
        max_pages: int = 5,
    ) -> str:
        """Fetch customer reviews for an iOS app from App Store Connect (not the public RSS).

        Returns JSON: {app_id, fetched, total, by_rating, filters, reviews: [{id, rating, title, body,
        nickname, created, territory, developer_response}]}. Feed `reviews` to `analyze_app_reviews`.
        iOS only — Google Play has no equivalent here; ask for a Play Console export instead.
        If the result is an `error` saying not configured, call `configure_app_store_connect` first.

        Args:
            app_id: Numeric App Store id (e.g. "1597439129" from the manifest's app_store_url). Not the bundle id.
            limit: Reviews per page, max 200.
            sort: -createdDate (default, newest first), createdDate, rating, -rating.
            territory: ISO 3166-1 alpha-3 storefront, e.g. "USA", "GBR", "DEU". Empty = all storefronts.
            rating: Comma-separated star ratings to keep, e.g. "1,2". Empty = all.
            max_pages: Pages to follow (limit × max_pages reviews at most). Default 5 → up to 1,000.
        """
        if sort not in _SORTS:
            return json.dumps({"error": f"sort must be one of {sorted(_SORTS)}, got '{sort}'"})
        limit = max(1, min(int(limit), 200))
        max_pages = max(1, min(int(max_pages), 25))
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})

        params: dict[str, Any] = {"limit": limit, "sort": sort, "include": "response",
                                  "fields[customerReviewResponses]": "responseBody,lastModifiedDate,state"}
        if territory:
            params["filter[territory]"] = territory.upper()
        if rating:
            params["filter[rating]"] = ",".join(r.strip() for r in rating.split(",") if r.strip())

        headers = {"Authorization": f"Bearer {_token(creds)}"}
        url: str | None = f"{API_BASE}/v1/apps/{app_id}/customerReviews"
        reviews: list[dict[str, Any]] = []
        total: int | None = None
        pages = 0
        try:
            with httpx.Client(timeout=30) as client:
                while url and pages < max_pages:
                    r = client.get(url, params=params if pages == 0 else None, headers=headers)
                    if r.status_code != 200:
                        try:
                            body = r.json()
                        except ValueError:
                            body = {}
                        msg = _explain_http_error(r.status_code, body)
                        if r.status_code == 403:
                            msg += " " + _which_403(client, headers, app_id)
                        return json.dumps({"error": msg})
                    page = r.json()
                    if total is None:
                        total = page.get("meta", {}).get("paging", {}).get("total")
                    reviews.extend(_flatten(page))
                    url = page.get("links", {}).get("next")
                    pages += 1
        except httpx.HTTPError as e:
            return json.dumps({"error": f"Network error talking to App Store Connect: {e}"})

        by_rating = {str(s): 0 for s in range(1, 6)}
        for rv in reviews:
            if rv["rating"] in (1, 2, 3, 4, 5):
                by_rating[str(rv["rating"])] += 1
        logger.info("fetched %d/%s reviews for app %s (%d pages)", len(reviews), total, app_id, pages)
        return json.dumps({
            "app_id": app_id,
            "fetched": len(reviews),
            "total": total,
            "truncated": bool(url),
            "by_rating": by_rating,
            "filters": {"sort": sort, "territory": territory.upper() or "all", "rating": rating or "all"},
            "reviews": reviews,
        }, indent=2, ensure_ascii=False)


    @mcp.tool()
    def fetch_app_store_ratings(app_id: str, countries: str = "us") -> str:
        """Average star rating and number of ratings for an iOS app, per App Store storefront.

        Uses Apple's public iTunes lookup — no App Store Connect key needed, so it works before
        `configure_app_store_connect` has been run. Ratings are per storefront; there is no global figure.
        Returns JSON: {app_id, source, by_country: [{country, app_name, version, average_rating,
        rating_count, current_version_average, current_version_count}], errors, note}.

        Args:
            app_id: Numeric App Store id (e.g. "1597439129" from the manifest's app_store_url).
            countries: Comma-separated ISO 3166-1 alpha-2 codes, e.g. "us,gb,de". Default "us".
        """
        codes = [c.strip().lower() for c in countries.split(",") if c.strip()] or ["us"]
        with httpx.Client(timeout=20) as client:
            return json.dumps(_ratings(app_id, codes, client), indent=2, ensure_ascii=False)

    @mcp.tool()
    def fetch_app_store_review_summaries(app_id: str, platform: str = "IOS", territory: str = "") -> str:
        """Apple's own written summary of an app's customer reviews, from App Store Connect.

        Apple generates these; they are a starting point for `/astra-mobile-app-review-analysis`, not a substitute for
        reading the reviews. Needs the same key as `fetch_app_store_reviews`.
        Returns JSON: {app_id, filters, count, summaries: [{created, locale, platform, territory, text}], note}.

        Args:
            app_id: Numeric App Store id.
            platform: IOS (default), MAC_OS, TV_OS or VISION_OS. Empty = all.
            territory: ISO 3166-1 alpha-3 storefront, e.g. "USA". Empty = all territories Apple summarised.
        """
        try:
            creds = _load_credentials()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        headers = {"Authorization": f"Bearer {_token(creds)}"}
        try:
            with httpx.Client(timeout=30) as client:
                result = _review_summaries(app_id, platform, territory, client, headers)
        except httpx.HTTPError as e:
            return json.dumps({"error": f"Network error talking to App Store Connect: {e}"})
        return json.dumps(result, indent=2, ensure_ascii=False)

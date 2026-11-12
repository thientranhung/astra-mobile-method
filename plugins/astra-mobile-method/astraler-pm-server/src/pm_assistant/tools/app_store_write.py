"""App Store Connect — review replies and App Store metadata (Phases 2 and 3 of
docs/plans/app-store-connect.md).

Every change a customer can see is two steps. Called without confirm=True a tool only
returns a preview of exactly what would change. With confirm=True it acts, returns what it
did, and appends a line to <data dir>/app-store-connect-writes.jsonl. Apple has no sandbox
for review replies or store metadata, so the preview is the only safety net.

Before any write the key must be able to read the exact resource being changed — a key from
another team gets a 403/404 there and nothing is sent.

Character limits are checked in the preview and a change over a limit is refused before
anything is sent. Which fields a version's state allows is left to Apple, and its refusal is
relayed: promotional text can change at any time, other version fields only while the version
is editable (Apple docs, App Store Version Localizations). A write names its version explicitly
— the tool never guesses which version to change. Adding a locale, submitting for review,
pricing and screenshots are out of scope on purpose.

Sources. Apple docs: Customer Review Responses, App Store Version Localizations. Live probes of
Smart Printer on 2026-09-22 for response shapes and states. From asc-cli
(github.com/rudrankriyam/App-Store-Connect-CLI, MIT), read and followed:
  - internal/asc/review_responses.go — create payload (customerReviewResponses, responseBody,
    relationship review → customerReviews), trimmed and non-empty;
  - internal/validation/limits.go and metadata.go — character limits, counted in code points;
  - internal/cli/shared/app_info_helpers.go — SelectBestAppInfoID, which app info to edit;
  - internal/cli/metadata/push — writes take an explicit version, never an inferred one.
Code written fresh.
"""

import datetime as dt
import json
import logging
from typing import Any

import httpx
from fastmcp import FastMCP

from pm_assistant.tools.app_store_connect import API_BASE, _data_dir, _explain_http_error, _load_credentials, _token

logger = logging.getLogger("pm-assistant.app_store_write")

AUDIT_FILE = "app-store-connect-writes.jsonl"
VERSION_FIELDS = {"promotional_text": "promotionalText", "whats_new": "whatsNew", "description": "description",
                  "keywords": "keywords", "marketing_url": "marketingUrl", "support_url": "supportUrl"}
INFO_FIELDS = {"name": "name", "subtitle": "subtitle"}
# Fields the tool may empty. Others (name, subtitle, description, keywords, support URL) it does not clear.
CLEARABLE = {"promotional_text", "whats_new", "marketing_url"}
# asc-cli internal/validation/limits.go; counted in code points like its utf8.RuneCountInString.
LIMITS = {"description": 4000, "keywords": 100, "whatsNew": 4000, "promotionalText": 170, "name": 30, "subtitle": 30}


def _pick_info(infos: list[dict[str, Any]]) -> dict[str, Any] | None:
    """asc-cli SelectBestAppInfoID: PREPARE_FOR_SUBMISSION first, then the first non-live one, then the first."""
    def st(i, k):
        return (i.get("attributes", {}).get(k) or "").upper()
    live = {"READY_FOR_DISTRIBUTION", "READY_FOR_SALE"}
    return (next((i for i in infos if "PREPARE_FOR_SUBMISSION" in (st(i, "state"), st(i, "appStoreState"))), None)
            # asc-cli isNonLiveAppInfoState: a state counts only when present — a missing one is not "non-live".
            or next((i for i in infos if any(s and s not in live for s in (st(i, "state"), st(i, "appStoreState")))), None)
            or (infos[0] if infos else None))


def _headers() -> tuple[dict[str, str], str]:
    creds = _load_credentials()
    return {"Authorization": f"Bearer {_token(creds)}"}, creds["key_id"]


def _json(r: httpx.Response) -> dict[str, Any]:
    try:
        return r.json()
    except ValueError:
        return {}


def _paged(client: httpx.Client, headers: dict[str, str], url: str, params: dict[str, Any]) -> tuple[int, list, dict]:
    out, first = [], True
    while url:
        r = client.get(url if url.startswith("http") else f"{API_BASE}{url}", params=params if first else None, headers=headers)
        if r.status_code != 200:
            return r.status_code, out, _json(r)
        body = r.json()
        out.extend(body.get("data", []))
        url, first = body.get("links", {}).get("next"), False
    return 200, out, {}


def _audit(key_id: str, action: str, target: dict[str, Any], change: dict[str, Any], result: dict[str, Any]) -> None:
    path = _data_dir() / AUDIT_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "key_id": key_id,
                            "action": action, "target": target, "change": change, "result": result}, ensure_ascii=False) + "\n")


def _review(client, headers, review_id: str) -> tuple[dict[str, Any] | None, dict[str, Any] | None, str | None]:
    r = client.get(f"{API_BASE}/v1/customerReviews/{review_id}", headers=headers)
    if r.status_code != 200:
        return None, None, (_explain_http_error(r.status_code, _json(r), "review replies") +
                            " Nothing was sent. A 403 or 404 here usually means the review belongs to another team's app.")
    a = r.json()["data"]["attributes"]
    review = {"id": review_id, "rating": a.get("rating"), "title": a.get("title"), "body": a.get("body"),
              "nickname": a.get("reviewerNickname"), "created": a.get("createdDate"), "territory": a.get("territory")}
    rr = client.get(f"{API_BASE}/v1/customerReviews/{review_id}/response", headers=headers)
    if rr.status_code not in (200, 404):
        # Without knowing whether a reply exists, a post could silently replace a public one.
        return review, None, (f"Could not check whether this review already has a reply ({rr.status_code}). "
                              "Nothing was sent; try again in a minute.")
    d = (_json(rr).get("data") or None) if rr.status_code == 200 else None
    existing = ({"id": d["id"], "body": d["attributes"].get("responseBody"), "state": d["attributes"].get("state"),
                 "last_modified": d["attributes"].get("lastModifiedDate")} if d else None)
    return review, existing, None


def _versions(client, headers, app_id: str) -> tuple[list[dict[str, Any]], str | None]:
    st, vers, body = _paged(client, headers, f"/v1/apps/{app_id}/appStoreVersions",
                            {"filter[platform]": "IOS", "limit": 20})
    if st != 200:
        return [], _explain_http_error(st, body, "store metadata")
    return [{"id": v["id"], "version": v["attributes"].get("versionString"),
             "app_store_state": v["attributes"].get("appStoreState"),
             "app_version_state": v["attributes"].get("appVersionState"),
             "created": v["attributes"].get("createdDate")} for v in vers], None


def _pick_version(versions: list[dict[str, Any]], version: str) -> dict[str, Any] | None:
    if version:
        return next((v for v in versions if v["version"] == version), None)
    # No version asked for: the newest one that isn't live yet, else the live one.
    unreleased = [v for v in versions if v["app_store_state"] not in ("READY_FOR_SALE", "REPLACED_WITH_NEW_VERSION", "REMOVED_FROM_SALE")]
    return (unreleased or versions or [None])[0]


def _localization(client, headers, url: str, locale: str) -> tuple[dict[str, Any] | None, list[str], str | None]:
    st, locs, body = _paged(client, headers, url, {"limit": 200})
    if st != 200:
        return None, [], _explain_http_error(st, body, "store metadata")
    by = {l["attributes"]["locale"]: l for l in locs}
    return by.get(locale), sorted(by), None


def fetch_metadata(client, headers, app_id: str, version: str, locales: str) -> dict[str, Any]:
    versions, err = _versions(client, headers, app_id)
    if err:
        return {"error": err}
    v = _pick_version(versions, version)
    if not v:
        return {"error": f"No version '{version}' for app {app_id}.", "versions": [x["version"] for x in versions]}
    st, vlocs, body = _paged(client, headers, f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations", {"limit": 200})
    if st != 200:
        return {"error": _explain_http_error(st, body, "store metadata")}
    st, infos, body = _paged(client, headers, f"/v1/apps/{app_id}/appInfos", {"limit": 10})
    if st != 200:
        return {"error": _explain_http_error(st, body, "store metadata")}
    info = _pick_info(infos)
    ilocs = []
    if info:
        st, ilocs, body = _paged(client, headers, f"/v1/appInfos/{info['id']}/appInfoLocalizations", {"limit": 200})
        if st != 200:
            return {"error": _explain_http_error(st, body, "store metadata")}
    names = {l["attributes"]["locale"]: l["attributes"] for l in ilocs}
    wanted = {x.strip() for x in locales.split(",") if x.strip()}
    out = []
    for l in vlocs:
        a, loc = l["attributes"], l["attributes"]["locale"]
        info_a = names.get(loc, {})
        if wanted and loc not in wanted:
            continue
        if wanted:
            out.append({"locale": loc, "name": info_a.get("name"), "subtitle": info_a.get("subtitle"),
                        "promotional_text": a.get("promotionalText"), "whats_new": a.get("whatsNew"),
                        "keywords": a.get("keywords"), "description": a.get("description"),
                        "marketing_url": a.get("marketingUrl"), "support_url": a.get("supportUrl")})
        else:
            out.append({"locale": loc, "name": info_a.get("name"), "subtitle": info_a.get("subtitle"),
                        "keywords": a.get("keywords"),
                        "whats_new_preview": (a.get("whatsNew") or "")[:80] or None,
                        "description_chars": len(a.get("description") or "")})
    # appStoreState is deprecated and reads READY_FOR_SALE on every shipped version, which looks like
    # dozens are live at once. Name the one Apple is serving, then list the rest as history.
    live = next((x for x in versions if x["app_store_state"] not in ("REPLACED_WITH_NEW_VERSION", "REMOVED_FROM_SALE")), None)
    rest = [x for x in versions if x is not live][:9]
    return {"app_id": app_id, "version": v,
            "live_version": f"{live['version']} ({live.get('app_version_state') or live['app_store_state']})" if live else None,
            "previous_versions": [x["version"] for x in rest] + ([f"…{len(versions) - len(rest) - 1} older"] if len(versions) > len(rest) + 1 else []),
            "versions_note": "Apple keeps a shipped version's state at READY_FOR_SALE, so only live_version is being served.",
            "app_info_state": info["attributes"].get("state") if info else None,
            "locales_count": len(vlocs), "localizations": out,
            "note": ("Summary per locale; pass locales='en-US,vi' for full text." if not wanted else None)}


def register_app_store_write_tools(mcp: FastMCP) -> None:
    """Register App Store Connect tools that change what customers see (plus the metadata read they depend on)."""

    @mcp.tool()
    def fetch_app_store_metadata(app_id: str, version: str = "", locales: str = "") -> str:
        """Read an iOS app's App Store text for one version: name, subtitle, keywords, promotional text,
        what's new, description, URLs — per locale.

        Without `locales` it returns a compact summary of every locale (apps often have 50+); pass
        locales="en-US,vi" for full text. Without `version` it picks the newest version not yet on sale,
        else the live one. Also reports each version's state — Apple only accepts edits to most fields
        while a version is editable; promotional text can change at any time.

        Args:
            app_id: Numeric App Store id.
            version: Version string, e.g. "4.2.0". Empty = newest unreleased, else live.
            locales: Comma-separated locales for full text, e.g. "en-US,vi".
        """
        try:
            headers, _ = _headers()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        with httpx.Client(timeout=60) as client:
            return json.dumps(fetch_metadata(client, headers, app_id, version, locales), indent=2, ensure_ascii=False)

    @mcp.tool()
    def respond_to_app_store_review(review_id: str, text: str, confirm: bool = False) -> str:
        """Post, or replace, the developer response to one App Store customer review. Public.

        Apple allows at most one response per review; posting again replaces it. Without confirm=True
        this only returns a preview: the review, any response it would replace, and the new text. Show
        that preview to the PM and get an explicit yes for THIS review before calling with confirm=True.
        Never batch-confirm replies.

        Args:
            review_id: Review id from fetch_app_store_reviews.
            text: The response, in the language of the review.
            confirm: True only after the PM approved this exact text for this review.
        """
        text = text.strip()
        if not text:
            return json.dumps({"error": "Empty response text."})
        try:
            headers, key_id = _headers()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        with httpx.Client(timeout=30) as client:
            review, existing, err = _review(client, headers, review_id)
            if err:
                return json.dumps({"error": err})
            plan = {"review": review, "replaces": existing, "new_response": text, "characters": len(text)}
            if not confirm:
                return json.dumps({"preview": plan, "next": "Show this to the PM. Only with their explicit approval of this "
                                   "exact text, call again with confirm=True."}, indent=2, ensure_ascii=False)
            payload = {"data": {"type": "customerReviewResponses", "attributes": {"responseBody": text},
                                "relationships": {"review": {"data": {"type": "customerReviews", "id": review_id}}}}}
            try:
                r = client.post(f"{API_BASE}/v1/customerReviewResponses", json=payload, headers=headers)
            except httpx.HTTPError as e:
                result = {"error": f"Network error — the reply may or may not have been posted: {e}. Check the review before retrying."}
                _audit(key_id, "respond_to_review", {"review_id": review_id}, {"replaced": existing, "text": text}, result)
                return json.dumps({**result, "review": review}, indent=2, ensure_ascii=False)
            if r.status_code not in (200, 201):
                result = {"error": _explain_http_error(r.status_code, _json(r), "review replies")}
            else:
                d = _json(r).get("data") or {}
                result = {"posted": True, "response_id": d.get("id"), "state": (d.get("attributes") or {}).get("state"),
                          "note": "Apple publishes after its own check; state moves from PENDING_PUBLISH to PUBLISHED."}
        _audit(key_id, "respond_to_review", {"review_id": review_id}, {"replaced": existing, "text": text}, result)
        return json.dumps({**result, "review": review}, indent=2, ensure_ascii=False)

    @mcp.tool()
    def delete_app_store_review_response(review_id: str, confirm: bool = False) -> str:
        """Delete the developer response on one App Store review. Without confirm=True, preview only.

        Args:
            review_id: The review whose response should go.
            confirm: True only after the PM approved deleting it.
        """
        try:
            headers, key_id = _headers()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        with httpx.Client(timeout=30) as client:
            review, existing, err = _review(client, headers, review_id)
            if err:
                return json.dumps({"error": err})
            if not existing:
                return json.dumps({"error": "This review has no developer response to delete.", "review": review})
            if not confirm:
                return json.dumps({"preview": {"review": review, "would_delete": existing},
                                   "next": "Call again with confirm=True after the PM approves."}, indent=2, ensure_ascii=False)
            try:
                r = client.delete(f"{API_BASE}/v1/customerReviewResponses/{existing['id']}", headers=headers)
                result = ({"deleted": True} if r.status_code == 204
                          else {"error": _explain_http_error(r.status_code, _json(r), "review replies")})
            except httpx.HTTPError as e:
                result = {"error": f"Network error — the reply may or may not have been deleted: {e}. Check the review before retrying."}
        _audit(key_id, "delete_review_response", {"review_id": review_id}, {"deleted": existing}, result)
        return json.dumps({**result, "review": review}, indent=2, ensure_ascii=False)

    @mcp.tool()
    def update_app_store_metadata(
        app_id: str,
        locale: str,
        version: str = "",
        promotional_text: str = "",
        whats_new: str = "",
        description: str = "",
        keywords: str = "",
        marketing_url: str = "",
        support_url: str = "",
        name: str = "",
        subtitle: str = "",
        clear: str = "",
        confirm: bool = False,
    ) -> str:
        """Change App Store text for one locale of an iOS app. Public once the version is live.

        Only the fields you pass change; empty means "leave as is". To empty a field, name it in `clear`.
        Without confirm=True, returns before → after for every field plus the version's state, and changes
        nothing. Promotional text can change at any time; the other version fields and name/subtitle only
        while Apple considers the version or app info editable — otherwise Apple refuses and the tool says so.
        Adding a new locale, submitting for review, pricing and screenshots are out of scope.

        Args:
            app_id: Numeric App Store id.
            locale: One locale, e.g. "en-US".
            version: Version string, e.g. "4.2.0" — required; the tool never picks one for a write.
            promotional_text, whats_new, description, keywords, marketing_url, support_url: version fields.
            name, subtitle: app-level fields (app info).
            clear: Comma-separated fields to empty — only promotional_text, whats_new, marketing_url.
            confirm: True only after the PM approved the exact before → after shown in the preview.
        """
        given_v = {api: val for arg, api in VERSION_FIELDS.items() if (val := locals()[arg].strip())}
        given_i = {api: val for arg, api in INFO_FIELDS.items() if (val := locals()[arg].strip())}
        to_clear = [x.strip() for x in clear.split(",") if x.strip()]
        bad = [x for x in to_clear if x not in CLEARABLE]
        if bad:
            return json.dumps({"error": f"Cannot clear {bad}; only {sorted(CLEARABLE)} may be emptied."})
        both = [x for x in to_clear if VERSION_FIELDS[x] in given_v]
        if both:
            return json.dumps({"error": f"{both} given a value and also named in clear — pick one."})
        given_v.update({VERSION_FIELDS[x]: None for x in to_clear})
        if not given_v and not given_i:
            return json.dumps({"error": "Nothing to change — pass at least one field."})
        if not version.strip():
            return json.dumps({"error": "Name the version to change (e.g. version='4.2.0'). A write never guesses the "
                               "version — fetch_app_store_metadata lists them with their states."})
        try:
            headers, key_id = _headers()
        except RuntimeError as e:
            return json.dumps({"error": str(e)})
        with httpx.Client(timeout=60) as client:
            versions, err = _versions(client, headers, app_id)
            if err:
                return json.dumps({"error": err + " Nothing was sent."})
            v = next((x for x in versions if x["version"] == version.strip()), None)
            if not v:
                return json.dumps({"error": f"No version '{version}'.", "versions": [f"{x['version']} ({x['app_store_state']})" for x in versions]})
            changes, targets, info_target = [], [], None
            if given_v:
                loc, have, err = _localization(client, headers, f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations", locale)
                if err:
                    return json.dumps({"error": err})
                if not loc:
                    return json.dumps({"error": f"Version {v['version']} has no '{locale}' localization; adding a locale is out of scope.", "locales": have})
                targets.append(("appStoreVersionLocalizations", loc["id"], given_v))
                changes += [{"field": k, "before": loc["attributes"].get(k), "after": val, "after_chars": len(val or "")} for k, val in given_v.items()]
            if given_i:
                st, infos, body = _paged(client, headers, f"/v1/apps/{app_id}/appInfos", {"limit": 10})
                if st != 200:
                    return json.dumps({"error": _explain_http_error(st, body, "store metadata")})
                info = _pick_info(infos)
                iloc, have, err = _localization(client, headers, f"/v1/appInfos/{info['id']}/appInfoLocalizations", locale) if info else (None, [], None)
                if err:
                    return json.dumps({"error": err})
                if not iloc:
                    return json.dumps({"error": f"No app-info localization '{locale}'.", "locales": have})
                targets.append(("appInfoLocalizations", iloc["id"], given_i))
                info_target = {"app_info_id": info["id"], "state": info["attributes"].get("state"),
                               "app_store_state": info["attributes"].get("appStoreState"),
                               "note": "Name and subtitle belong to the app, not to a version. If this app info is the "
                                       "live one, Apple usually refuses the change until a new version is being prepared."}
                changes += [{"field": k, "before": iloc["attributes"].get(k), "after": val, "after_chars": len(val)} for k, val in given_i.items()]
            # A change to the value already there is no change: drop it rather than send and audit it.
            same = [c["field"] for c in changes if (c["before"] or None) == (c["after"] or None)]
            changes = [c for c in changes if c["field"] not in same]
            targets = [(rt, rid, {k: v for k, v in attrs.items() if k not in same}) for rt, rid, attrs in targets]
            targets = [x for x in targets if x[2]]
            if not changes:
                return json.dumps({"error": f"Nothing to change — {same} already hold those values."})
            for c in changes:
                lim = LIMITS.get(c["field"])
                if lim:
                    c["limit"] = lim
                    if c["after_chars"] > lim:
                        c["over_limit_by"] = c["after_chars"] - lim
            over = [c for c in changes if "over_limit_by" in c]
            plan = {"app_id": app_id, "locale": locale, "version": v, "app_info": info_target, "changes": changes}
            if over:
                return json.dumps({"preview": plan, "refused": True, "error": "Over Apple's character limit: " +
                                   ", ".join(f"{c['field']} {c['after_chars']}/{c['limit']}" for c in over) +
                                   ". Nothing was sent."}, indent=2, ensure_ascii=False)
            if not confirm:
                return json.dumps({"preview": plan, "next": "Show before → after to the PM; call again with confirm=True only "
                                   "after they approve these exact values."}, indent=2, ensure_ascii=False)
            results = []
            for rtype, rid, attrs in targets:
                try:
                    r = client.patch(f"{API_BASE}/v1/{rtype}/{rid}", headers=headers,
                                     json={"data": {"type": rtype, "id": rid, "attributes": attrs}})
                    if r.status_code == 200:
                        # Apple answers with the updated resource; compare rather than trust the 200.
                        got = (_json(r).get("data") or {}).get("attributes") or {}
                        off = {k: got.get(k) for k, want in attrs.items() if (got.get(k) or None) != (want or None)}
                        outcome = {"updated": True} if not off else {
                            "error": "Apple answered 200 but the field(s) do not hold the new value: "
                                     f"{off}. Check App Store Connect before retrying."}
                    else:
                        outcome = {"error": _explain_http_error(r.status_code, _json(r), "store metadata")}
                except httpx.HTTPError as e:
                    # Audit what already went out: an earlier PATCH in this loop may have succeeded.
                    outcome = {"error": f"Network error — this part may or may not have been saved: {e}"}
                results.append({"resource": rtype, "fields": list(attrs), **outcome})
        _audit(key_id, "update_metadata", {"app_id": app_id, "locale": locale, "version": v["version"]}, {"changes": changes}, {"results": results})
        return json.dumps({"results": results, "changes": changes}, indent=2, ensure_ascii=False)

# pm-assistant-mcp

Local stdio MCP server with 32 tools for mobile product managers:

| Category | Tools |
|----------|-------|
| Computation | `plan_sprint`, `analyze_ab_test`, `analyze_app_reviews`, `analyze_aso_keywords`, `generate_release_notes`, `export_taxonomy_to_xlsx` |
| Per-app manifest | `get_project_context`, `list_project_contexts`, `save_project_context`, `update_project_context` |
| Knowledge base | `search_knowledge`, `index_documents`, `sync_knowledge_base`, `list_knowledge_documents`, `remove_knowledge_document` |
| App Store Connect (v1.31.0+) | `fetch_app_store_reviews` — customer reviews by app id, territory, rating; iOS only. `configure_app_store_connect` (v1.32.0) — set, replace or inspect the key. `fetch_app_store_review_summaries` (v1.36.0) — Apple's own summary of the reviews. `fetch_app_store_ratings` (v1.36.0) — average rating and count per storefront, public data, no key. `list_app_store_analytics_reports`, `fetch_app_store_analytics`, `create_app_store_analytics_request` (v1.37.0) — Apple's Analytics Reports: store funnel, downloads, installs and deletions, sessions; needs Admin, Sales and Reports or Finance. `fetch_app_store_sales_report` (v1.38.0) — Apple's Sales Reports: units, proceeds and subscriptions, summed per currency; needs Admin, Sales and Reports or Finance, plus the team's vendor number. `fetch_app_store_metadata`, `respond_to_app_store_review`, `delete_app_store_review_response`, `update_app_store_metadata` (v1.38.0) — read and change App Store text and review replies; every write previews first and only changes the store with `confirm=True` after the PM approves. See [App Store Connect key](#app-store-connect-key) and [the plan](docs/plans/app-store-connect.md). |
| GA4 (v1.1.0+) | `ga4_list_properties`, `ga4_get_property_details`, `ga4_get_custom_dimensions_and_metrics`, `ga4_run_report`, `ga4_run_realtime_report` |

**GA4 tools** (v1.1.0) replace the external `analytics-mcp` package (previously spawned via `uvx`). Native integration via `google-analytics-admin` + `google-analytics-data` SDKs — no more uvx/PATH issues in Claude Desktop Cowork. One-time auth: `gcloud auth application-default login` with a GA4-authorized Google account.

Paired with the [mobile-pm plugin](https://gitlab.com/hunghoang/mobile-pm-toolkit) (Claude Desktop Cowork skills). Plugin drives workflows, this package powers the math + knowledge base.

Ships a pre-built ChromaDB index of team playbooks (retention, activation, growth strategy, feature strategy, data taxonomy, metric investigation, paywall + onboarding experiment analysis, first product analysis, naming conventions, operational playbooks) so `search_knowledge` works instantly after install — no Docling + embedding wait.

## Install

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`).

```bash
uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
```

Repo is public — no SSH key, no token, no account needed.

<details>
<summary>Alternative URLs (SSH or private-repo auth)</summary>

```bash
# SSH (if you have GitLab SSH access):
uv tool install "git+ssh://git@gitlab.com/hunghoang/pm-assistant-mcp.git"

# HTTPS + Personal Access Token (if repo is later made private):
uv tool install "git+https://oauth2:<YOUR_PAT>@gitlab.com/hunghoang/pm-assistant-mcp.git"

# Local clone (offline / dev):
git clone https://gitlab.com/hunghoang/pm-assistant-mcp.git
uv tool install ./pm-assistant-mcp
```
</details>

Verify:

```bash
pm-assistant --help  # or just: which pm-assistant
```

## Wire into Claude Desktop

### Main chat — one-liner installer (v1.2.0+)

```bash
pm-assistant-install
```

Auto-merges `pm-assistant` into `claude_desktop_config.json` with an absolute command path (so Claude Desktop GUI doesn't need your shell PATH). Backs up the existing config first. On macOS the config is at `~/Library/Application Support/Claude/claude_desktop_config.json`; Linux and Windows paths auto-detected.

Other modes:
```bash
pm-assistant-install --dry-run     # preview the diff, don't write
pm-assistant-install --uninstall   # remove the entry
pm-assistant-install --config /custom/path/config.json
```

Restart Claude Desktop (Cmd+Q → reopen). 32 tools available in main chat.

### Cowork Projects (via mobile-pm plugin)

Install the plugin — its `.mcp.json` already references the `pm-assistant` command:

```
/plugin marketplace add thientranhung/astraler-plugins
/plugin install astra-mobile-method@astraler-plugins --scope local
```

Plugin spawns `pm-assistant` stdio, same 32 tools work in any Cowork Project.

## Update

```bash
uv tool upgrade pm-assistant-mcp
# or:
uv tool install --force "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
```

Then restart Claude Desktop.

## App Store Connect key

**Why a key.** Apple does not publish customer reviews through its API anonymously. Every App Store Connect API call is signed with a *team API key*, and a key only sees the apps of the team that issued it. So `/app-review-analysis` needs one key per Apple developer team, created once by someone with access to that team.

**Where to get it** (once, ~2 minutes):

1. Sign in to [App Store Connect](https://appstoreconnect.apple.com) with an account on the team that owns the app.
2. **Users and Access → Integrations → Team Keys → Generate API Key** (the "+" button).
3. Name it, choose role **Admin**, **App Manager** or **Customer Support** — lower roles (Developer, Marketing) cannot read reviews.
4. **Download** the `AuthKey_XXXXXXXXXX.p8`. Apple allows this download **exactly once**; keep the file somewhere private, e.g. `~/.claude-pm-data/`.
5. Note the **Key ID** (10 characters, on that key's row) and the **Issuer ID** (a UUID at the top of the Team Keys page).

**Then tell the server**, in any chat with the plugin:

```
configure_app_store_connect(key_id="XXXXXXXXXX", issuer_id="<uuid>", private_key_path="~/.claude-pm-data/AuthKey_XXXXXXXXXX.p8", vendor_number="<vendor number>")
```

It signs a request with the key, asks Apple which apps the key can see, and only then writes `<data dir>/app-store-connect.json` (mode 600, containing the *path* to the `.p8`, not its contents). A key that fails is not saved, so it can never replace a working one. `private_key_path` is optional (v1.38.1): the server looks for `AuthKey_<key_id>.p8` in the data dir, `~/Downloads`, `~/Desktop` and `~/Documents`, and once Apple accepts the key copies it into the data dir with mode 600 (the original is left for the PM to delete). Call it with no arguments to see the current key, vendor number and its team's apps. `vendor_number` alone (v1.38.1) saves just that; replacing the key keeps it when the new key is from the same team (issuer).

**Changing the key**: run `configure_app_store_connect` again with the new values. **Two teams**: the file holds one key; switch with the same call. Environment variables `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_PRIVATE_KEY_PATH` override the file if set.

**Which role for which area.** Reviews and ratings need Admin, App Manager or Customer Support. Analytics Reports and Sales Reports need Admin, Sales and Reports or Finance. Replying to reviews (`respond_to_app_store_review`, `delete_app_store_review_response`) needs Admin, App Manager or Customer Support (Apple: Customer Support "responds to customer reviews"). Editing store text (`update_app_store_metadata`) needs App Manager or Admin. Don't hand a PM a full-permission Admin key — ask the team's Apple developer account holder for a key scoped to only the roles the PM needs.

**Sales Reports need a vendor number too**, on top of the role. `fetch_app_store_sales_report` takes it three ways, first match wins: the `vendor_number` argument, the `ASC_VENDOR_NUMBER` environment variable, or `"vendorNumber"` in `<data dir>/app-store-connect.json`. It is on App Store Connect → Payments and Financial Reports, top left.

**Never paste the contents of a `.p8` file into chat.** Only its path.

**Writes are public.** `respond_to_app_store_review`, `delete_app_store_review_response` and `update_app_store_metadata` change what customers see. Each one previews the exact change and does nothing until called again with `confirm=True`, after the PM approves that exact change — one approval per reply, per locale, per change, never a batch. Every write is appended to `<data dir>/app-store-connect-writes.jsonl`. Character limits (from asc-cli) are checked before anything is sent. `update_app_store_metadata` requires a named version — it never guesses one. `clear=` empties promotional_text, whats_new or marketing_url (not yet tried live); other fields cannot be cleared. After each write the tool compares Apple's returned value with the intended one.

**Google Play** has no equivalent here. Play reviews need a Play Console export or a Play Developer API service account, which this server does not wrap yet.

## User data

- **Bundled KB** (ships with the wheel): `<python-site-packages>/pm_assistant/bundled_data/` — read-only, refreshed on every upgrade.
- **User's live data** (writable): `~/.claude-pm-data/` (override with `PM_DATA_DIR` env).
  - `~/.claude-pm-data/raw/` — your personal PDFs / team docs to index
  - `~/.claude-pm-data/index/` — active ChromaDB index (bootstrapped from bundled on first use)
  - `~/.claude-pm-data/processed/` — Docling chunk cache

Updates never clobber `PM_DATA_DIR`. To reset, delete `~/.claude-pm-data/index/` and the next search auto-bootstraps from the fresh bundled copy.

## Develop

```bash
git clone git@gitlab.com:hunghoang/pm-assistant-mcp.git
cd pm-assistant-mcp
uv sync
uv run pm-assistant  # runs the MCP server over stdio — use `mcp inspector` to poke
```

## License

Proprietary — internal use by Astraler Technology.

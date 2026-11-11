# GA4 Setup for pm-assistant

GA4 reporting (`/astra-mobile-weekly-report`, `/astra-mobile-first-product-analysis`, and any skill that calls
`ga4_*` tools) is **not** a Claude Connector. The GA4 tools are bundled natively inside
`pm-assistant-mcp` and authenticate through **Google Application Default Credentials (ADC)**.
They can read whatever GA4 properties the ADC identity has been granted access to.

There are two ways to provide that identity. **For most teams — and mandatory for
`astraler.com` — use Path A (shared service account).** Path B documents the one-time
admin work that makes Path A possible (and how to rotate the key).

> **Just need to get set up?** If the service account key already exists, follow the 2-minute
> [`GA4-QUICKSTART.md`](GA4-QUICKSTART.md) instead of this full guide.

---

## Why not just `gcloud auth application-default login`?

The individual login flow (what older docs described) **does not work on a Google Workspace
that blocks sensitive scopes**. On `astraler.com` it fails with **"This app is blocked"**
because the org policy forbids the gcloud OAuth client from requesting the
`analytics.readonly` scope. A **service account** sidesteps the consent screen entirely and
can request the scope freely — so it is the reliable path for the whole team.

If your Google account is on a Workspace that does *not* block this (or a personal Gmail with
GA access), the individual flow still works — see [Appendix](#appendix-individual-login-only-if-not-blocked).

---

## Path A — Teammate setup (shared service account key)

Everyone on the team does **only this**. No `gcloud`, no login, no API enabling, no GA4 admin
rights required — all of that was done once (Path B).

You need **one file**: `ga4-sa.json` (the service account key). Get it from your team's
**password manager / secure vault** — see [Security](#security--rotation). Then:

**1. Install pm-assistant-mcp** (needed for all PM tools, not just GA4):

```bash
uv tool install git+ssh://git@gitlab.com/hunghoang/pm-assistant-mcp.git
```

**2. Drop the key at the ADC well-known path** — this is where pm-assistant auto-reads it,
including when Claude Desktop launches it (GUI apps don't inherit shell env vars, so this
file-based location is what makes it reliable):

```bash
mkdir -p ~/.config/gcloud
cp /path/to/ga4-sa.json ~/.config/gcloud/application_default_credentials.json
chmod 600 ~/.config/gcloud/application_default_credentials.json
```

> Already logged in to gcloud personally? This overwrites your user ADC. Back it up first:
> `cp ~/.config/gcloud/application_default_credentials.json{,.user-bak}`

**3. Verify** — paste into a terminal; it should print a non-zero account count:

```bash
uv run --with google-auth --with requests python - <<'PY'
import google.auth, google.auth.transport.requests as tr, requests
c,_ = google.auth.default(scopes=["https://www.googleapis.com/auth/analytics.readonly"])
c.refresh(tr.Request())
r = requests.get("https://analyticsadmin.googleapis.com/v1beta/accountSummaries",
                 headers={"Authorization": f"Bearer {c.token}"})
print(r.status_code, "→", len(r.json().get("accountSummaries", [])), "account(s)")
PY
```

Expected: `200 → N account(s)` with `N ≥ 1`. Then **restart Claude Desktop** and run
`/astra-mobile-weekly-report` — it should list your GA4 apps.

If you see `200 → 0 account(s)`, the key works but this SA hasn't been granted your app's GA4
property yet → ask the admin to add it (Path B, step 3).

---

## Path B — Admin one-time setup (how the SA is created & granted)

Do this **once** for the whole team. Requires: GCP access to a host project (we use
`astraler-data-lake`) and a **GA4 Administrator** to grant the SA (step 3).

**1. Enable the APIs + create the service account** (on the host/quota project):

```bash
gcloud config set project astraler-data-lake
gcloud services enable analyticsadmin.googleapis.com analyticsdata.googleapis.com

gcloud iam service-accounts create ga4-reader \
  --project=astraler-data-lake \
  --display-name="GA4 Reader for pm-assistant"
```

**2. Create the key file** to distribute:

```bash
gcloud iam service-accounts keys create ga4-sa.json \
  --iam-account=ga4-reader@astraler-data-lake.iam.gserviceaccount.com
```

**3. Grant the SA read access in GA4** — a **GA4 Administrator** does this in the GA4 UI:

> GA4 → **Admin** (⚙) → **Account access management** → **"+"** → **Add users**
> Email: `ga4-reader@astraler-data-lake.iam.gserviceaccount.com`
> Role: **Viewer**

Granting at the **Account** level covers every property under it. To expose only one app,
grant at that property's **Property access management** instead. Apps under a *different*
GA4 account need the SA added to that account too.

**4. Distribute `ga4-sa.json`** to teammates via the secure vault, and they follow Path A.

The SA has **no GCP IAM roles** — it can *only* read the GA4 properties it's explicitly
granted. Its own project (`astraler-data-lake`) is the API quota/billing project.

---

## Security & rotation

The key is a **long-lived secret with read access to all granted GA4 data**. Treat it like a
password:

- ✅ Distribute via **password manager** (1Password / Bitwarden shared vault) or an encrypted channel.
- ❌ **Never** commit it to git, paste it in Slack/chat, or email it in plaintext.
  (`ga4-sa.json` and `*-sa.json` should be in `.gitignore`.)
- 🔄 **Rotate** if it leaks or a team member with a copy leaves — delete the old key, mint a new one, redistribute:
  ```bash
  gcloud iam service-accounts keys list \
    --iam-account=ga4-reader@astraler-data-lake.iam.gserviceaccount.com   # find KEY_ID
  gcloud iam service-accounts keys delete KEY_ID \
    --iam-account=ga4-reader@astraler-data-lake.iam.gserviceaccount.com
  gcloud iam service-accounts keys create ga4-sa.json \
    --iam-account=ga4-reader@astraler-data-lake.iam.gserviceaccount.com
  ```

---

## After setup — wire GA4 into the toolkit

1. Ask *"list GA4 properties"* (or run the verify snippet) to see each app's `property_id`.
2. Run `/astra-mobile-project-init <slug>` per app and fill in **GA4 property id** → saved to
   `analytics.ga4.property_id` in the app manifest. Every GA4 skill then reads it automatically.
3. Run `/astra-mobile-weekly-report` → pick the app → get the HTML dashboard.

---

## Troubleshooting

| Symptom | Cause & fix |
|---|---|
| `This app is blocked` during `gcloud auth application-default login` | Workspace blocks the OAuth scope. Use Path A (service account) instead. |
| `403 ... insufficient authentication scopes` | ADC token lacks `analytics.readonly`. A user login without the scope; use the SA key (it self-scopes). |
| `200 → 0 account(s)` | SA authenticates but isn't granted any GA4 property → Path B step 3. |
| `PERMISSION_DENIED` / `... API has not been used` | APIs not enabled on the quota project → Path B step 1. |
| pm-assistant GA4 tools missing | Old server. Upgrade: `uv tool upgrade pm-assistant-mcp` (needs v1.1.0+). |

---

## Appendix — individual login (only if not blocked)

If your account is **not** on a scope-blocking Workspace, you can skip the service account and
authenticate as yourself — but you must include the analytics scope explicitly:

```bash
gcloud auth application-default login \
  --scopes=openid,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/analytics.readonly
gcloud auth application-default set-quota-project <your-gcp-project>
gcloud services enable analyticsadmin.googleapis.com analyticsdata.googleapis.com
```

Your Google account must already have at least **Viewer** on the GA4 property. If login is
blocked, fall back to Path A.

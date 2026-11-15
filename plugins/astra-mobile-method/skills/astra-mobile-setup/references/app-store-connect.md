# Setup: App Store Connect key

> Part of `/astra-mobile-setup`. Read it for iOS apps in every mode, including `refresh` and `fill`: the key is per machine, not per app.

- **App Store Connect API key** (iOS apps; not stored in the manifest — one key per machine, for the whole team). Eleven tools use it: reviews and Apple's review summaries, the store funnel from Analytics Reports, Sales Reports, store text, review replies. Check it in every mode, including `refresh` and `fill`, because it is per machine, not per app:
  1. Call `configure_app_store_connect()` with no arguments, and read its answer. Decide from what it returns, never from the tool's listed parameters — a conversation that began before an update still shows the old list.
     - **No `vendor_number` field in the answer at all** (not even `null`): the plugin's `astraler-pm` server is out of date. Say exactly one thing: update the plugin (`/plugin marketplace update astraler-plugins`, then `/plugin update astra-mobile-method@astraler-plugins`), then restart Claude Code (`/exit`, then `claude`) so the MCP server reloads. Then stop this sub-step and continue the wizard.
  2. **Configured** (one of the two branches of step 1) — say which key, and confirm this app's App Store id is in the apps it lists (if not, the key is from another team: say so). If `vendor_number` is empty, ask for it — Sales Reports need it — and save it with `configure_app_store_connect(vendor_number=...)`.
  3. **Not configured** (the other branch) — walk the PM through it, one step at a time, instead of skipping:
     - Ask whether they received the team's App Store Connect key message (Key ID, Issuer ID, vendor number, and a file named `AuthKey_<KeyID>.p8`). If not, tell them to ask whoever manages the team's Apple account, and move on — nothing else in this wizard depends on it.
     - Ask them to save the attached file (Downloads is fine) and paste the message text here. Never ask them to open or paste the file itself.
     - Call `configure_app_store_connect(key_id, issuer_id, vendor_number=...)` with the values from the message. The tool finds the file, checks it with Apple, and copies it into the data folder. If it answers with `delete_original`, tell the PM they can delete the file from Downloads now.
     - If it reports the file was not found, ask the PM where they saved it and pass `private_key_path`.
  4. **In every case, including when the key is already configured:** never suggest editing `app-store-connect.json` by hand, and never put the key, Key ID or vendor number in the manifest or PM Notes. The tool is the only writer of that file, and a hand edit with the wrong field name silently does nothing.

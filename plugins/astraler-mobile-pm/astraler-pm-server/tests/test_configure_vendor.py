"""configure_app_store_connect keeps the vendor number (Sales Reports need it) across key changes."""

import asyncio
import json

from fastmcp import Client, FastMCP

from pm_assistant.tools import app_store_connect as a

PEM = "-----BEGIN PRIVATE KEY-----\nMIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg\n-----END PRIVATE KEY-----\n"


def setup(tmp_path, monkeypatch):
    data = tmp_path / "data"
    data.mkdir()
    monkeypatch.setattr(a, "_data_dir", lambda: data)
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setattr(a, "_token", lambda creds: "tok")
    monkeypatch.setattr(a, "_list_apps", lambda client, headers: (200, [{"id": "1", "name": "App"}]))
    for v in ("ASC_KEY_ID", "ASC_ISSUER_ID", "ASC_PRIVATE_KEY_PATH", "ASC_PRIVATE_KEY", "ASC_VENDOR_NUMBER"):
        monkeypatch.delenv(v, raising=False)
    key = tmp_path / "AuthKey_K.p8"
    key.write_text(PEM)
    mcp = FastMCP("t")
    a.register_app_store_connect_tools(mcp)

    def call(**kw):
        async def go():
            async with Client(mcp) as c:
                return json.loads((await c.call_tool("configure_app_store_connect", kw)).content[0].text)
        return asyncio.run(go())
    return call, str(key)


def cfg(tmp_path):
    return json.loads((tmp_path / "data" / a.CREDENTIALS_FILE).read_text())


def test_vendor_alone_needs_a_key_first(tmp_path, monkeypatch):
    call, _ = setup(tmp_path, monkeypatch)
    assert "Set the key first" in call(vendor_number="92905214")["error"]


def test_vendor_saved_and_kept_for_same_team(tmp_path, monkeypatch):
    call, key = setup(tmp_path, monkeypatch)
    call(key_id="K1", issuer_id="team-a", private_key_path=key)
    assert call(vendor_number="92905214")["vendor_number"] == "92905214"
    r = call(key_id="K2", issuer_id="team-a", private_key_path=key)
    assert r["vendor_number"] == "92905214" and cfg(tmp_path)["keyId"] == "K2"


def test_vendor_dropped_when_team_changes(tmp_path, monkeypatch):
    call, key = setup(tmp_path, monkeypatch)
    call(key_id="K1", issuer_id="team-a", private_key_path=key, vendor_number="111")
    r = call(key_id="K3", issuer_id="team-b", private_key_path=key)
    assert r["vendor_number"] is None and "vendorNumber" not in cfg(tmp_path)


def test_vendor_must_be_digits(tmp_path, monkeypatch):
    call, _ = setup(tmp_path, monkeypatch)
    assert "digits only" in call(vendor_number="abc")["error"]


def test_key_file_found_in_downloads_and_copied_privately(tmp_path, monkeypatch):
    call, _ = setup(tmp_path, monkeypatch)
    dl = tmp_path / "Downloads"
    dl.mkdir()
    (dl / "AuthKey_K9K9K9K9K9.p8").write_text(PEM)
    r = call(key_id="K9K9K9K9K9", issuer_id="team-a", vendor_number="92905214")
    home_copy = tmp_path / "data" / "AuthKey_K9K9K9K9K9.p8"
    assert r["found_automatically"] and r["key_file"] == str(home_copy)
    assert home_copy.read_text() == PEM and (home_copy.stat().st_mode & 0o777) == 0o600
    assert "Downloads" in r["delete_original"] and (dl / "AuthKey_K9K9K9K9K9.p8").exists()  # never deleted for the PM
    c = cfg(tmp_path)
    assert c["privateKeyPath"] == str(home_copy) and c["vendorNumber"] == "92905214"
    assert ((tmp_path / "data" / a.CREDENTIALS_FILE).stat().st_mode & 0o777) == 0o600


def test_missing_key_file_says_where_it_looked(tmp_path, monkeypatch):
    call, _ = setup(tmp_path, monkeypatch)
    r = call(key_id="NOPENOPE00", issuer_id="team-a")
    assert "Downloads" in r["error"] and not (tmp_path / "data" / a.CREDENTIALS_FILE).exists()


def test_exact_name_preferred_folders_skipped_wildcards_refused(tmp_path, monkeypatch):
    call, _ = setup(tmp_path, monkeypatch)
    dl = tmp_path / "Downloads"
    dl.mkdir()
    (dl / "AuthKey_ABCDE12345 (0).p8").mkdir()          # a folder with a matching name
    (dl / "AuthKey_ABCDE12345 (1).p8").write_text(PEM)
    (dl / "AuthKey_ABCDE12345.p8").write_text(PEM)
    r = call(key_id="ABCDE12345", issuer_id="team-a")
    assert r["found_automatically"]
    assert "AuthKey_ABCDE12345.p8," in r["delete_original"] + "," and "(1)" in r["delete_original"]
    assert "10 capital letters" in call(key_id="*", issuer_id="team-a")["error"]

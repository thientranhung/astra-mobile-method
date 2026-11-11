"""Per-project JSON storage and the one-way copy from ~/.claude-pm-data."""
import hashlib
import json
import shutil
from pathlib import Path

import pytest

FIXTURE = Path(__file__).parent / "fixtures" / "legacy-my-app.md"


@pytest.fixture
def homes(tmp_path, monkeypatch):
    home = tmp_path / "astraler"
    legacy = tmp_path / "legacy"
    (legacy / "project-context").mkdir(parents=True)
    shutil.copy(FIXTURE, legacy / "project-context" / "my-app.md")
    (legacy / "project-context" / "_template.md").write_text("ignored")
    (legacy / "app-store-connect.json").write_text('{"keyId": "TEST", "issuerId": "x"}')
    monkeypatch.setenv("ASTRALER_PM_HOME", str(home))
    monkeypatch.setenv("PM_LEGACY_DATA_DIR", str(legacy))
    monkeypatch.delenv("PM_DATA_DIR", raising=False)
    monkeypatch.delenv("ASTRALER_PM_NO_MIGRATION", raising=False)
    return home, legacy


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def test_migration_copies_and_never_touches_legacy(homes):
    from pm_assistant import storage
    from pm_assistant.tools.project_context import _parse_legacy_markdown, _render_manifest_file, _parse_manifest_file
    home, legacy = homes
    before = {p: _sha(p) for p in legacy.rglob("*") if p.is_file()}

    copied = storage.migrate_legacy(_parse_legacy_markdown, _render_manifest_file)
    assert len(copied) == 2  # my-app manifest + App Store config; _template.md skipped

    target = home / "my-app" / "project.json"
    data = json.loads(target.read_text())
    assert data["$schema"] == "../_shared/project.schema.json"
    assert data["schema_version"] == 5 and data["app"]["slug"] == "my-app"
    assert (home / "_shared" / "app-store-connect.json").is_file()
    assert (home / "_runtime" / "migration.json").is_file()
    assert storage.project_slugs() == ["my-app"]

    # legacy untouched, byte for byte
    assert before == {p: _sha(p) for p in legacy.rglob("*") if p.is_file()}

    # JSON round trip keeps every field the markdown had
    assert _parse_manifest_file(target) == _parse_legacy_markdown(legacy / "project-context" / "my-app.md")

    # second run copies nothing and does not overwrite
    target.write_text(target.read_text().replace('"My App"', '"Edited"'))
    assert storage.migrate_legacy(_parse_legacy_markdown, _render_manifest_file) == []
    assert '"Edited"' in target.read_text()


def test_newer_schema_is_refused(homes):
    from pm_assistant.tools.project_context import _parse_manifest_file
    home, _ = homes
    p = home / "future" / "project.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"schema_version": 99, "app": {"slug": "future", "name": "F"}}))
    with pytest.raises(ValueError, match="newer than"):
        _parse_manifest_file(p)

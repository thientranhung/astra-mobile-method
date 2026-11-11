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
    assert data["schema_version"] == 6 and data["app"]["slug"] == "my-app"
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


def test_v5_manifest_loads_without_stage_and_keeps_it_on_write(homes):
    """A v5 file (no stage, no waiting_on) reads as unset, then a v6 write round-trips both."""
    from pm_assistant.tools.project_context import _parse_manifest_file, _write_manifest
    home, _ = homes
    p = home / "old" / "project.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"schema_version": 5, "app": {"slug": "old", "name": "Old"}}))
    ctx = _parse_manifest_file(p)
    assert ctx.stage is None and ctx.waiting_on == [] and ctx.schema_version == 6

    ctx = ctx.model_copy(update={"stage": "design"})
    from pm_assistant.models.schemas import ProjectWaitingOn
    ctx.waiting_on.append(ProjectWaitingOn(what="Figma", expected="2026-11-20"))
    _write_manifest(p, ctx)
    again = _parse_manifest_file(p)
    assert again.stage == "design" and again.waiting_on[0].what == "Figma"


def test_unknown_stage_is_rejected(homes):
    from pm_assistant.tools.project_context import _parse_manifest_file
    home, _ = homes
    p = home / "bad" / "project.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"schema_version": 6, "app": {"slug": "bad", "name": "B"}, "stage": "beta"}))
    with pytest.raises(Exception, match="stage"):
        _parse_manifest_file(p)


def test_get_project_context_shows_stage_and_overdue_wait(homes):
    import asyncio
    from fastmcp import FastMCP
    from pm_assistant.tools.project_context import register_project_context_tools
    home, _ = homes
    p = home / "spark" / "project.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"schema_version": 6, "app": {"slug": "spark", "name": "Spark"}, "stage": "design",
                             "waiting_on": [{"what": "Figma screens", "who": "designer", "expected": "2000-01-01"}]}))
    mcp = FastMCP("t")
    register_project_context_tools(mcp)
    from fastmcp import Client

    async def call():
        async with Client(mcp) as c:
            return await c.call_tool("get_project_context", {"input": {"slug": "spark"}})
    text = asyncio.run(call()).content[0].text
    assert "**Stage:** design (pre-launch)" in text
    assert "Figma screens" in text and "overdue" in text

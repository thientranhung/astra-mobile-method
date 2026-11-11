"""Where Astraler PM keeps its data. The one place that decides it.

    ~/.claude-astraler-pm/                 (override: ASTRALER_PM_HOME; PM_DATA_DIR still honoured)
    ├── <project-slug>/                    one folder per app / project
    │   └── project.json                   the manifest (ProjectContext), plain JSON
    │       ...                            room for more per-project files (exports, snapshots, sqlite)
    ├── _shared/                           not a project: slugs cannot start with "_"
    │   ├── project.schema.json            JSON Schema of project.json, regenerated on every save
    │   ├── app-store-connect.json         App Store Connect key config (points at the .p8)
    │   └── app-store-connect-writes.jsonl audit log of store writes
    └── _runtime/                          machine state (venv, migration record); safe to delete

Data never lives inside the plugin folder: a plugin update replaces that folder.

Migration: the first time the server starts, manifests and the App Store config found in the
old ~/.claude-pm-data/ (pm-assistant-mcp, Claude Desktop) are COPIED here. The old folder is
never modified, so a Desktop install keeps working.
"""
from __future__ import annotations

import json
import logging
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger("astraler-pm.storage")

MANIFEST_FILE = "project.json"
SCHEMA_FILE = "project.schema.json"
SHARED = "_shared"
RUNTIME = "_runtime"
LEGACY_ROOT = Path.home() / ".claude-pm-data"


def data_root() -> Path:
    raw = os.environ.get("ASTRALER_PM_HOME") or os.environ.get("PM_DATA_DIR") or str(Path.home() / ".claude-astraler-pm")
    return Path(raw).expanduser().resolve()


def shared_dir() -> Path:
    d = data_root() / SHARED
    d.mkdir(parents=True, exist_ok=True)
    return d


def project_dir(slug: str) -> Path:
    return data_root() / slug


def manifest_path(slug: str) -> Path:
    return project_dir(slug) / MANIFEST_FILE


def project_slugs() -> list[str]:
    root = data_root()
    if not root.is_dir():
        return []
    return sorted(p.name for p in root.iterdir() if p.is_dir() and not p.name.startswith(("_", ".")) and (p / MANIFEST_FILE).is_file())


def write_json_atomic(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def migrate_legacy(parse_legacy_manifest, render_manifest) -> list[str]:
    """Copy manifests and the App Store config from ~/.claude-pm-data. Never overwrites, never deletes.

    parse_legacy_manifest(path) -> ProjectContext and render_manifest(ctx) -> dict are passed in by
    project_context.py, which owns the format, so this module stays free of the schema.
    """
    if os.environ.get("ASTRALER_PM_NO_MIGRATION"):
        return []
    legacy = Path(os.environ.get("PM_LEGACY_DATA_DIR") or LEGACY_ROOT).expanduser()
    if not legacy.is_dir() or legacy.resolve() == data_root():
        return []
    done: list[str] = []
    src_dir = legacy / "project-context"
    if src_dir.is_dir():
        for f in sorted(src_dir.glob("*.md")):
            if f.name.startswith("_"):
                continue
            try:
                ctx = parse_legacy_manifest(f)
                target = manifest_path(ctx.app.slug)
                if target.exists():
                    continue
                write_json_atomic(target, render_manifest(ctx))
                done.append(f"{f} -> {target}")
            except Exception as e:  # a broken legacy file must not stop the server
                logger.warning("legacy manifest %s not migrated: %s", f, e)
    asc = legacy / "app-store-connect.json"
    if asc.is_file():
        target = shared_dir() / "app-store-connect.json"
        if not target.exists():
            shutil.copy2(asc, target)
            done.append(f"{asc} -> {target}")
    if done:
        write_json_atomic(data_root() / RUNTIME / "migration.json",
                          {"migrated_at": datetime.now(timezone.utc).isoformat(), "from": str(legacy), "copied": done})
    return done

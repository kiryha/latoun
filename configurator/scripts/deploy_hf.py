"""Publish a self-contained read-only release without cloning or pushing local Git.

Run with --prepare-only to inspect the exact upload under .tmp/hf-deploy/.
Authentication uses `hf auth login`; never put a token in this script.
"""

from __future__ import annotations

import argparse
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile

WEB_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = WEB_ROOT.parent
TEMPLATE = WEB_ROOT / "deploy" / "huggingface"
DEFAULT_SPACE = "kiryha-krysko/latoun"
# Only these remote paths are managed/replaced. Never upload the repository root.
MANAGED_PATHS = ["backend/**", "frontend/**", "config/**", "data/**"]


def copy_tree(source: Path, destination: Path) -> None:
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if any(part.startswith(".") or part in {"__pycache__", "backup", "node_modules"} for part in relative.parts):
            continue
        if path.suffix == ".pyc" or not path.is_file():
            continue
        if not path.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"File escapes deployment source: {relative}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def validate_release(stage: Path) -> None:
    public = stage / "frontend" / "public"

    def require_public_file(url: str) -> None:
        if not url.startswith("/") or url.startswith("//") or "\\" in url:
            raise ValueError(f"Expected a same-origin public asset URL: {url}")
        target = (public / url.lstrip("/")).resolve()
        if not target.is_relative_to(public.resolve()) or not target.is_file():
            raise ValueError(f"Missing or unsafe public asset: {url}")

    manifest = json.loads((stage / "config/wall_plates/asset_manifest.json").read_text(encoding="utf-8"))
    folder = manifest.get("properties", {}).get("glb_folder", "/assets/wall_plates/")
    for entry in manifest["parts"].values():
        if entry.get("is_active", True):
            require_public_file(folder.rstrip("/") + "/" + entry["file"])
    require_public_file("/hdri/historic_cloister_passage_1k.hdr")
    with closing(sqlite3.connect(stage / "data/latoun.sqlite")) as database:
        if database.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Database snapshot failed integrity check")
        if database.execute("PRAGMA foreign_key_check").fetchone():
            raise ValueError("Database snapshot has broken foreign keys")
        for table in ("materials", "module_types", "finish_schemes", "material_assignments"):
            if not database.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]:
                raise ValueError(f"Database snapshot has no {table}; run local setup first")
        for normal, roughness in database.execute(
            "SELECT normal_texture_path, roughness_texture_path FROM materials"
        ):
            for url in (normal, roughness):
                if url:
                    require_public_file(url)


def prepare_release(stage: Path) -> None:
    for name in ("Dockerfile", "README.md", ".dockerignore"):
        shutil.copy2(TEMPLATE / name, stage / name)
    (stage / ".gitattributes").write_text(
        "*.glb filter=lfs diff=lfs merge=lfs -text\n"
        "*.hdr filter=lfs diff=lfs merge=lfs -text\n"
        "*.sqlite filter=lfs diff=lfs merge=lfs -text\n", encoding="utf-8"
    )
    copy_tree(WEB_ROOT / "backend/app", stage / "backend/app")
    shutil.copy2(WEB_ROOT / "backend/requirements.txt", stage / "backend/requirements.txt")
    for name in ("src", "public"):
        copy_tree(WEB_ROOT / "frontend" / name, stage / "frontend" / name)
    for path in (WEB_ROOT / "frontend").iterdir():
        if path.is_file() and (path.name in {"package.json", "package-lock.json", "index.html", "vite.config.ts"} or path.name.startswith("tsconfig") and path.suffix == ".json"):
            shutil.copy2(path, stage / "frontend" / path.name)
    copy_tree(WEB_ROOT / "config", stage / "config")
    database_path = WEB_ROOT / "data/latoun.sqlite"
    if not database_path.is_file():
        raise ValueError("Local database missing. Run configurator/setup_local.bat first.")
    (stage / "data").mkdir()
    # SQLite's backup API makes a consistent snapshot even with the local app open.
    with closing(sqlite3.connect(database_path.as_uri() + "?mode=ro", uri=True)) as source:
        with closing(sqlite3.connect(stage / "data/latoun.sqlite")) as destination:
            source.backup(destination)
    validate_release(stage)
    files = {
        path.relative_to(stage).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(stage.rglob("*")) if path.is_file()
    }
    (stage / "release.json").write_text(json.dumps({
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mode": "read-only-preview",
        "sha256": files,
    }, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--space", default=DEFAULT_SPACE)
    parser.add_argument("--prepare-only", action="store_true", help="Prepare and retain an inspectable upload; no network access")
    parser.add_argument("--message", default="Deploy Latoun configurator")
    args = parser.parse_args()
    staging_parent = REPO_ROOT / ".tmp" / "hf-deploy"
    staging_parent.mkdir(parents=True, exist_ok=True)
    if args.prepare_only:
        stage = Path(tempfile.mkdtemp(prefix="release-", dir=staging_parent))
        prepare_release(stage)
        print(f"Prepared release: {stage}")
        return

    from huggingface_hub import HfApi, get_token
    from huggingface_hub.utils import disable_progress_bars
    disable_progress_bars()
    if not get_token():
        raise SystemExit("No Hugging Face login found. Run `hf auth login` first.")
    api = HfApi()
    info = api.space_info(args.space)
    if info.sdk != "docker":
        raise SystemExit("Set the Space SDK to Docker before publishing.")
    with tempfile.TemporaryDirectory(prefix="release-", dir=staging_parent) as temporary:
        stage = Path(temporary)
        prepare_release(stage)
        print(f"Uploading validated release to {args.space} ...", flush=True)
        commit = api.upload_folder(
            repo_id=args.space, repo_type="space", folder_path=stage,
            commit_message=args.message, delete_patterns=MANAGED_PATHS,
            parent_commit=info.sha,
        )
        print(f"Deployed revision: {commit.oid}")
        print(f"Build status: https://huggingface.co/spaces/{args.space}")
        print("HF builds and restarts automatically. Check the build logs before sharing.")


if __name__ == "__main__":
    main()

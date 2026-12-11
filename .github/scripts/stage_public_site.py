"""Verify a manifested public export and stage only those files for Pages."""

import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil

SUFFIXES = {".html", ".css", ".js", ".xml", ".txt", ".png", ".webp", ".ico", ".pdf", ".svg", ".json"}


def stage(root, destination):
    root, destination = Path(root).resolve(), Path(destination).resolve()
    if root == destination or destination in root.parents:
        raise ValueError("Staging must not replace the publishing checkout.")
    manifest = json.loads((root / "public-build-manifest.json").read_text())
    if manifest.get("schema_version") != 1 or not re.fullmatch(r"[0-9a-f]{40}", manifest.get("source_commit", "")):
        raise ValueError("Invalid public build manifest.")
    if not manifest.get("files"):
        raise ValueError("The public manifest is empty.")
    seen = set()
    for entry in manifest["files"]:
        path = PurePosixPath(entry["path"])
        if path.is_absolute() or "\\" in entry["path"] or any(p.startswith(".") for p in path.parts) or path.suffix.lower() not in SUFFIXES:
            raise ValueError("Unsafe or non-website path in manifest.")
        if path.as_posix() in seen or not path.parts:
            raise ValueError("Duplicate or empty manifest path.")
        seen.add(path.as_posix())
        source = root / path
        if any(p.is_symlink() for p in [source, *source.parents] if p != root and root in p.parents):
            raise ValueError("Symlink in public file path.")
        if not source.is_file() or root not in source.resolve().parents:
            raise ValueError("Public file is missing or outside checkout.")
        if destination == source or destination in source.parents:
            raise ValueError("Staging must not overlap public source files.")
        if source.stat().st_size != entry["bytes"] or hashlib.sha256(source.read_bytes()).hexdigest() != entry["sha256"]:
            raise ValueError("Public file hash or size does not match manifest.")
    if "index.html" not in seen:
        raise ValueError("The public build needs index.html.")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)
    for name in sorted(seen):
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / name, target)
    return manifest


if __name__ == "__main__":
    manifest = stage(Path.cwd(), Path("dist/public"))
    print(f"Verified and staged {len(manifest['files'])} public files; internal files excluded.")

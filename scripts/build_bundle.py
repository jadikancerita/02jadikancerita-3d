#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_FILE = ROOT / "repo_bundle.md"
SKIP_DIRS = {".git", "node_modules", "__pycache__", "episodes", "workspace"}
SKIP_FILES = {"repo_bundle.md", "runner.sh", ".gitkeep", ".DS_Store"}
TEXT_EXTS = {".md", ".js", ".json", ".py", ".sh", ".toml", ".html", ".css", ".yml", ".yaml", ".txt"}

def should_include(p: Path) -> bool:
    if any(part in SKIP_DIRS for part in p.parts):
        return False
    if p.name in SKIP_FILES:
        return False
    if p.name == ".gitignore":
        return True
    return p.suffix.lower() in TEXT_EXTS

def main() -> None:
    files = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and should_include(p.relative_to(ROOT))],
        key=lambda x: x.relative_to(ROOT).as_posix(),
    )
    sections = [
        "# REPO BUNDLE — 02jadikancerita-3d\n",
        f"Total berkas terindeks: **{len(files)}** (dihasilkan otomatis oleh `scripts/build_bundle.py`).\n",
    ]
    for fp in files:
        rel = fp.relative_to(ROOT).as_posix()
        content = fp.read_text(encoding="utf-8", errors="replace").rstrip("\n")
        sections.append(f"## 02jadikancerita-3d/{rel}\n\n```\n{content}\n```\n")
    OUT_FILE.write_text("\n".join(sections), encoding="utf-8")
    print(f"[OK] repo_bundle.md diperbarui ({len(files)} berkas).")

if __name__ == "__main__":
    main()

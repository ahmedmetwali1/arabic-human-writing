#!/usr/bin/env python3
"""Copy shared files into each skill and zip each skill for upload."""
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

for skill in sorted((ROOT / "skills").iterdir()):
    if not (skill / "SKILL.md").exists():
        continue
    for name, sub in (("core-rules.md", "references"), ("check_style.py", "scripts")):
        (skill / sub).mkdir(exist_ok=True)
        shutil.copy(ROOT / "shared" / name, skill / sub / name)
    with zipfile.ZipFile(DIST / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f.relative_to(skill.parent))
    print("built", skill.name)

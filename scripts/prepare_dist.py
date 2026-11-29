"""Overlay demo-only resources on the pinned production-source build."""
from pathlib import Path
import shutil
import sys

repo, dist = map(Path, sys.argv[1:3])
shutil.copytree(repo / "fiches", dist / "fiches", dirs_exist_ok=True)
shutil.copy2(repo / "fiches.json", dist / "fiches.json")
shutil.copy2(repo / "demo-link.js", dist / "demo-link.js")
index = dist / "index.html"
html = index.read_text(encoding="utf-8")
tag = '<script defer src="/ensosp-autoevaluation-spv-demo/demo-link.js"></script>'
assert "</head>" in html and tag not in html
index.write_text(html.replace("</head>", tag + "</head>"), encoding="utf-8")
assert (dist / "fiches" / "index.html").exists()
print("Demo-only overlay installed; source build retained")

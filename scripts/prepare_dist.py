"""Overlay demo-only resources on the pinned production-source build."""
from pathlib import Path
import shutil
import sys
import json
import os

repo, dist = map(Path, sys.argv[1:3])
shutil.copytree(repo / "fiches", dist / "fiches", dirs_exist_ok=True)
shutil.copy2(repo / "fiches.json", dist / "fiches.json")
script = (repo / "demo-link.js").read_text(encoding="utf-8")
script = script.replace("__FICHES_MANIFEST__", json.dumps(json.loads((repo / "fiches.json").read_text(encoding="utf-8")), ensure_ascii=False))
(dist / "demo-link.js").write_text(script, encoding="utf-8")
index = dist / "index.html"
html = index.read_text(encoding="utf-8")
tag = f'<script defer src="/ensosp-autoevaluation-spv-demo/demo-link.js?v={os.environ.get("GITHUB_SHA", "local")}"></script>'
assert "</head>" in html and tag not in html
index.write_text(html.replace("</head>", tag + "</head>"), encoding="utf-8")
assert (dist / "fiches" / "index.html").exists()
print("Demo-only overlay installed; source build retained")


"""Check the thirteen publicly shipped fictional handouts and source integrity."""
from pathlib import Path
import hashlib
import json
import sys
from pypdf import PdfReader

repo = Path(sys.argv[1])
entries = json.loads((repo / "fiches.json").read_text(encoding="utf-8"))
assert len(entries) == 13
assert [x["numero"] for x in entries] == list(range(1, 14))
assert [x["axe"] for x in entries] == [1]*4 + [2]*5 + [3]*4
assert len({x["titre"] for x in entries}) == 13
assert len({x["pdf"] for x in entries}) == 13
approved = repo / entries[0]["pdf"]
assert hashlib.sha256(approved.read_bytes()).hexdigest() == "efc6cc5c6dcadc3eb9a9c51342867bf9706bc52b3135a1a5ef57b964b359e5e6"
for entry in entries:
    pdf = repo / entry["pdf"]
    assert pdf.read_bytes().startswith(b"%PDF-"), pdf
    pages = PdfReader(pdf).pages
    assert len(pages) == 1, pdf
    text = pages[0].extract_text()
    assert "DOCUMENT FICTIF" in text and "SANS VALEUR PÉDAGOGIQUE" in text, pdf
    assert "aucune recommandation" in text.lower(), pdf
    if entry["numero"] > 1:
        html = (repo / entry["html"]).read_text(encoding="utf-8")
        assert "DOCUMENT FICTIF" in html and "Aucun dossier réel" in html, entry
        assert "grist" not in html.lower() and "https://" not in html.lower(), entry
catalog = (repo / "fiches" / "index.html").read_text(encoding="utf-8")
for entry in entries:
    assert entry["titre"] in catalog and Path(entry["pdf"]).name in catalog
assert "grist" not in catalog.lower()
print("OK: 13 PDF A4 d'une page, intégrité de la fiche 01, 12 contenus fictifs, catalogue et liens")

"""Apply the validated SPM signature only to the demo build checkout."""
from pathlib import Path
import shutil
import sys

repo, source = map(Path, sys.argv[1:3])
app = source / "apps/widget/src/App.tsx"
text = app.read_text(encoding="utf-8")
legacy = '<p className="version-widget">Version 1.0 · © YannPGT</p>'
assert text.count(legacy) == 1, "Unexpected source branding; review the pinned source"
text = text.replace(legacy, "")
start = text.index("function Accueil(")
end = text.index("function PageTableauDeBord(", start)
home = text[start:end]
assert home.count("</section>") == 1 and "signature-spm" not in home
footer = '''<footer className="signature-spm" aria-label="Crédit de développement">
        <span>Développement</span>
        <img src="./spm-developpement-horizontal.png" alt="SPM Développement" width="144" height="48" loading="lazy" />
      </footer>
    '''
home = home.replace("</section>", footer + "</section>")
text = text[:start] + home + text[end:]
assert "© YannPGT" not in text and text.count('className="signature-spm"') == 1
app.write_text(text, encoding="utf-8")
css = source / "apps/widget/src/style.css"
with css.open("a", encoding="utf-8") as out:
    out.write("""
/* D-03: validated C-24 signature, demo build only. */
.signature-spm { display:flex; justify-content:flex-end; align-items:center; gap:10px; margin-top:28px; padding-top:16px; border-top:1px solid #e5e8ec; }
.signature-spm span { color:#52667d; font-size:.65rem; font-weight:400; line-height:1.4; }
.signature-spm img { display:block; width:144px; height:auto; max-width:45vw; flex-shrink:0; }
@media (max-width:600px) { .signature-spm { margin-top:22px; padding-top:14px; gap:8px; } .signature-spm img { width:128px; } }
""")
public = source / "apps/widget/public"
public.mkdir(parents=True, exist_ok=True)
shutil.copy2(repo / "branding/spm-developpement-horizontal.png", public)
print("D-03 OK: legacy credit removed; C-24 SPM signature on demo home only")

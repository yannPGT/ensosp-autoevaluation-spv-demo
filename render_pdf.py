"""Render the twelve fictional demo handouts with ReportLab (A4 portrait)."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
from build_fiches import FICHES, OUT

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("ArialDemo", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("ArialDemo-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFontFamily("ArialDemo", normal="ArialDemo", bold="ArialDemo-Bold")

NAVY = HexColor("#172858")
RED = HexColor("#ed1c2e")
TEAL = HexColor("#138d93")
ORANGE = HexColor("#ff8c22")
PURPLE = HexColor("#6a4aa6")
PALE = HexColor("#e9eff9")
GREY = HexColor("#53709b")
W, H = A4
X, CW = 47, 501

def box(c, x, y, w, h, fill, stroke=None):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.rect(x, y, w, h, stroke=bool(stroke), fill=1)

def label(c, text, x, y, size=9, color=NAVY, bold=False):
    c.setFillColor(color)
    c.setFont("ArialDemo-Bold" if bold else "ArialDemo", size)
    c.drawString(x, y, text)

def para(c, text, x, top, width, size=9, color=NAVY, leading=None, bold=False):
    style = ParagraphStyle("p", fontName="ArialDemo-Bold" if bold else "ArialDemo", fontSize=size,
                           leading=leading or size*1.22, textColor=color, spaceAfter=0)
    p = Paragraph(escape(text), style)
    _, h = p.wrap(width, 500)
    p.drawOn(c, x, top-h)
    return h

def bar(c, title, x, y, w, color):
    box(c, x, y, w, 17, color)
    label(c, title, x+8, y+5, 9, white, True)

def handout(item):
    n, axis, title, scene, desc, a, b, d = item
    display_title = {
        3: "DÉLAI AVANT DÉCISION", 4: "VALEURS ET ENGAGEMENTS",
        6: "DISPONIBILITÉ SIMULÉE", 9: "RÉALITÉ DU MÉTIER",
        10: "PARCOURS DE FORMATION", 11: "TUTEUR OU RÉFÉRENT",
        12: "SUIVI POST-ENGAGEMENT",
    }.get(n, title.upper())
    filename = OUT / f"Fiche_demo_{n:02d}.pdf"
    c = canvas.Canvas(str(filename), pagesize=A4, pageCompression=1)
    c.setTitle(f"Fiche fictive {n:02d} - {title}")
    c.setAuthor("Démonstrateur fictif Auto-évaluation SPV")
    box(c, X, 808, CW, 15, HexColor("#fff0d4"))
    label(c, "DOCUMENT FICTIF — DÉMONSTRATION — SANS VALEUR PÉDAGOGIQUE", X+105, 812, 8, NAVY, True)
    box(c, X, 670, CW, 138, NAVY)
    label(c, "FICHE PRATIQUE", X+12, 769, 10, white, True)
    para(c, f"AXE {axis} — Parcours de démonstration du recrutement et de l'accompagnement.", X+12, 754, 110, 9, HexColor("#dce5f7"))
    para(c, display_title, X+155, 787, 260, 22, white, 23, True)
    para(c, f"INDICATEUR {n} — {scene.upper()}", X+155, 723, 260, 10.5, HexColor("#ff424b"), 12, True)
    label(c, "Scénario simulé — dossiers imaginaires", X+155, 682, 8.5, white)
    box(c, X+424, 683, 67, 112, white, RED)
    label(c, "12", X+440, 745, 23, NAVY, True)
    para(c, "dossiers purement fictifs", X+430, 726, 55, 7.5, GREY)
    box(c, X, 654, CW, 16, PALE)
    label(c, "COÛT  □ faible  □ moyen  □ élevé", X+8, 659, 7.5, NAVY, True)
    label(c, "MISE EN ŒUVRE  □ immédiate  □ court terme  □ moyen terme", X+205, 659, 7.2, NAVY, True)
    col, gap = 244, 13
    box(c, X, 518, col, 136, white, PALE)
    bar(c, "1. CONTEXTE DU SCÉNARIO FICTIF", X, 637, col, NAVY)
    h=para(c, desc, X+8, 627, col-16, 9.5)
    box(c, X+8, 525, col-16, 39, PALE)
    para(c, f"Cet exemple montre le lien entre la fiche et l'indicateur {n}. Aucun dossier réel n'est utilisé.", X+16, 557, col-32, 8.5)
    box(c, X+col+gap, 518, col, 136, PALE)
    bar(c, "2. OBJECTIFS DE LA DÉMONSTRATION", X+col+gap, 637, col, TEAL)
    top=627
    for phrase in (a,b,d,"Explorer un résultat inventé"):
        label(c, "+", X+col+gap+8, top-8, 10, TEAL, True)
        top-=para(c, phrase.capitalize()+".", X+col+gap+23, top, col-32, 9, NAVY, bold=True)+6
    para(c, "Finalité : présenter le fonctionnement visuel de la boîte à outils fictive.", X+col+gap+8, 552, col-16, 8.5, GREY)
    bar(c, "3. REPÈRES CHIFFRÉS — VALEURS INVENTÉES", X, 501, CW, ORANGE)
    metrics=[("12","dossiers entièrement inventés"),("3","séquences de simulation"),("85 %","valeur graphique fictive"),("V1","version de la maquette")]
    for i,(value,caption) in enumerate(metrics):
        x=X+7+i*125
        box(c,x,448,116,47,white,[NAVY,RED,TEAL,ORANGE][i])
        label(c,value,x+18,469,19,[NAVY,RED,TEAL,ORANGE][i],True)
        para(c,caption,x+6,462,104,7.5,GREY)
    bar(c, "4. LES CINQ ACTIONS DU SCÉNARIO SIMULÉ", X, 426, CW, RED)
    steps=[("OUVRIR","Créer un dossier de test."),("PLACER",a.capitalize()+"."),("EXPLORER",b.capitalize()+"."),("SIMULER",d.capitalize()+"."),("ARCHIVER","Clôturer la séquence fictive.")]
    for i,(verb,body) in enumerate(steps):
        x=X+8+i*99
        box(c,x,352,93,67,white,PALE)
        box(c,x,414,93,5,[NAVY,RED,TEAL,ORANGE,PURPLE][i])
        label(c,verb,x+8,399,8.5,NAVY,True)
        para(c,body,x+6,390,81,8,GREY)
    actors=[("Le référent fictif","Ouvre et classe un dossier imaginaire."),("Le relais fictif","Affiche l'état de la séquence test."),("Le chef de centre fictif","Consulte le tableau de bord simulé.")]
    for i,(who,body) in enumerate(actors):
        x=X+8+i*166
        box(c,x,315,159,31,white,PALE)
        label(c,who,x+5,335,8.5,NAVY,True)
        para(c,body,x+5,330,149,7.5,GREY)
    box(c,X,120,col,190,white,PALE)
    bar(c,"5. INDICATEURS D'ÉVALUATION",X,293,col,PURPLE)
    box(c,X+8,267,col-16,18,NAVY)
    label(c,"Indicateur simulé",X+13,273,8,white,True)
    label(c,"Valeur fictive",X+165,273,8,white,True)
    for i,(a1,b1) in enumerate([("Dossiers de test","12"),("Séquences affichées","3"),("Valeur du graphique","85 %"),("Version","V1")]):
        y=248-i*20
        label(c,a1,X+13,y,8.5)
        label(c,b1,X+172,y,8.5,TEAL,True)
        c.setStrokeColor(PALE);c.line(X+8,y-7,X+col-8,y-7)
    box(c,X+8,127,col-16,42,HexColor("#e6f4f3"))
    label(c,"MODE DE CALCUL — SIMULATION",X+16,153,8,TEAL,True)
    para(c,"Nombre de cartes affichées ÷ nombre de cartes du lot test. Sans portée métier.",X+16,148,col-32,8)
    box(c,X+col+gap,120,col,190,white,PALE)
    bar(c,"6. POINTS DE VIGILANCE",X+col+gap,293,col,RED)
    warnings=["Les nombres sont inventés pour illustrer la mise en page.","Les dossiers ne correspondent à aucune personne réelle.","Les acteurs et le centre Alpha sont imaginaires.","Les étapes ne constituent pas une procédure de recrutement.","Cette fiche ne doit pas servir de support de formation."]
    top=282
    for w in warnings:
        label(c,"!",X+col+gap+9,top-8,10,RED,True)
        top-=para(c,w,X+col+gap+22,top,col-30,9)+12
    box(c,X,68,CW,49,NAVY)
    label(c,"Cette fiche illustre exclusivement le format de la boîte à outils.",X+13,99,9.5,white)
    para(c,"Les exemples et les chiffres sont inventés. Ils ne constituent aucune recommandation pédagogique ou institutionnelle.",X+13,94,410,9,HexColor("#ffcc37"),bold=True)
    box(c,X+432,77,58,31,white)
    label(c,"DÉMO",X+442,94,11,NAVY,True)
    label(c,f"FICHE {n:02d}",X+440,83,7,NAVY,True)
    label(c,f"Axe {axis} — Indicateur {n} : {title.lower()} · Document fictif de démonstration",X,60,7,GREY)
    label(c,"Maquette V1",X+455,60,7,GREY)
    c.showPage();c.save()
    return filename

if __name__ == "__main__":
    for item in FICHES:
        print(handout(item))

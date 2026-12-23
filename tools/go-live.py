"""À lancer le jour de la bascule vers itechsolutions.fr : retire la balise noindex de toutes les pages.
Usage : python3 tools/go-live.py
"""
import glob
tag = '<meta name="robots" content="noindex, nofollow">'
for f in glob.glob("**/index.html", recursive=True):
    s = open(f, encoding="utf-8").read()
    if tag in s:
        open(f, "w", encoding="utf-8").write(s.replace(tag + "\n  ", "").replace(tag, ""))
        print("noindex retiré :", f)

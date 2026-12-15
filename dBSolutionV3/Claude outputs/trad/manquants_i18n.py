"""Liste les msgid du code (Python et gabarits) absents de locale/en/LC_MESSAGES/django.po -> JSON."""
import ast
import json
import os
import re
import sys

import django

sys.path.insert(0, os.getcwd())
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dBSolutionV3.settings")
django.setup()
import polib
from django.utils.translation.template import templatize

EXCLUS = {".git", "node_modules", "media", "Claude outputs", "static", "staticfiles", "locale"}
FONCS = {"_", "_g", "gettext", "gettext_lazy", "ugettext", "ugettext_lazy", "_lazy", "pgettext", "pgettext_lazy",
         "ngettext", "ngettext_lazy", "npgettext", "npgettext_lazy"}

trouves = {}   # (ctx, msgid, plural) -> fichier


def ajouter(ctx, msgid, plural, f):
    if msgid:
        trouves.setdefault((ctx, msgid, plural), f)


def chaine(n):
    return n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None


def scanner_py(src, f):
    try:
        t = ast.parse(src)
    except SyntaxError:
        return
    for n in ast.walk(t):
        if not isinstance(n, ast.Call):
            continue
        nom = n.func.id if isinstance(n.func, ast.Name) else n.func.attr if isinstance(n.func, ast.Attribute) else None
        if nom not in FONCS or not n.args:
            continue
        a = [chaine(x) for x in n.args]
        if nom.startswith("np"):
            if len(a) >= 3 and a[0] and a[1]:
                ajouter(a[0], a[1], a[2], f)
        elif nom.startswith("p"):
            if len(a) >= 2 and a[0] and a[1]:
                ajouter(a[0], a[1], None, f)
        elif nom.startswith("n"):
            if len(a) >= 2 and a[0]:
                ajouter(None, a[0], a[1], f)
        elif a[0]:
            ajouter(None, a[0], None, f)


for racine, dossiers, fichiers in os.walk("."):
    dossiers[:] = [x for x in dossiers if x not in EXCLUS and not x.startswith(".venv") and x != "fiscalite"]
    for nom in fichiers:
        chemin = os.path.join(racine, nom)
        if nom.endswith(".py") and not nom.startswith("tests"):
            scanner_py(open(chemin, encoding="utf-8").read(), chemin)
        elif nom.endswith((".html", ".txt")) and "/templates/" in chemin:
            try:
                code = templatize(open(chemin, encoding="utf-8").read(), origin=chemin)
            except Exception as e:
                print("gabarit ignoré", chemin, e)
                continue
            # templatize produit des appels gettext(...) au milieu de « X » : on les extrait un par un
            for m in re.finditer(r"\b(n?p?gettext)\(", code):
                debut = m.start()
                fin = code.find(")", m.end())
                while fin != -1:
                    try:
                        ast.parse(code[debut:fin + 1])
                        scanner_py(code[debut:fin + 1], chemin)
                        break
                    except SyntaxError:
                        pass
                    fin = code.find(")", fin + 1)

po = polib.pofile("locale/en/LC_MESSAGES/django.po")
connus = {(e.msgctxt, e.msgid) for e in po}
manq = [{"ctx": c, "id": i, "plural": p, "f": f} for (c, i, p), f in trouves.items() if (c, i) not in connus]
json.dump(manq, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(trouves), "chaînes ;", len(manq), "absentes du .po")
from collections import Counter
print(Counter(x["f"] for x in manq).most_common(40))

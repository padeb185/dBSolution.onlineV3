"""Ajoute les traductions de traductions_1214.json dans locale/<lang>/LC_MESSAGES/django.po et recompile les .mo."""
import json, sys, polib
src = json.load(open(sys.argv[1], encoding="utf-8"))
for lang in ["en", "nl", "de", "it", "el", "es", "fr"]:
    chemin = f"locale/{lang}/LC_MESSAGES/django.po"
    po = polib.pofile(chemin, wrapwidth=79)
    index = {(e.msgctxt, e.msgid): e for e in po}
    ajout = maj = 0
    for x in src:
        msgstr = "" if lang == "fr" else x["t"][lang]
        e = index.get((None, x["id"]))
        if e is None:
            flags = ["python-format"] if "%(" in x["id"] or "%%" in x["id"] else []
            po.append(polib.POEntry(msgid=x["id"], msgstr=msgstr, occurrences=[(x["f"].lstrip("./"), "")], flags=flags))
            ajout += 1
        elif lang != "fr" and (not e.msgstr or "fuzzy" in e.flags):
            e.msgstr = msgstr
            if "fuzzy" in e.flags:
                e.flags.remove("fuzzy")
            maj += 1
    po.save(chemin)
    po.save_as_mofile(chemin[:-3] + ".mo")
    print(lang, "ajoutées", ajout, "complétées", maj)

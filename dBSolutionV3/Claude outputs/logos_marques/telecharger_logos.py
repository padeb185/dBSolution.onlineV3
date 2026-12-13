"""
Recherche et téléchargement des logos texte (libres) des marques sans logo, sur Wikimedia Commons.
À lancer soi-même sur le Mac, depuis ce dossier :   python3 telecharger_logos.py
Durée : 30 à 45 minutes (lent exprès : règles de débit de Wikimedia). Peut être interrompu (Ctrl+C) et relancé : reprend où il s'était arrêté.
Résultat : candidats/<marque>/<n>.png (vignettes 500 px fournies par Commons, taille standard) + candidats.csv (fichier, licence, auteur, page source).
Uniquement des recherches publiques en lecture sur commons.wikimedia.org ; rien d'autre n'est envoyé.
"""
import csv, json, os, re, time, unicodedata, urllib.parse, urllib.request

UA = "CarsCostsLogoFetch/1.0 (brand logo reference)"
API = "https://commons.wikimedia.org/w/api.php"
ICI = os.path.dirname(os.path.abspath(__file__))
MOTS = ("logo", "wordmark", "schriftzug", "lettering", "script", "emblem", "badge", "marque")


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


PAUSE = 3  # secondes entre deux requêtes


def get(url):
    import urllib.error
    for essai in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read()
            time.sleep(PAUSE)
            return r
        except urllib.error.HTTPError as e:
            attente = int(e.headers.get("Retry-After") or 0) or 30 * (essai + 1)
            print(f"   limite de débit ({e.code}), pause {attente} s")
            time.sleep(attente)
        except Exception as e:
            print("   nouvel essai", essai + 1, e)
            time.sleep(15 * (essai + 1))
    return None


def api(**p):
    p.update(format="json", formatversion=2)
    brut = get(API + "?" + urllib.parse.urlencode(p))
    return json.loads(brut) if brut else {}


def main():
    marques = json.load(open(os.path.join(ICI, "marques.json"), encoding="utf-8"))
    chemin_csv = os.path.join(ICI, "candidats.csv")
    lignes = list(csv.DictReader(open(chemin_csv, encoding="utf-8"))) if os.path.exists(chemin_csv) else []
    fait_path = os.path.join(ICI, "marques_traitees.json")
    faites = set(json.load(open(fait_path, encoding="utf-8"))) if os.path.exists(fait_path) else set()
    for m in marques:
        if m in faites:
            continue
        print(m)
        echec = False
        cands = {}
        for q in (f'intitle:"{m}" intitle:logo', f'"{m}" automobile logo', f'intitle:"{m}" wordmark'):
            d = api(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=15,
                    prop="imageinfo", iiprop="url|extmetadata|mime", iiurlwidth=500)
            if not d:
                echec = True
            for p in (d.get("query") or {}).get("pages", []):
                ii = (p.get("imageinfo") or [{}])[0]
                t = norm(p["title"])
                if norm(m) not in t or not any(w in t for w in MOTS):
                    continue
                em = ii.get("extmetadata", {})
                cands[p["title"]] = {
                    "marque": m, "fichier": p["title"], "vignette": ii.get("thumburl") or ii.get("url"),
                    "page": ii.get("descriptionurl", ""),
                    "licence": em.get("LicenseShortName", {}).get("value", ""),
                    "auteur": re.sub("<[^>]+>", "", em.get("Artist", {}).get("value", ""))[:120],
                }
        dossier = os.path.join(ICI, "candidats", m.replace("/", "-"))
        for n, c in enumerate(list(cands.values())[:5], 1):
            if not c["vignette"]:
                continue
            os.makedirs(dossier, exist_ok=True)
            nom_img = f"candidats/{os.path.basename(dossier)}/{n}"
            if any(l.get("image", "").startswith(nom_img + ".") for l in lignes):
                continue
            data = get(c["vignette"])
            if not data:
                echec = True
            if data:
                ext = ".jpg" if c["vignette"].lower().endswith((".jpg", ".jpeg")) else ".png"
                open(os.path.join(dossier, f"{n}{ext}"), "wb").write(data)
                c["image"] = f"candidats/{os.path.basename(dossier)}/{n}{ext}"
                lignes.append(c)
        print("  ", len(cands), "candidat(s)" + ("  (incomplet : sera repris au prochain lancement)" if echec else ""))
        if not echec:
            faites.add(m)
            json.dump(sorted(faites), open(fait_path, "w", encoding="utf-8"), ensure_ascii=False)
        with open(os.path.join(ICI, "candidats.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["marque", "image", "fichier", "licence", "auteur", "page", "vignette"])
            w.writeheader(); w.writerows(lignes)
    print("Terminé :", len(lignes), "images dans", os.path.join(ICI, "candidats"))


if __name__ == "__main__":
    main()

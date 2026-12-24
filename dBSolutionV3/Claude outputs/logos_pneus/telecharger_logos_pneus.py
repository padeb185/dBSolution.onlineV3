"""
Recherche et téléchargement des logos texte (libres) des fabricants de pneus sans logo, sur Wikimedia Commons.
Même principe que logos_marques/telecharger_logos.py. Reprend où il s'était arrêté.
Résultat : candidats/<code>/<n>.png (vignettes 500 px fournies par Commons) + candidats.csv (fichier, licence, auteur, page source).
Uniquement des recherches publiques en lecture sur commons.wikimedia.org ; rien d'autre n'est envoyé.
"""
import csv, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error

UA = "CarsCostsLogoFetch/1.0 (brand logo reference)"
API = "https://commons.wikimedia.org/w/api.php"
ICI = os.path.dirname(os.path.abspath(__file__))
MOTS = ("logo", "wordmark", "schriftzug", "lettering", "script", "emblem", "badge", "marque", "tyre", "tire", "reifen", "pneu")
PAUSE = 2
FIN = time.time() + float(sys.argv[1]) if len(sys.argv) > 1 else None


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def get(url):
    for essai in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read()
            time.sleep(PAUSE)
            return r
        except urllib.error.HTTPError as e:
            attente = min(int(e.headers.get("Retry-After") or 0) or 20 * (essai + 1), 60)
            print(f"   limite de débit ({e.code}), pause {attente} s", flush=True)
            time.sleep(attente)
        except Exception as e:
            print("   nouvel essai", essai + 1, e, flush=True)
            time.sleep(10 * (essai + 1))
    return None


def api(**p):
    p.update(format="json", formatversion=2)
    brut = get(API + "?" + urllib.parse.urlencode(p))
    return json.loads(brut) if brut else {}


def main():
    marques = json.load(open(os.path.join(ICI, "marques.json"), encoding="utf-8"))
    chemin_csv = os.path.join(ICI, "candidats.csv")
    champs = ["code", "marque", "image", "fichier", "licence", "auteur", "page", "description", "categories", "vignette"]
    lignes = list(csv.DictReader(open(chemin_csv, encoding="utf-8"))) if os.path.exists(chemin_csv) else []
    fait_path = os.path.join(ICI, "marques_traitees.json")
    faites = set(json.load(open(fait_path, encoding="utf-8"))) if os.path.exists(fait_path) else set()
    for code, m in marques:
        if code in faites:
            continue
        if FIN and time.time() > FIN:
            print("PAUSE (temps écoulé)"); return
        print(m, flush=True)
        echec = False
        cands = {}
        cle = norm(m).replace(" tyres", "")
        for q in (f'intitle:"{cle}" intitle:logo', f'"{cle}" tyres logo', f'"{cle}" tires logo'):
            d = api(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=15,
                    prop="imageinfo", iiprop="url|extmetadata|mime", iiurlwidth=500)
            if not d:
                echec = True
            for p in (d.get("query") or {}).get("pages", []):
                ii = (p.get("imageinfo") or [{}])[0]
                t = norm(p["title"])
                if cle.replace(" ", "") not in t.replace(" ", "") or not any(w in t for w in MOTS):
                    continue
                em = ii.get("extmetadata", {})
                txt = lambda k: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", em.get(k, {}).get("value", "")))[:200]
                cands[p["title"]] = {
                    "code": code, "marque": m, "fichier": p["title"], "vignette": ii.get("thumburl") or ii.get("url"),
                    "page": ii.get("descriptionurl", ""), "licence": txt("LicenseShortName"), "auteur": txt("Artist")[:120],
                    "description": txt("ImageDescription"), "categories": txt("Categories"),
                }
        dossier = os.path.join(ICI, "candidats", code)
        for n, c in enumerate(list(cands.values())[:5], 1):
            if not c["vignette"]:
                continue
            os.makedirs(dossier, exist_ok=True)
            nom_img = f"candidats/{code}/{n}"
            if any(l.get("image", "").startswith(nom_img + ".") for l in lignes):
                continue
            data = get(c["vignette"])
            if not data:
                echec = True
            if data:
                ext = ".jpg" if c["vignette"].lower().split("?")[0].endswith((".jpg", ".jpeg")) else ".png"
                open(os.path.join(dossier, f"{n}{ext}"), "wb").write(data)
                c["image"] = f"candidats/{code}/{n}{ext}"
                lignes.append(c)
        print("  ", len(cands), "candidat(s)" + ("  (incomplet)" if echec else ""), flush=True)
        if not echec:
            faites.add(code)
            json.dump(sorted(faites), open(fait_path, "w", encoding="utf-8"), ensure_ascii=False)
        with open(chemin_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
            w.writeheader(); w.writerows(lignes)
    print("TERMINE :", len(lignes), "images")


if __name__ == "__main__":
    main()

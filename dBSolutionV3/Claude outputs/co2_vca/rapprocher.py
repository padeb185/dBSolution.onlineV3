"""Rapproche les fichiers VCA (CO2 par modèle) des variantes du référentiel. Usage : rapprocher.py <racine projet> <dossier contenant un sous-dossier de CSV par millésime : 2000, 2001a, 2001b…>"""
import csv, glob, os, re, sys, unicodedata, collections, json
racine, base = sys.argv[1], sys.argv[2]
sys.path.insert(0, racine)
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_moteur.data.moteurs import MOTEURS

def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

MARQUES = {"rover group limited": ["rover", "mg", "mini", "land rover"], "jaguar cars": ["jaguar"], "daewoo cars": ["daewoo"],
           "chrysler jeep": ["chrysler", "jeep"], "micro compact car mcc": ["smart"],
           "rolls royce and bentley motor cars": ["rolls royce", "bentley"], "aston martin lagonda": ["aston martin"],
           "mercedes benz": ["mercedes benz", "mercedes amg"], "bmw": ["bmw", "bmw m", "mini"], "audi": ["audi", "audi s", "audi rs"],
           "vauxhall": ["vauxhall", "opel"], "citroen": ["citroen"], "land rover": ["land rover", "range rover"]}
CARB = {"petrol": "ESS", "diesel": "DSL", "lpg": "LPG", "petrol hybrid": "ESS", "petrol electric": "ESS", "diesel electric": "DSL"}

def moteur(d):
    for motoriste, code in d.get("moteurs", []):
        for m in MOTEURS.get(motoriste, []):
            if m["code_moteur"].lower() == code.lower():
                return m
    return None

def mots_variante(nom):
    """Mots distinctifs d'un nom de variante : jetons contenant une lettre, d'au moins 2 caractères."""
    return [t for t in norm(nom).split() if re.search(r"[a-z]", t) and len(t) >= 2]

def jetons_modele(nom):
    n = norm(nom)
    m = re.match(r"serie (\w+)$", n)
    if m: return [[m.group(1), "series"]]
    m = re.match(r"classe (\w+)$", n)
    if m: return [[m.group(1), "class"], [m.group(1) + "class"]]
    return [n.split()]

def rapprocher(dossier, annee):
    # index référentiel par marque normalisée
    ref = collections.defaultdict(list)
    for marque, lignes in MODELES.items():
        for d in lignes:
            if not d.get("variante"): continue
            a1, a2 = d.get("annee_debut") or 0, d.get("annee_fin") or 9999
            if not (a1 <= annee <= a2): continue
            mo = moteur(d)
            if not mo or mo["carburant"] not in ("ESS", "DSL", "LPG"): continue
            if d.get("batterie") and not d.get("reservoir"): continue
            ref[norm(marque)].append((marque, d, mo))

    res = {}; stats = collections.Counter(); rates = collections.Counter()
    lignes_vca = []
    for f in sorted(glob.glob(os.path.join(dossier, "*.csv"))):
        with open(f, encoding="latin-1", newline="") as h:
            for r in csv.DictReader(h):
                lignes_vca.append({(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(k, str) and isinstance(v, str)})
    for r in lignes_vca:
        stats["lignes"] += 1
        mq = norm(r.get("Manufacturers") or r.get("Manufacturer"))
        try:
            co2 = int(float(r.get("CO2 g/km") or 0)); cc = int(float(r.get("Engine Capacity") or 0))
        except ValueError:
            continue
        carb = CARB.get(norm(r.get("Fuel Type")))
        if not co2 or not cc or not carb: stats["incomplet"] += 1; continue
        texte = norm(r.get("Model", "") + " " + r.get("Description", "") + " " + r.get("Line_2", ""))
        toks = set(texte.split()); modele_toks = set(norm(r.get("Model", "")).split())
        p = re.search(r"(\d{2,3})\s*(bhp|ps|hp|cv)\b", (r.get("Description", "") + " " + r.get("Line_2", "")).lower())
        ch = None
        if p: ch = float(p.group(1)) * (1.0139 if p.group(2) in ("bhp", "hp") else 1.0)
        cands = []
        for cle in MARQUES.get(mq, [mq]):
            for marque, d, mo in ref.get(cle, []):
                if mo["carburant"] != carb: continue
                if abs(float(mo["cylindree_l"]) - cc / 1000.0) > 0.06: continue
                if not any(all(t in modele_toks or t in toks for t in alt) for alt in jetons_modele(d["modele"])): continue
                cands.append((marque, d, mo))
        if not cands: rates[(mq, r.get("Model"))] += 1; stats["sans_candidat"] += 1; continue
        # un autre modèle de la marque est nommé dans la description (ex. « Z3 Roadster » rangé sous « 3 Series E36 ») : il prime
        desc_toks = set(norm(r.get("Description", "") + " " + r.get("Line_2", "")).split())
        autres = set()
        for cle in MARQUES.get(mq, [mq]):
            for marque, d, mo in ref.get(cle, []):
                n = norm(d["modele"]).split()
                if n and all(t in desc_toks for t in n) and not all(t in modele_toks for t in n) and not n[0].isdigit() and len(n[0]) > 1:
                    autres.add(d["modele"])
        if autres:
            dans = [c for c in cands if c[1]["modele"] in autres]
            if not dans: stats["autre_modele"] += 1; continue
            cands = dans
        # « New … » dans le libellé VCA : pas une génération lancée plus de deux ans avant le fichier
        if "new" in modele_toks:
            cands = [c for c in cands if (c[1].get("annee_debut") or 0) >= annee - 2]
        # Renault : « From VIN JA0C05 » donne le code de la génération (JA, KC, B56…)
        v = re.search(r"from vin ([a-z0-9]+)", texte)
        if v and mq == "renault":
            vin = v.group(1)
            def vin_ok(gen):
                parts = [p for p in re.split(r"[^a-z0-9]+", str(gen or "").lower()) if p]
                return any((vin.startswith(p) if len(p) > 1 else p in vin[:2]) for p in parts)
            cands = [c for c in cands if vin_ok(c[1].get("generation"))]
        if not cands: stats["generation_differente"] += 1; continue
        avec_gen = [c for c in cands if c[1].get("generation") and all(t in toks for t in norm(c[1]["generation"]).split())]
        if avec_gen: cands = avec_gen
        # modèle le plus précis (le plus de jetons) : « Golf Plus » avant « Golf »
        lmax = max(len(norm(c[1]["modele"]).split()) for c in cands)
        cands = [c for c in cands if len(norm(c[1]["modele"]).split()) == lmax]
        if ch is not None:
            cands = [c for c in cands if abs(float(c[2]["puissance_ch"]) - ch) <= 3.5]
            if not cands: stats["puissance_differente"] += 1; continue
        if len({(c[0], c[1]["modele"], c[1].get("generation")) for c in cands}) > 1: stats["ambigu_generation"] += 1; continue
        if ch is None:
            # sans puissance dans le libellé VCA : les mots distinctifs de la variante (TS, CDI, VVT-i, 16V…) doivent s'y trouver
            cands = [c for c in cands if all(re.search(r"(?<![a-z])" + re.escape(t) + r"(?![a-z])" if t.isalpha()
                                                       else r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", texte)
                                             for t in mots_variante(c[1]["variante"]))]
            if not cands: stats["libelle_different"] += 1; continue
        if ch is None and len({c[1]["variante"] for c in cands}) > 1: stats["ambigu_variante"] += 1; continue
        if len({c[1]["variante"] for c in cands}) > 1: stats["ambigu_variante"] += 1; continue
        stats["rapprochees"] += 1
        for marque, d, mo in cands:
            cle = (marque, d["modele"], d.get("generation") or "", d.get("phase") or "", d["variante"])
            if cle not in res or co2 < res[cle][0]:
                res[cle] = (co2, f'{r.get("Model")} / {r.get("Description")} / {r.get("Transmission")}', ch is not None)
    return res, stats, rates

total = {}; bilan = collections.Counter()
for nom in sorted(os.listdir(base)):
    dossier = os.path.join(base, nom)
    if not (os.path.isdir(dossier) and re.match(r"\d{4}", nom)): continue
    annee = int(nom[:4])
    res, stats, rates = rapprocher(dossier, annee)
    print(nom, dict(stats), "variantes", len(res))
    bilan.update(stats)
    for cle, (co2, lib, conf) in res.items():
        v = total.get(cle)
        if v is None or (conf and not v[2]) or (conf == v[2] and co2 < v[0]):
            total[cle] = (co2, lib, conf, nom)
json.dump([list(k) + list(v) for k, v in sorted(total.items())], open(os.path.join(base, "res_total.json"), "w"), ensure_ascii=False, indent=0)
print("TOTAL", dict(bilan)); print("variantes", len(total), "dont puissance confirmée", sum(1 for v in total.values() if v[2]))

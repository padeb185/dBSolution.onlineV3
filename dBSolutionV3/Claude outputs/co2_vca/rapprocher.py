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
           "mercedes benz": ["mercedes benz", "mercedes amg"], "bmw": ["bmw", "bmw m", "mini"], "mini": ["mini"], "porsche": ["porsche"], "audi": ["audi", "audi s", "audi rs"],
           "vauxhall": ["vauxhall", "opel"], "ds": ["ds automobiles"], "citroen": ["citroen", "ds automobiles"], "seat": ["seat", "cupra"], "cupra": ["cupra"], "citroen": ["citroen"], "land rover": ["land rover", "range rover"]}
CARB = {"petrol": ("ESS",), "diesel": ("DSL",), "lpg": ("LPG",), "petrol hybrid": ("ESS",), "petrol electric": ("ESS",),
        "diesel electric": ("DSL",), "electricity / petrol": ("ESS",), "electricity / diesel": ("DSL",),
        "petrol / lpg": ("LPG", "ESS"), "petrol / e85 (flex fuel)": ("ESS",)}

ECO = ("bluemotion", "efficientdynamics", "ecomotive", "greenline", "econetic", "ecoflex", "ecodrive", "eco", "eco2")

def moteur(d):
    for motoriste, code in d.get("moteurs", []):
        for m in MOTEURS.get(motoriste, []):
            if m["code_moteur"].lower() == code.lower():
                return m
    return None

def _num(v):
    try:
        return float(str(v).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0

def _tables(dossier):
    """Chaque fichier du dossier en liste de lignes (listes de cellules texte)."""
    for f in sorted(glob.glob(os.path.join(dossier, "*"))):
        if f.lower().endswith(".csv"):
            with open(f, encoding="latin-1", newline="") as h:
                yield [[str(c or "").strip() for c in l] for l in csv.reader(h)]
        elif f.lower().endswith(".xls"):
            import xlrd
            wb = xlrd.open_workbook(f)
            for sh in wb.sheets():
                yield [[(str(int(c)) if isinstance(c, float) and c == int(c) else str(c)).strip() for c in sh.row_values(i)] for i in range(sh.nrows)]

def lire(dossier):
    """Lignes VCA normalisées : Manufacturer, Model, Description, Transmission, cc, carburant, ps, co2, norme."""
    sortie = []
    for table in _tables(dossier):
        ent = None
        for l in table:
            bas = [re.sub(r"[^a-z0-9]+", " ", c.lower()).strip() for c in l]
            if ent is None:
                if bas and bas[0].startswith("manufacturer") and "model" in bas:
                    ent = bas
                continue
            if len(l) < 6 or not l[0]: continue
            g = lambda *noms: next((l[ent.index(n)] for n in noms if n in ent and ent.index(n) < len(l)), "")
            cc = _num(g("engine capacity", "engine capacity cc"))
            nedc = _num(g("co2 g km", "nedc co2 g km"))
            wltp = _num(g("wltp co2", "wltp co2 g km")); pond = _num(g("wltp co2 weighted"))
            fuel = re.sub(r"\s+", " ", g("fuel type").lower().replace("/", " / ")).strip()
            rechargeable = fuel.startswith("electricity /")
            if rechargeable and pond: co2, norme = pond, "WLTP"
            elif wltp and not rechargeable: co2, norme = wltp, "WLTP"
            elif nedc: co2, norme = nedc, "NEDC"
            else: co2, norme = 0, ""
            sortie.append({"Manufacturers": l[0], "Model": g("model"), "Description": g("description"), "Line_2": g("line 2"),
                           "Transmission": g("transmission", "trans mission"), "cc": cc, "fuel": fuel,
                           "ps": max(_num(g("engine power ps")), _num(g("engine power kw"))), "chaine": g("powertrain").lower(), "co2": int(round(co2)), "norme": norme})
    return sortie

DIESEL_MOTS = {"tdi", "cdti", "hdi", "dci", "tdci", "crdi", "jtd", "jtdm", "bluehdi", "cdi", "sdi", "tdv6", "sdv6", "tdv8"}
PUISSANCE_NUE = {"renault", "peugeot", "citroen", "ds", "dacia"}      # marques qui écrivent la puissance sans unité (« dCi 110 »)

QUATRE = re.compile(r"awd|4x4|4wd|4motion|quattro|xdrive|4matic|all4|4drive|allgrip|hybrid4")

MINI_CORPS = ("countryman", "clubman", "convertible", "paceman", "coupe", "roadster", "aceman")

GRADES = {"mercedes benz": ("d", "e", "de"),
          "mini": ("s", "d", "sd", "one", "cooper", "works", "jcw", "all4", "e"),
          "porsche": ("s", "4", "4s", "gts", "turbo", "targa", "gt3", "gt2", "rs", "diesel", "hybrid", "e", "t", "spyder", "gt4")}

def mots_variante(nom, mq=""):
    """Mots distinctifs d'un nom de variante : jetons contenant une lettre (2 caractères ou plus, ou S / D),
    désignations de 3 chiffres (200 de « A 200 CDI 136 ») hors puissance (dernier nombre), grades de la marque."""
    j = norm(nom).split()
    nombres = [i for i, t in enumerate(j) if t.isdigit()]
    dernier = nombres[-1] if nombres else -1
    return [t for i, t in enumerate(j) if t != "dual" and (re.search(r"[a-z]", t) and (len(t) >= 2 or t in ("s", "d")))
            or (t.isdigit() and len(t) == 3 and i != dernier) or (i != dernier and t in GRADES.get(mq, ()))]

def jetons_modele(nom):
    """Écritures possibles d'un nom de modèle, chacune en liste de jetons : « S60 / V60 » vaut S60 ou V60,
    « Série 3 » vaut « 3 Series », « DS7 » vaut aussi « DS 7 »."""
    sorties = []
    for partie in str(nom).split("/"):
        n = norm(partie)
        if not n: continue
        m = re.match(r"serie (\w+)$", n)
        if m: sorties.append([m.group(1), "series"]); continue
        m = re.match(r"classe (\w+)$", n)
        if m: sorties += [[m.group(1), "class"], [m.group(1) + "class"]]; continue
        sorties.append(n.split())
        if n == "megane scenic": sorties.append(["scenic"])
        m = re.fullmatch(r"([a-z]+)(\d+)", n)
        if m: sorties.append([m.group(1), m.group(2)])
    return sorties

def rapprocher(dossier, annee):
    # index référentiel par marque normalisée
    ref = collections.defaultdict(list)
    for marque, lignes in MODELES.items():
        for d in lignes:
            if not d.get("variante"): continue
            a1, a2 = d.get("annee_debut") or 0, d.get("annee_fin") or 9999
            if not (a1 <= annee <= a2 + 2): continue
            mo = moteur(d)
            if not mo or mo["carburant"] not in ("ESS", "DSL", "LPG"): continue
            if d.get("batterie") and not d.get("reservoir"): continue
            ref[norm(marque)].append((marque, d, mo))

    res = {}; stats = collections.Counter(); rates = collections.Counter()
    lignes_vca = lire(dossier)
    for r in lignes_vca:
        stats["lignes"] += 1
        mq = norm(r["Manufacturers"])
        co2, cc = r["co2"], r["cc"]
        carbs = CARB.get(r["fuel"])
        if not co2 or not cc or not carbs: stats["incomplet"] += 1; continue
        texte_brut = norm(r.get("Model", "") + " " + r.get("Description", "") + " " + r.get("Line_2", ""))
        texte = re.sub(r"\bv matic\b", "valvematic", texte_brut)
        toks = set(texte.split()); modele_toks = set(norm(r.get("Model", "")).split())
        desc = (r.get("Description", "") + " " + r.get("Line_2", "")).lower()
        sures = [float(x) * (1.0139 if u in ("bhp", "hp") else 1.0) for x, u in re.findall(r"(\d{2,3})\s*(bhp|ps|hp|cv)\b", desc)]
        sures += [float(x) * 1.3596 for x in re.findall(r"(\d{2,3})\s*kw\b", desc)]
        sures_desc = bool(sures)
        if r["ps"]: sures.append(r["ps"])
        # nombres isolés de la description (« TCe 130 », « 1.5 dCi 110 ») : puissance seulement en cas d'égalité exacte
        nus = {int(x) for x in re.findall(r"(?<![\w.,/+])(\d{2,3})(?![\w.,/+\"'])", desc) if 45 <= int(x) <= 900}
        def puissance_ok(pu):
            return any(abs(pu - x) <= 3.5 for x in sures) or any(abs(int(round(pu)) - n) <= 1 for n in nus)
        ch = True if sures else None
        toks_eco = set(re.sub(r"bluemotion tech\w*|eco start stop|eco g\b", " ", texte).split())
        cands = []
        for cle in MARQUES.get(mq, [mq]):
            for marque, d, mo in ref.get(cle, []):
                if mo["carburant"] not in carbs: continue
                if mo["carburant"] == "ESS" and toks & DIESEL_MOTS: continue      # ligne VCA mal classée en essence
                # hybride rechargeable (batterie d'au moins 5 kWh) : seulement avec une ligne VCA rechargeable, et inversement
                if ((d.get("batterie") or 0) >= 5) != r["fuel"].startswith("electricity /"): continue
                # versions « éco » à part (BlueMotion, EfficientDynamics…) : seulement si la variante porte ce nom
                if any(e in toks_eco and e not in norm(d["variante"]).split() for e in ECO): continue
                if abs(float(mo["cylindree_l"]) - cc / 1000.0) > 0.06: continue
                if mq == "mini" and cle == "mini":
                    corps = next((b for b in MINI_CORPS if b in modele_toks or b in toks), "cooper")
                    if norm(d["modele"]) != corps: continue
                    gens_cites = [t for t in modele_toks if re.fullmatch(r"[rfuj]\d\d", t)]
                    if gens_cites and norm(d.get("generation")) not in gens_cites: continue
                    cands.append((marque, d, mo)); continue
                if mq == "seat" and (cle == "cupra") != ("cupra" in toks): continue
                gen = norm(d.get("generation")).split()
                par_gen = len(gen) == 1 and len(gen[0]) >= 3 and re.search(r"\d", gen[0]) and re.search(r"[a-z]", gen[0]) and gen[0] in modele_toks
                if not par_gen and not any(all(t in modele_toks or t in toks for t in alt) for alt in jetons_modele(d["modele"])): continue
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
        if mq == "mini": autres = set()
        if autres:
            dans = [c for c in cands if c[1]["modele"] in autres]
            if not dans: stats["autre_modele"] += 1; continue
            cands = dans
        # « New … » dans le libellé VCA : pas une génération lancée plus de deux ans avant le fichier
        if "new" in modele_toks:
            cands = [c for c in cands if (c[1].get("annee_debut") or 0) >= annee - 2]
        # Renault : « From VIN JA0C05 » donne le code de la génération (JA, KC, B56…)
        # Opel / Vauxhall : le numéro de série cité distingue l'Astra G (W0L0TG…) de l'Astra H (W0L0AH…)
        vo = re.search(r"from vin w0l0(tg|ah)", texte)
        if vo and mq == "vauxhall":
            voulue = {"tg": "astra g", "ah": "astra h"}[vo.group(1)]
            cands = [c for c in cands if norm(c[1]["modele"]) != "astra" or norm(c[1].get("generation")) == voulue]
            if not cands: stats["generation_differente"] += 1; continue
        v = re.search(r"from vin\s+([a-z0-9/ ]{4,12})", (r.get("Description", "") + " ").lower()) or re.search(r"\(([a-z/]{1,4}[a-z0-9]{3,5})\)", r.get("Description", "").lower())
        if v and mq == "renault":
            vin = re.sub(r"[^a-z0-9]", "", v.group(1))
            def vin_ok(gen):
                parts = [p for p in re.split(r"[^a-z0-9]+", str(gen or "").lower()) if p]
                return any((p in vin[:4] if len(p) > 1 else p in vin[:3]) for p in parts)
            cands = [c for c in cands if vin_ok(c[1].get("generation"))]
        if not cands: stats["generation_differente"] += 1; continue
        if mq == "porsche" and re.search(r"\bgen ii\b", texte):
            cands = [c for c in cands if norm(c[1].get("generation")) == "997"]
            if not cands: stats["generation_differente"] += 1; continue
        # BMW / Mercedes : le libellé VCA cite un code de génération ; une génération différente est écartée
        motif_gen = {"bmw": r"[efgu]\d\d", "mercedes benz": r"[wscrxva]\d{3}"}.get(mq)
        if motif_gen:
            cites = {t for t in modele_toks if re.fullmatch(motif_gen, t)}
            if cites:
                cands = [c for c in cands if not re.fullmatch(motif_gen, norm(c[1].get("generation"))) or norm(c[1].get("generation")) in cites]
                if not cands: stats["generation_differente"] += 1; continue
        def gen_citee(g):
            j = norm(g).split()
            if j and all(t in toks for t in j): return True
            m = re.fullmatch(r"[a-z](\d{3})", "".join(j))
            return bool(m) and m.group(1) in modele_toks
        avec_gen = [c for c in cands if c[1].get("generation") and gen_citee(c[1]["generation"])]
        if avec_gen: cands = avec_gen
        # modèle le plus précis (le plus de jetons) : « Golf Plus » avant « Golf »
        lmax = max(len(norm(c[1]["modele"]).split()) for c in cands)
        cands = [c for c in cands if len(norm(c[1]["modele"]).split()) == lmax]
        # ligne VCA hybride -> variantes hybrides du référentiel, et inversement, quand les deux existent
        ligne_hyb = "electric" in r["fuel"] or "hybrid" in r["fuel"]
        def est_hyb(c): return str(c[2].get("type_moteur", "")).startswith("HYB")
        meme = [c for c in cands if est_hyb(c) == ligne_hyb]
        if meme and len(meme) < len(cands): cands = meme
        confirmes = [c for c in cands if puissance_ok(float(c[2]["puissance_ch"]))]
        if confirmes:
            cands, ch = confirmes, True
        elif sures and not sures_desc and not nus and any(est_hyb(c) for c in cands) and (
                "plug-in" in r.get("chaine", "") or "(hev)" in r.get("chaine", "") or r["fuel"] == "petrol hybrid"):
            # hybride : la VCA donne la puissance du moteur thermique seul, le référentiel la puissance cumulée ;
            # rapprochement par les mots du nom (300h, 330e, Hybrid…), à vérifier
            cands, ch = [c for c in cands if est_hyb(c)], None
        elif sures or (nus and mq in PUISSANCE_NUE):
            stats["puissance_differente"] += 1; continue
        else:
            ch = None
        # transmission intégrale : la variante et la ligne VCA doivent s'accorder (AWD-i, 4x4, quattro, xDrive, 4MATIC…)
        ligne4 = bool(QUATRE.search((texte_brut + " " + norm(r.get("Transmission", ""))).replace(" ", "")))
        def var4(c): return bool(QUATRE.search(norm(c[1]["variante"]).replace(" ", "")))
        cands = [c for c in cands if not (var4(c) and not ligne4)]
        if ligne4 and any(var4(c) for c in cands): cands = [c for c in cands if var4(c)]
        if not cands: stats["libelle_different"] += 1; continue
        # marques jumelles (Vauxhall / Opel, Mercedes-Benz / Mercedes-AMG…) : chaque marque du référentiel est traitée à part
        tous, ch0 = cands, ch
        for marque_ref in sorted({c[0] for c in tous}):
            cands, ch = [c for c in tous if c[0] == marque_ref], ch0
            if len({(norm(c[1]["modele"]), norm(c[1].get("generation")), c[1]["variante"]) for c in cands}) > 1:
                mois_f = 1 if dossier.rstrip("/").endswith("a") else 6
                def en_vente(d):
                    deb = (d.get("annee_debut") or 0, d.get("mois_debut") or 1)
                    fin = (d.get("annee_fin") or 9999, d.get("mois_fin") or 12)
                    return deb <= (annee, mois_f) <= fin
                precis = [c for c in cands if en_vente(c[1])]
                if precis: cands = precis
            gens = {(norm(c[1]["modele"]), norm(c[1].get("generation"))): (c[1].get("annee_debut") or 0) for c in cands}
            if len(gens) > 1:
                if len({g[0] for g in gens}) == 1:
                    recente = max(gens, key=lambda g: gens[g])
                    autres_debuts = [v for g, v in gens.items() if g != recente]
                    if 0 < gens[recente] <= annee - 2 and all(v < gens[recente] for v in autres_debuts):
                        cands = [c for c in cands if (norm(c[1]["modele"]), norm(c[1].get("generation"))) == recente]
                        gens = {recente: gens[recente]}
                if len(gens) > 1: stats["ambigu_generation"] += 1; continue
            if ch is None:
                # sans puissance dans le libellé VCA : les mots distinctifs de la variante (TS, CDI, VVT-i, 16V…) doivent s'y trouver
                def motif(t):
                    m = re.fullmatch(r"(\d+)([a-z]+)", t)
                    if m: return r"(?<![0-9])" + m.group(1) + r"\s?" + m.group(2) + r"(?![a-z])"       # 320d, 750i, 16v
                    if t.isdigit(): return r"(?<![0-9])" + t + r"(?![0-9])"                              # 320 de « C320 CDI »
                    if t.isalpha(): return r"(?<![a-z])" + t + r"(?![a-z])"                              # cdi de « 280CDI »
                    return r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])"
                def mots_ok(c):
                    mv = mots_variante(c[1]["variante"], mq)
                    if not all(re.search(motif(t), texte) for t in mv):
                        return False
                    if mq in GRADES:      # et, pour ces marques, pas de grade en plus dans le libellé VCA (S, D, 4S, Turbo…)
                        dt = set(norm(re.sub(r"\d[.,]\d|tiptronic s|\d-speed|\d speed", " ", r.get("Description", "").lower())).split())
                        if any(g in dt and g not in norm(c[1]["variante"]).split() for g in GRADES[mq]): return False
                    return True
                cands = [c for c in cands if mots_ok(c)]
                if not cands: stats["libelle_different"] += 1; continue
            if len({c[1]["variante"] for c in cands}) > 1 and len({(c[2]["code_moteur"], c[1].get("generation"), c[1].get("phase")) for c in cands}) > len({(c[1].get("generation"), c[1].get("phase")) for c in cands}):
                stats["ambigu_variante"] += 1; continue
            stats["rapprochees"] += 1
            for marque, d, mo in cands:
                cle = (marque, d["modele"], d.get("generation") or "", d.get("phase") or "", d["variante"])
                if cle not in res or (r["norme"], -co2) > (res[cle][3], -res[cle][0]):
                    res[cle] = (co2, f'{r.get("Model")} / {r.get("Description")} / {r.get("Transmission")}', ch is not None, r["norme"])
    return res, stats, rates

total = {}; bilan = collections.Counter()
for nom in sorted(os.listdir(base)):
    dossier = os.path.join(base, nom)
    if not (os.path.isdir(dossier) and re.match(r"\d{4}", nom)): continue
    annee = int(nom[:4])
    res, stats, rates = rapprocher(dossier, annee)
    print(nom, dict(stats), "variantes", len(res))
    bilan.update(stats)
    for cle, (co2, lib, conf, norme) in res.items():
        v = total.get(cle)
        # priorité : WLTP, puis puissance confirmée, puis valeur la plus basse
        if v is None or (norme == "WLTP", conf, -co2) > (v[3] == "WLTP", v[2], -v[0]):
            total[cle] = (co2, lib, conf, norme, nom)
json.dump([list(k) + list(v) for k, v in sorted(total.items())], open(os.path.join(base, "res_total.json"), "w"), ensure_ascii=False, indent=0)
print("TOTAL", dict(bilan)); print("variantes", len(total), "dont puissance confirmée", sum(1 for v in total.values() if v[2]))

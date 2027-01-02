# -*- coding: utf-8 -*-
"""
Génère les pense-bêtes fiscaux (fichiers texte) du dossier fiscalite/ à partir des règles codées dans l'application :
docstrings et barèmes des modules compta.bilan_xx, compta.independant_pays.xx, compta.independant (Belgique),
vtc.fiscalite et core.etats_us. Aucun chiffre n'est saisi ici : relancer le script après une mise à jour des barèmes.

    cd dBSolutionV3 && python manage.py shell -c "exec(open('fiscalite/_generer.py').read())"
"""
import ast
import datetime
import importlib
import os
import re
import textwrap

from django.utils import translation

translation.activate("fr")

RACINE = os.path.join(os.getcwd(), "fiscalite")
LARGEUR = 116

PAYS = [
    ("BE", "Belgique"), ("FR", "France"), ("DE", "Allemagne"), ("NL", "Pays-Bas"), ("LU", "Luxembourg"),
    ("GB", "Royaume-Uni"), ("ES", "Espagne"), ("IT", "Italie"), ("GR", "Grece"), ("CH", "Suisse"),
    ("US", "Etats-Unis"),
    ("AT", "Autriche"), ("PT", "Portugal"), ("IE", "Irlande"), ("DK", "Danemark"), ("SE", "Suede"), ("FI", "Finlande"),
    ("PL", "Pologne"), ("CZ", "Tchequie"), ("SK", "Slovaquie"), ("HU", "Hongrie"), ("SI", "Slovenie"), ("HR", "Croatie"),
    ("RO", "Roumanie"), ("BG", "Bulgarie"), ("CY", "Chypre"), ("MT", "Malte"), ("EE", "Estonie"), ("LV", "Lettonie"),
    ("LT", "Lituanie"),
]
BILAN = {"DE": "compta/bilan_hgb.py", "NL": "compta/bilan_nl.py", "LU": "compta/bilan_lu.py", "GB": "compta/bilan_gb.py",
         "ES": "compta/bilan_es.py", "IT": "compta/bilan_it.py", "GR": "compta/bilan_gr.py", "CH": "compta/bilan_ch.py",
         "US": "compta/bilan_us.py"}

# Règles régionales / locales : reprises des docstrings des modules cités (aucune donnée nouvelle).
REGIONS = {
    "BE": [
        "IPP : taxe additionnelle communale au taux de la commune de résidence (compta/independant.py).",
        "Région de Bruxelles-Capitale : taxe sur les services de taxis (VLC compris), 614,32 € par vignette pour 2023, "
        "indexée chaque année (ordonnance du 9 juin 2022) ; montant saisi par l'exploitant (vtc/fiscalite.py).",
        "Wallonie, Flandre : aucune règle régionale codée.",
    ],
    "FR": ["Aucune règle régionale codée (impôts nationaux uniquement)."],
    "DE": [
        "Gewerbesteuer : Hebesatz de la commune (Gemeinde) ; à défaut 400 %, valeur à vérifier — saisie dans la fiche "
        "exploitant ou dans l'URL du bilan (?hebesatz=).",
        "Kirchensteuer de l'indépendant : 8 % ou 9 % selon le Land (option de l'estimation).",
    ],
    "NL": ["Aucune règle régionale codée."],
    "LU": ["ICC : taux communal, 225 % à Luxembourg-Ville (de 225 % à 350 % selon la commune) — compta/bilan_lu.py."],
    "GB": ["Estimation indépendant pour l'Angleterre, le pays de Galles et l'Irlande du Nord ; les taux écossais de "
           "l'impôt sur le revenu ne sont pas codés."],
    "ES": [
        "IRPF : escala autonómica de référence (total 19 % à 47 %) ; les barèmes propres de chaque communauté autonome "
        "ne sont pas codés.",
        "Territoires forales (País Vasco, Navarra) : IRPF et Impuesto sobre Sociedades propres, non couverts.",
    ],
    "IT": [
        "Addizionale regionale IRPEF : 1,23 % minimum, majorable par la région ; addizionale comunale jusqu'à 0,8 %.",
        "IRAP : 3,9 % ordinaire, les régions peuvent la majorer jusqu'à 0,92 point.",
    ],
    "GR": ["Aucune règle régionale codée (τέλος επιτηδεύματος des personnes morales : régime transitoire de l'Attique "
           "jusqu'en 2027, voir la partie société)."],
    "CH": [
        "Impôts cantonaux et communaux : dépendent du domicile / du siège ; saisis comme taux moyen ou taux effectif "
        "(société : de 4 % à 13 % environ) — ?taux_cantonal= dans l'URL du bilan.",
    ],
    "US": ["Un fichier par État dans ce dossier (sales tax, impôt des sociétés, impôt sur le revenu de l'indépendant)."],
    "AT": ["Aucune règle régionale codée."],
    "PT": [
        "Société : derrama municipal, jusqu'à 1,5 % du lucro tributável selon la commune (compta/bilan_ue.py).",
        "Madère et Açores : taux plus bas, non codés (l'estimation vaut pour le Portugal continental).",
    ],
    "IE": ["Aucune règle régionale codée."],
    "DK": ["Indépendant : kommuneskat de la commune à saisir dans les options ; à défaut, moyenne nationale du barème."],
    "SE": ["Indépendant : impôt de la commune et de la région à saisir dans les options ; à défaut, moyenne nationale du barème."],
    "FI": ["Indépendant : impôt de la commune et impôt d'Église à saisir dans les options ; à défaut, moyenne nationale du barème "
           "pour la commune."],
    "PL": ["Aucune règle régionale codée."],
    "CZ": ["Aucune règle régionale codée."],
    "SK": ["Aucune règle régionale codée."],
    "HU": ["Helyi iparűzési adó : 2 % au plus, selon la commune (compta/bilan_ue.py) ; non calculée pour l'indépendant."],
    "SI": ["Aucune règle régionale codée."],
    "HR": ["Indépendant au réel : taux inférieur et supérieur de la commune à saisir dans les options ; 20 % et 30 % à défaut de "
           "décision locale, 23 % et 33 % à Zagreb (compta/independant_pays/hr.py)."],
    "RO": ["Indépendant : la normă de venit dépend de l'activité et de la localité, montant à saisir dans les options."],
    "BG": ["Aucune règle régionale codée (патентен данък communal non calculé)."],
    "CY": ["Aucune règle régionale codée."],
    "MT": ["Aucune règle régionale codée."],
    "EE": ["Aucune règle régionale codée."],
    "LV": ["Aucune règle régionale codée."],
    "LT": ["Aucune règle régionale codée."],
}

SOCIETE_SANS_MODULE = {
    "BE": "Impôt des sociétés : 25 %, ou 20 % sur les 100 000 premiers euros (PME, conditions de l'art. 215 CIR 92) — "
          "vtc/fiscalite.py. Comptes annuels : schéma BNB.",
    "FR": "Impôt sur les sociétés : 25 %, ou 15 % sur les 42 500 premiers euros (CGI art. 219 I b) — vtc/fiscalite.py. "
          "Liasse fiscale française (2050 à 2059) non disponible : comptes annuels au schéma BNB.",
}


def docstring(chemin):
    with open(chemin, encoding="utf-8") as f:
        arbre = ast.parse(f.read())
    return ast.get_docstring(arbre) or ""


def bloc(texte, retrait=""):
    lignes = []
    for para in texte.splitlines():
        if not para.strip():
            lignes.append("")
            continue
        ind = len(para) - len(para.lstrip())
        lignes.extend(textwrap.wrap(para.strip(), LARGEUR - ind - len(retrait),
                                    initial_indent=retrait + " " * ind,
                                    subsequent_indent=retrait + " " * (ind + 2)) or [""])
    return "\n".join(lignes)


def titre(t, car="="):
    return f"\n{t}\n{car * len(t)}\n"


def valeur(v):
    return str(v).replace(".", ",")


def societe_ue(cc):
    """Paragraphe du pays dans la docstring de compta/bilan_ue.py (chaque pays y commence par « XX : »)."""
    m = re.search(rf"(?ms)^{cc} : (.+?)(?=^[A-Z]{{2}} : |^\s*$|\Z)", docstring("compta/bilan_ue.py"))
    texte = " ".join(m.group(1).split()) if m else ""
    return texte[:1].upper() + texte[1:]


def section_independant(cc):
    from compta.independant_pays import PAYS as REG
    if cc == "BE":
        return titre("INDEPENDANT (personne physique)") + "\n" + bloc(docstring("compta/independant.py")) + "\n"
    if cc not in REG:
        return titre("INDEPENDANT (personne physique)") + "\nAucune estimation codée.\n"
    m = importlib.import_module(f"compta.independant_pays.{REG[cc]}")
    out = [titre("INDEPENDANT (personne physique)"), f"Régime : {m.REGIME}\n", bloc(m.__doc__ or ""), ""]
    out.append(titre("Paramètres du barème (valeurs par défaut, modifiables par année dans « Barème »)", "-"))
    for annee, params in sorted(m.BAREMES.items()):
        out.append(f"Année {annee}")
        for p in params:
            if p.unite == "%":
                v = f"{valeur(p.defaut)} %"
            else:
                try:
                    v = f"{float(p.defaut):,.2f}".replace(",", " ").replace(".", ",").removesuffix(",00")
                except (TypeError, ValueError):
                    v = valeur(p.defaut)
            out.append(bloc(f"- {p.libelle} : {v}", "  "))
    out.append(titre("Données à saisir par l'indépendant (options)", "-"))
    for o in m.OPTIONS:
        defaut = dict(o.choix or []).get(o.defaut, o.defaut) if o.choix else o.defaut
        txt = f"- {o.libelle} (défaut : {defaut if defaut not in ('', None) else '—'})"
        if o.choix and len(o.choix) <= 12:
            txt += " ; choix : " + ", ".join(str(lib) for _, lib in o.choix)
        out.append(bloc(txt, "  "))
    out.append(titre("Livres et obligations", "-"))
    out.append(bloc(str(m.LIVRES)))
    out.append(titre("Sources", "-"))
    for nom, url in m.SOURCES:
        out.append(bloc(f"- {nom} : {url}", "  "))
    return "\n".join(out) + "\n"


def section_societe(cc):
    from core.pays import PROFILS, TVA_HORS_UE
    from vtc.fiscalite import TAUX_TVA_TRANSPORT
    out = [titre("SOCIETE")]
    p = PROFILS.get(cc)
    if p:
        out.append(f"Taxe sur le chiffre d'affaires : {p['taxe_nom']}")
        out.append(f"Plan comptable : {p['plan_comptable_nom']}")
        out.append(bloc(f"Comptes annuels : {p['comptes_annuels']}"))
        out.append(f"Paie nationale dans l'application : {'oui' if p['paie_native'] else 'non'}")
    if cc in TVA_HORS_UE:
        out.append(f"TVA, taux normal : {valeur(TVA_HORS_UE[cc])} % (core/pays.py)")
    if cc in TAUX_TVA_TRANSPORT:
        out.append(f"TVA sur les courses VTC (transport de personnes) : {valeur(TAUX_TVA_TRANSPORT[cc])} % (vtc/fiscalite.py)")
    out.append("")
    if cc in SOCIETE_SANS_MODULE:
        out.append(bloc(SOCIETE_SANS_MODULE[cc]))
    if cc in BILAN:
        out.append(bloc(docstring(BILAN[cc])))
    elif societe_ue(cc):
        out.append(bloc(societe_ue(cc)))
        out.append(bloc("Estimation dans l'application : impôt dû si tout le bénéfice était distribué (compta/bilan_ue.py)." if cc in ("EE", "LV") else
                        "Impôt estimé sur le résultat comptable avant impôts, sans corrections fiscales ni report de pertes (compta/bilan_ue.py)."))
    if cc == "DE":
        out.append(bloc("Impôts estimés (impots_hgb) : Körperschaftsteuer 15 %, Solidaritätszuschlag 5,5 % de la KSt, "
                        "Gewerbesteuer = (bénéfice + 25 % des intérêts au-delà de 200 000 €, arrondi à 100 € inférieur) "
                        "× 3,5 % × Hebesatz."))
    return "\n".join(out) + "\n"


def entete(cc, nom, sous=""):
    return (f"PENSE-BETE FISCAL — {nom.upper()} ({cc}){sous}\n"
            f"Généré le {datetime.date.today():%d/%m/%Y} depuis les règles codées dans l'application (fiscalite/_generer.py).\n"
            "Estimations : à faire valider par le conseil du pays (comptable, fiscaliste). Les valeurs « à vérifier »\n"
            "des modules restent à vérifier.\n")


def fichier(chemin, contenu):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(contenu.rstrip() + "\n")


def etat_us(code, nom):
    from core import etats_us as E
    from compta.independant_pays import us
    out = [entete("US-" + code, nom, " — État"), titre("SALES TAX")]
    out.append(bloc(f"Taux de l'État : {valeur(E.SALES_TAX_ETATS[code])} % (hors taxes locales de comté et de ville). "
                    f"Source : {E.SOURCE_SALES_TAX}."))
    out.append(titre("SOCIETE (C corporation)"))
    out.append(f"Impôt fédéral : {valeur(E.TAUX_FEDERAL_IS)} % du bénéfice imposable.")
    bar = E.IMPOT_SOCIETES_ETATS.get(code, [])
    if not bar:
        out.append("Impôt de l'État sur le bénéfice : aucun.")
    elif len(bar) == 1:
        out.append(f"Impôt de l'État sur le bénéfice : {valeur(bar[0][1])} % (taux unique).")
    else:
        mode = "taux applicable à la totalité du bénéfice" if code in E.TAUX_SUR_TOUT_LE_BENEFICE else "par tranches"
        out.append(f"Impôt de l'État sur le bénéfice ({mode}) :")
        for seuil, taux in bar:
            out.append(f"  - à partir de {seuil:,} $".replace(",", " ") + f" : {valeur(taux)} %")
    if code in E.TAXES_CA_BRUT:
        out.append(bloc(f"Taxe sur le chiffre d'affaires brut : {E.TAXES_CA_BRUT[code]} (non calculée)."))
    out.append(f"Source : {E.SOURCE_IMPOT_SOCIETES}.")
    out.append(bloc("S corporation, LLC et entreprise individuelle (pass-through) : pas d'impôt des sociétés, bénéfice "
                    "imposé chez l'associé."))
    out.append(titre("INDEPENDANT (sole proprietor) — impôt de l'État"))
    if code in us.ETATS_SANS_IMPOT:
        txt = "Pas d'impôt sur le revenu des personnes physiques : 0 automatiquement."
        if code == "WA":
            txt += " (Washington : impôt sur certaines plus-values uniquement.)"
        out.append(bloc(txt))
    elif code in us.ETATS_FLAT:
        taux, ded = us.ETATS_FLAT[code]
        out.append(bloc(f"Taux unique de {valeur(taux)} % ; déduction ou exemption d'un célibataire : {ded} $ (doublée pour un "
                        "couple, approximation). Base = bénéfice − moitié de la self-employment tax − retraite − "
                        "assurance santé − déduction. Calcul automatique."))
    else:
        out.append(bloc("Barème progressif ou règles particulières non codés : saisir le taux moyen estimé dans "
                        "l'option « Impôt de l'État » de l'estimation."))
    out.append("Impôts locaux (comté, ville) non calculés.")
    out.append("Source : Tax Foundation, « State Individual Income Tax Rates and Brackets, 2026 ».")
    out.append(titre("FEDERAL"))
    out.append(bloc("Voir « 00 Etats-Unis - national.txt » (self-employment tax, impôt fédéral, QBI, retraite, child "
                    "tax credit, acomptes 1040-ES)."))
    return "\n".join(out)


def generer():
    from core.etats_us import ETATS_US
    n = 0
    for cc, nom in PAYS:
        dossier = os.path.join(RACINE, f"{cc} {nom}")
        contenu = [entete(cc, nom), section_societe(cc), section_independant(cc),
                   titre("REGIONS / ETATS / COMMUNES")]
        contenu += [bloc("- " + r, "") for r in REGIONS.get(cc, [])]
        fichier(os.path.join(dossier, f"00 {nom} - national.txt"), "\n".join(contenu))
        n += 1
        if cc == "US":
            for code, nom_e in ETATS_US:
                fichier(os.path.join(dossier, f"{code} {nom_e}.txt"), etat_us(code, nom_e))
                n += 1
    print(f"{n} fichiers écrits dans {RACINE}")


generer()

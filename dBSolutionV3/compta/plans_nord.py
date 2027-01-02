"""
Plans comptables : Danemark, Suède, Finlande, Irlande (intégrés par plans_ue.py).

    DK → fællesoffentlig standardkontoplan (Erhvervsstyrelsen). Numéros relevés sur kerp.dk, qui reprend le plan officiel ; la version
         en vigueur depuis le 01/01/2026 a renuméroté ou supprimé des comptes (dont les salaires) : ⚠ à rapprocher du fichier officiel.
         Terrains, bâtiments et machines : numéro du groupe (le plan officiel les subdivise en primo, tilgange, afgange…).
    SE → BAS 2026 (bas.se, version 1.1). Pas de compte de services en Suède distinct ni de dette de leasing dans BAS 2026.
    FI → Liikekirjuri 2026 (modèle de tilikartta publié par asteri.fi) ; pas de plan imposé par la loi.
    IE → nominal codes de Sage 50, comme au Royaume-Uni, avec les intitulés irlandais (PAYE, USC, PRSI) et la caisse en 1210
         (ie-kb.sage.com) ; pas de plan imposé par la loi.

⚠ Correspondances à valider par le revisor (DK), le redovisningskonsult (SE), le tilitoimisto (FI) ou l'accountant (IE).
"""
from django.utils.translation import gettext_lazy as _


def _plan(groupes):
    """{("compte national", "intitulé"): "pcmn pcmn…"} → {pcmn: (compte, intitulé)}."""
    return {pcmn: valeur for valeur, comptes in groupes.items() for pcmn in comptes.split()}


STANDARD_DK = _plan({
    ("6510", "Registreret kapital mv."): "100000",
    ("6591", "Andre reserver"): "130000",
    ("6940", "Overført overskud eller underskud"): "140000",
    ("7120", "Gæld til banker – langfristet"): "170000 173000",
    ("7240", "Leasingforpligtelse – langfristet"): "172000",
    ("5140", "Erhvervede immaterielle anlægsaktiver"): "200000 210000",
    ("5311", "Grunde og bygninger"): "220000 221000 221900",
    ("5411", "Produktionsanlæg og maskiner"): "230000 230900",
    ("5580", "Andre anlæg, driftsmateriel og inventar – årets tilgange"): "235500 240000 241000 260000",
    ("5610", "Andre anlæg, driftsmateriel og inventar – af- og nedskrivninger"): "240900 241900 260900",
    ("5701", "Finansielt leasede aktiver"): "252000 252900",
    ("6000", "Andre værdipapirer og kapitalandele"): "280000",
    ("6140", "Fremstillede varer og handelsvarer"): "340000",
    ("6190", "Tilgodehavender fra salg og tjenesteydelser"): "400000",
    ("6261", "Igangværende arbejder for fremmed regning"): "404000",
    ("7740", "Købsmoms"): "411000",
    ("6281", "Andre tilgodehavender (kortfristede)"): "416000 416100",
    ("7310", "Gæld til kreditinstitutter – kortfristet"): "430000",
    ("7440", "Leverandører af varer og tjenesteydelser"): "440000",
    ("7680", "Salgsmoms"): "451000",
    ("7920", "Skyldig A-skat"): "453000",
    ("7960", "Skyldigt ATP-bidrag"): "454000 454100 459000",
    ("7860", "Skyldig løn og gager"): "455000",
    ("7900", "Skyldige feriepenge"): "456000",
    ("7410", "Modtagne forudbetalinger fra kunder"): "460000",
    ("7610", "Deposita – kortfristet gæld"): "488000",
    ("8040", "Øvrig anden gæld"): "480000 489000 492000 499000 580000",
    ("6381", "Periodeafgrænsningsposter (aktiver)"): "490000",
    ("8070", "Periodeafgrænsningsposter (passiver)"): "493000",
    ("6480", "Bankkonto"): "550000",
    ("6470", "Likvide beholdninger"): "570000",
    ("1610", "Varekøb"): "600000 604000 604100",
    ("1770", "Varelagerregulering"): "609400",
    ("2810", "Andre eksterne omkostninger"): "610000 612720",
    ("2540", "Driftsomkostninger, personbiler"): "612700 612730 612740",
    ("2050", "El"): "612710",
    ("2180", "Forsikringer"): "612750",
    ("2530", "Leasingomkostninger, personbiler"): "612400",
    ("2670", "Revision og regnskabsmæssig assistance"): "613000",
    ("2890", "AM-bidragspligtig A-indkomst"): "618000 620200 620300 625000",
    ("2930", "Omkostninger til social sikring"): "621000",
    ("3050", "Af- og nedskrivninger af andre anlæg, driftsmateriel og inventar"): "630200",
    ("3180", "Øvrige andre driftsomkostninger"): "640000",
    ("3670", "Renter til banker og realkreditinstitutter"): "650000",
    ("3170", "Tab ved salg af materielle anlægsaktiver"): "663000",
    ("3740", "Aktuel skat"): "670000",
    ("1010", "Salg af varer og ydelser"): "700000 700100 700200",
    ("1550", "Øvrige andre driftsindtægter"): "700300 740000",
    ("3470", "Renter fra banker"): "750000",
    ("1530", "Gevinst ved salg af materielle anlægsaktiver"): "763000",
})
STANDARD_DK_DEFAUT = [
    ("10", "100000"), ("13", "130000"), ("14", "140000"), ("16", ("7050", "Andre hensatte forpligtelser")), ("17", "170000"),
    ("2", "260000"), ("3", "340000"), ("40", "400000"), ("41", "416000"), ("44", "440000"), ("4", "480000"), ("55", "550000"),
    ("57", "570000"), ("5", "480000"), ("60", "600000"), ("61", "610000"), ("62", "620200"), ("63", "630200"), ("64", "640000"),
    ("65", "650000"), ("66", "640000"), ("67", "670000"), ("70", "700000"), ("7", "740000"),
]

BAS_SE = _plan({
    ("2081", "Aktiekapital"): "100000",
    ("2086", "Reservfond"): "130000",
    ("2091", "Balanserad vinst eller förlust"): "140000",
    ("2350", "Andra långfristiga skulder till kreditinstitut"): "170000 172000 173000",
    ("1040", "Licenser"): "200000",
    ("1012", "Balanserade utgifter för programvaror"): "210000",
    ("1130", "Mark"): "220000",
    ("1110", "Byggnader"): "221000",
    ("1119", "Ackumulerade avskrivningar på byggnader"): "221900",
    ("1210", "Maskiner och andra tekniska anläggningar"): "230000",
    ("1219", "Ackumulerade avskrivningar på maskiner"): "230900",
    ("1220", "Inventarier, verktyg och installationer"): "235500 260000",
    ("1224", "Datorer (ej för produktion)"): "240000",
    ("1226", "Bilar och transportmedel (ej för produktion)"): "241000",
    ("1227", "Finansiellt leasade inventarier"): "252000",
    ("1229", "Ackumulerade avskrivningar på inventarier"): "240900 241900 252900 260900",
    ("1350", "Andelar och värdepapper i andra företag"): "280000",
    ("1460", "Lager av handelsvaror"): "340000",
    ("1510", "Kundfordringar"): "400000",
    ("1620", "Upparbetad men ej fakturerad intäkt"): "404000",
    ("2641", "Debiterad ingående moms"): "411000",
    ("1680", "Andra kortfristiga fordringar"): "416000 416100 580000",
    ("2411", "Kortfristiga lån från kreditinstitut"): "430000",
    ("2440", "Leverantörsskulder"): "440000",
    ("2611", "Utgående moms på försäljning inom Sverige, 25 %"): "451000",
    ("2710", "Personalskatt"): "453000",
    ("2731", "Avräkning lagstadgade sociala avgifter"): "454000 454100 459000",
    ("2821", "Löneskulder"): "455000",
    ("2920", "Upplupna semesterlöner"): "456000",
    ("2420", "Förskott från kunder"): "460000",
    ("2890", "Övriga kortfristiga skulder"): "480000 489000 499000",
    ("2897", "Mottagna depositioner, kortfristiga"): "488000",
    ("1790", "Övriga förutbetalda kostnader och upplupna intäkter"): "490000",
    ("2990", "Övriga upplupna kostnader och förutbetalda intäkter"): "492000",
    ("2970", "Förutbetalda intäkter"): "493000",
    ("1930", "Företagskonto"): "550000",
    ("1910", "Kassa"): "570000",
    ("4010", "Inköp av handelsvaror i Sverige"): "600000 604000 604100",
    ("4960", "Förändring av lager av handelsvaror"): "609400",
    ("6990", "Övriga externa kostnader"): "610000 612720",
    ("5611", "Drivmedel för personbilar, mc, m.m."): "612700",
    ("5310", "El för drift"): "612710",
    ("5613", "Reparation och underhåll av personbilar, mc, m.m."): "612730 612740",
    ("5612", "Försäkring och skatt för personbilar, mc, m.m."): "612750",
    ("5615", "Leasing av personbilar, mc, m.m."): "612400",
    ("6530", "Redovisningstjänster"): "613000",
    ("7220", "Löner till företagsledare"): "618000",
    ("7210", "Löner till tjänstemän"): "620200",
    ("7010", "Löner till kollektivanställda"): "620300",
    ("7510", "Arbetsgivaravgifter"): "621000",
    ("7290", "Förändring av semesterlöneskuld"): "625000",
    ("7832", "Avskrivningar på inventarier, verktyg och installationer"): "630200",
    ("7990", "Övriga rörelsekostnader"): "640000",
    ("8410", "Räntekostnader för långfristiga skulder"): "650000",
    ("7973", "Förlust vid avyttring av maskiner och inventarier"): "663000",
    ("8910", "Skatt som belastar årets resultat"): "670000",
    ("3001", "Försäljning inom Sverige, 25 % moms"): "700000 700100 700200",
    ("3911", "Hyresintäkter"): "700300",
    ("3994", "Försäkringsersättningar"): "740000",
    ("8311", "Ränteintäkter från bank"): "750000",
    ("3973", "Vinst vid avyttring av maskiner och inventarier"): "763000",
})
BAS_SE_DEFAUT = [
    ("10", "100000"), ("13", "130000"), ("14", "140000"), ("16", ("2290", "Övriga avsättningar")), ("17", "170000"), ("2", "260000"),
    ("3", "340000"), ("40", "400000"), ("41", "416000"), ("44", "440000"), ("4", "480000"), ("55", "550000"), ("57", "570000"),
    ("5", "416000"), ("60", "600000"), ("61", "610000"), ("62", "620200"), ("63", "630200"), ("64", "640000"), ("65", "650000"),
    ("66", "640000"), ("67", "670000"), ("70", "700000"), ("7", ("3990", "Övriga ersättningar, bidrag och intäkter")),
]

LIIKEKIRJURI_FI = _plan({
    ("2001", "Osakepääoma"): "100000",
    ("2061", "SVOP-rahasto"): "130000",
    ("2251", "Edellisten tilikausien voitto/tappio"): "140000",
    ("2621", "Lainat rahoituslaitoksilta, pitkäaikaiset"): "170000 172000 173000",
    ("1049", "Muut aineettomat oikeudet"): "200000",
    ("1040", "Atk-ohjelmat"): "210000",
    ("1101", "Maa- ja vesialueet"): "220000",
    ("1120", "Rakennukset"): "221000 221900",
    ("1161", "Koneet ja laitteet"): "230000 230900 235500 240000 240900 241000 241900 252000 252900 260000 260900",
    ("1440", "Osakkeet ja osuudet"): "280000",
    ("1549", "Muu vaihto-omaisuus"): "340000",
    ("1701", "Myyntisaamiset"): "400000",
    ("1849", "Muut siirtosaamiset"): "404000 416000 416100",
    ("1763", "Arvonlisäverosaamiset"): "411000",
    ("2821", "Lainat rahoituslaitoksilta, lyhytaikaiset"): "430000",
    ("2871", "Ostovelat"): "440000",
    ("2939", "Arvonlisäverovelka"): "451000",
    ("2949", "Muut lyhytaikaiset velat"): "453000 480000 488000 489000",
    ("2963", "TyEL-velka"): "454000 454100 459000",
    ("2979", "Siirtovelat"): "455000 456000 492000 493000",
    ("2864", "Saadut ennakot"): "460000",
    ("1800", "Siirtosaamiset"): "490000",
    ("2947", "Selvittelytili"): "499000",
    ("1910", "Pankkitili"): "550000",
    ("1900", "Kassa"): "570000",
    ("1990", "Pankkitilien väliset siirrot"): "580000",
    ("4000", "Ostot"): "600000 604000 604100",
    ("4404", "Aine- ja tavaravaraston muutos"): "609400",
    ("8760", "Muut kulut"): "610000 612720 640000 663000",
    ("7530", "Ajoneuvojen polttoaine"): "612700",
    ("7390", "Sähkö"): "612710",
    ("7540", "Ajoneuvojen huolto ja korjaus"): "612730 612740",
    ("7574", "Ajoneuvovakuutukset"): "612750",
    ("7744", "Kalustovuokra"): "612400",
    ("8380", "Taloushallintopalvelut"): "613000",
    ("5000", "Palkat ja palkkiot"): "618000 620200 620300 625000",
    ("6130", "TyEL-maksut ja muut henkilösivukulut"): "621000",
    ("6820", "Poistot"): "630200",
    ("9460", "Korkokulut lainoista"): "650000",
    ("9900", "Ennakkoverot"): "670000",
    ("3000", "Myynti"): "700000 700100 700200",
    ("3450", "Vuokratuotot"): "700300",
    ("3990", "Liiketoiminnan muut tuotot"): "740000 763000",
    ("9250", "Muut korkotuotot"): "750000",
})
LIIKEKIRJURI_FI_DEFAUT = [
    ("10", "100000"), ("13", "130000"), ("14", "140000"), ("16", "455000"), ("17", "170000"), ("2", "260000"), ("3", "340000"),
    ("40", "400000"), ("41", "416000"), ("44", "440000"), ("4", "480000"), ("55", "550000"), ("57", "570000"), ("5", "580000"),
    ("60", "600000"), ("61", "610000"), ("62", "620200"), ("63", "630200"), ("64", "640000"), ("65", "650000"), ("66", "640000"),
    ("67", "670000"), ("70", "700000"), ("7", "740000"),
]


def defaut(regles, plan):
    """Règles par préfixe : un compte PCMN du plan, ou directement (compte, intitulé)."""
    return [(p, plan[v] if isinstance(v, str) else v) for p, v in regles]


def plan_irlandais(ukgaap, ukgaap_defaut):
    """Plan du Royaume-Uni avec les intitulés et comptes irlandais."""
    plan = dict(ukgaap)
    plan.update({
        "453000": ("2210", "P.A.Y.E. and U.S.C."), "454000": ("2211", "P.R.S.I."), "454100": ("2211", "P.R.S.I."),
        "411000": ("2201", "VAT on Purchases"), "451000": ("2200", "VAT on Sales"), "621000": ("7006", "Employers P.R.S.I."),
        "570000": ("1210", "Cash"),
    })
    return plan, [(p, ("1210", "Cash") if p == "57" else v) for p, v in ukgaap_defaut]


PLANS_NORD = {
    "DK": {"code": "STANDARD_DK", "nom": _("Standardkontoplan danois (Erhvervsstyrelsen), 4 chiffres"), "comptes": STANDARD_DK,
           "defaut": defaut(STANDARD_DK_DEFAUT, STANDARD_DK), "conseil": _("revisor"), "plages": _("Likvide beholdninger 6470–6479, Bank 6480–6489"),
           "aide_tresorerie": _("Standardkontoplan : 6470 pour la caisse (6471, 6472… pour d'autres caisses), 6480 pour la banque (6481, 6482… "
                                "pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 7440 leverandører, 6190 tilgodehavender fra salg, 2810 andre eksterne omkostninger, 1010 salg…")},
    "SE": {"code": "BAS_SE", "nom": _("BAS-kontoplan 2026 (4 chiffres)"), "comptes": BAS_SE, "defaut": defaut(BAS_SE_DEFAUT, BAS_SE),
           "conseil": _("redovisningskonsult / revisor"), "plages": _("Kassa 1910–1919, Företagskonto 1930–1939"),
           "aide_tresorerie": _("BAS : 1910 pour la caisse (1911, 1912… pour d'autres caisses), 1930 pour la banque (1931, 1932… pour d'autres "
                                "comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 2440 leverantörsskulder, 1510 kundfordringar, 6990 övriga externa kostnader, 3001 försäljning…")},
    "FI": {"code": "LIIKEKIRJURI_FI", "nom": _("Liikekirjuri-tilikartta 2026 (4 chiffres)"), "comptes": LIIKEKIRJURI_FI,
           "defaut": defaut(LIIKEKIRJURI_FI_DEFAUT, LIIKEKIRJURI_FI), "conseil": _("tilitoimisto / tilintarkastaja"),
           "plages": _("Kassa 1900–1909, Pankkitilit 1910–1919"),
           "aide_tresorerie": _("Liikekirjuri : 1900 pour la caisse (1901, 1902… pour d'autres caisses), 1910 pour la banque (1911, 1912… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 2871 ostovelat, 1701 myyntisaamiset, 8760 muut kulut, 3000 myynti…")},
}
IRLANDE = {"code": "SAGE_IE", "nom": _("Nominal codes irlandais (Sage 50, 4 chiffres)"), "conseil": _("accountant (Chartered Accountants Ireland / CPA)"),
           "plages": _("Bank 1200–1209, Cash 1210–1219"),
           "aide_tresorerie": _("Sage 50 : 1210 pour la caisse (1211, 1212… pour d'autres caisses), 1200 pour la banque (1201, 1202… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 2100 creditors, 1100 debtors, 8250 sundry expenses, 4000 sales…")}
# Un seul chiffre de rang : dix banques et dix caisses au plus
TRESORERIE_NORD = {
    "DK": {"55": ("648", "Bankkonto", 4, 1), "57": ("647", "Likvide beholdninger", 4, 1)},
    "SE": {"55": ("193", "Företagskonto", 4, 1), "57": ("191", "Kassa", 4, 1)},
    "FI": {"55": ("191", "Pankkitili", 4, 1), "57": ("190", "Kassa", 4, 1)},
    "IE": {"55": ("120", "Bank Current Account", 4, 1), "57": ("121", "Cash", 4, 1)},
}
INVERSE_NORD = {
    "STANDARD_DK": {"7120": "173000", "5140": "210000", "5311": "221000", "5411": "230000", "5580": "241000", "5610": "241900",
                    "7960": "454000", "8040": "480000", "2540": "612700", "2890": "620200", "2810": "610000", "1550": "740000"},
    "BAS_SE": {"2350": "173000", "1220": "260000", "1229": "241900", "1680": "416000", "2731": "454000", "2890": "480000", "6990": "610000",
               "5613": "612730", "3001": "700000"},
    "LIIKEKIRJURI_FI": {"2621": "173000", "1161": "241000", "1849": "416000", "2949": "480000", "2963": "454000", "2979": "492000",
                        "8760": "610000", "7540": "612730", "5000": "620200", "3000": "700000", "3990": "740000", "1120": "221000"},
}

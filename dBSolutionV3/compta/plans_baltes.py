"""
Plans comptables : Estonie, Lettonie, Lituanie (intégrés par plans_ue.py), Chypre et Malte (intégrés par plans_comptables.py).

    EE → kontoplaan : aucun n'est imposé ; numéros du modèle publié par SmartAccounts (smartaccounts.eu). 1600 : numéro usuel, non vérifié.
    LV → kontu plāns (sia-registracija.lv ; 5721 pour la TVA : vestnesis.lv), plan traditionnel, non imposé. 2370 (usage récent),
         5140 et 5160 sont des numéros usuels, non vérifiés.
    LT → pavyzdinis sąskaitų planas des normes lituaniennes (norian.lt, avnt.lrv.lt).
    CY, MT → pas de plan national : nominal codes de Sage 50, comme au Royaume-Uni, avec les intitulés sociaux du pays.

Lettonie : la TVA collectée et la TVA déductible sont sur le même compte 5721.
⚠ Correspondances à valider par le raamatupidaja (EE), le grāmatvedis (LV), le buhalteris (LT) ou l'accountant (CY, MT).
"""
from django.utils.translation import gettext_lazy as _

from .plans_centre import regles_usuelles
from .plans_nord import _plan

KONTOPLAAN_EE = _plan({
    ("2910", "Osakapital nimiväärtuses"): "100000",
    ("2950", "Kohustuslik reservkapital"): "130000",
    ("2970", "Eelmiste perioodide jaotamata kasum (kahjum)"): "140000",
    ("2810", "Pikaajaline pangalaen"): "170000 173000",
    ("2830", "Kapitalirendi pikaajaline osa"): "172000",
    ("1930", "Muu immateriaalne põhivara (sh tarkvaralitsentsid)"): "200000 210000",
    ("1800", "Maa"): "220000",
    ("1820", "Ehitised"): "221000",
    ("1821", "Ehitiste akumuleeritud kulum"): "221900",
    ("1830", "Masinad ja seadmed"): "230000 235500 241000 252000",
    ("1831", "Masinate ja seadmete akumuleeritud kulum"): "230900 241900 252900",
    ("1840", "Muu materiaalne põhivara"): "240000 260000",
    ("1841", "Muu materiaalse põhivara akumuleeritud kulum"): "240900 260900",
    ("1600", "Pikaajalised finantsinvesteeringud"): "280000",
    ("1340", "Müügiks ostetud kaubad"): "340000",
    ("1200", "Ostjate laekumata arved"): "400000 404000",
    ("2311", "Sisendkäibemaks"): "411000",
    ("1226", "Arveldused aruandvate isikutega"): "416000 416100",
    ("2010", "Lühiajaline pangalaen"): "430000",
    ("2110", "Võlad Eesti tarnijatele"): "440000",
    ("2310", "Müügi käibemaks"): "451000",
    ("2330", "Isiku tulumaksu võlg"): "453000",
    ("2320", "Sotsiaalmaksu võlg"): "454000 454100 459000",
    ("2210", "Palgavõlg"): "455000",
    ("2280", "Puhkusetasu kohustus"): "456000",
    ("2500", "Ostjate ettemaksed"): "460000",
    ("2450", "Muud kreditoorsed võlad"): "480000 488000 489000 492000 493000",
    ("1239", "Muud ettemakstud kulud"): "490000",
    ("1100", "Arveldusarve pangas"): "550000",
    ("1000", "Kassa"): "570000",
    ("1224", "Tasaarveldused"): "499000 580000",
    ("4200", "Müüdud ostukaubad soetushinnas"): "600000 604000 604100 609400",
    ("4546", "Muud üldhalduskulud"): "610000 612710 612720",
    ("4523", "Autode kütusekulu"): "612700",
    ("4524", "Autode hooldus ja remondikulud"): "612730 612740",
    ("4521", "Autode kindlustus"): "612750",
    ("4520", "Autode kasutusrent"): "612400",
    ("4544", "Raamatupidamisteenus"): "613000",
    ("4514", "Juhatuse liikme tasud"): "618000",
    ("4510", "Palgakulu"): "620200 620300",
    ("4511", "Sotsiaalmaks töötasult"): "621000",
    ("4560", "Töötajatele tehtud erisoodustused"): "625000",
    ("4580", "Põhivara amortisatsioonikulu"): "630200",
    ("4990", "Muud ärikulud"): "640000",
    ("6060", "Pangalaenu intressikulud"): "650000",
    ("4910", "Kahju põhivara likvideerimisest ja müügist"): "663000",
    ("7000", "Ettevõtte tulumaks"): "670000",
    ("3000", "Kauba, teenuse müük Eestis"): "700000 700100 700200 700300",
    ("3560", "Muud äritulud"): "740000",
    ("6050", "Muud finantstulud – panga intressid"): "750000",
    ("3510", "Põhivara müük"): "763000",
})

KONTU_PLANS_LV = _plan({
    ("3110", "Pamatkapitāls vai līdzdalības kapitāls"): "100000",
    ("3310", "Rezerves kapitāls"): "130000",
    ("3420", "Iepriekšējo gadu nesadalītā peļņa"): "140000",
    ("5140", "Ilgtermiņa aizņēmumi no kredītiestādēm"): "170000 173000",
    ("5160", "Citi aizņēmumi (līzings)"): "172000",
    ("1120", "Koncesijas, patenti, licences; datoru programmas"): "200000 210000",
    ("1210", "Zemes gabali, ēkas, būves un citi nekustamā īpašuma objekti"): "220000 221000",
    ("1220", "Tehnoloģiskās iekārtas un mašīnas"): "230000 235500",
    ("1230", "Pārējie pamatlīdzekļi un inventārs"): "240000 241000 252000 260000",
    ("1290", "Pamatlīdzekļu nolietojums"): "221900 230900 240900 241900 252900 260900",
    ("1350", "Pārējie vērtspapīri"): "280000",
    ("2130", "Gatavie ražojumi un preces pārdošanai"): "340000",
    ("2310", "Norēķini ar pircējiem un pasūtītājiem"): "400000",
    ("2370", "Uzkrātie ieņēmumi"): "404000",
    ("5721", "Norēķini par pievienotās vērtības nodokli"): "411000 451000",
    ("2350", "Norēķini ar citiem debitoriem"): "416000 416100",
    ("5150", "Īstermiņa aizņēmumi no kredītiestādēm"): "430000",
    ("5310", "Norēķini ar piegādātājiem un darbuzņēmējiem"): "440000",
    ("5720", "Norēķini par citiem nodokļiem, nodevām un maksājumiem budžetam"): "453000 454000 454100 459000",
    ("5610", "Norēķini par darba algu"): "455000 456000",
    ("5210", "Norēķini par saņemtajiem avansiem"): "460000",
    ("5550", "Norēķini par parādiem personālam un pārējiem kreditoriem"): "480000 488000 489000 492000 499000",
    ("2410", "Nākamo periodu izdevumi"): "490000",
    ("5910", "Nākamo periodu ieņēmumi"): "493000",
    ("2620", "Norēķinu konti bankās"): "550000",
    ("2610", "Kase"): "570000",
    ("2670", "Pārējie naudas līdzekļi"): "580000",
    ("7120", "Preču iepirkšanas un piegādes izdevumi"): "600000 604000 604100 609400",
    ("7170", "Samaksa par darbiem un pakalpojumiem no ārienes"): "610000 612730 612740",
    ("7760", "Transporta izdevumi administrācijas vajadzībām (degviela)"): "612700",
    ("7770", "Citi vadīšanas un administrācijas izdevumi"): "612710 612400",
    ("7710", "Sakaru izdevumi"): "612720",
    ("7540", "Apdrošināšanas maksājumi"): "612750",
    ("7740", "Gada pārskata un revīzijas izdevumi"): "613000",
    ("7220", "Vadības un administrācijas algas"): "618000 620200",
    ("7210", "Strādnieku algas"): "620300",
    ("7310", "Sociālais nodoklis"): "621000",
    ("7240", "Citi personāla izdevumi"): "625000",
    ("7420", "Pamatlīdzekļu nolietojums (izdevumi)"): "630200",
    ("7550", "Pārējie saimnieciskās darbības izdevumi"): "640000",
    ("8220", "Samaksātie procenti un tamlīdzīgi izdevumi"): "650000",
    ("8290", "Pārējie izdevumi"): "663000",
    ("8810", "Peļņas nodoklis"): "670000",
    ("6110", "Ieņēmumi no pamatdarbības produkcijas un pakalpojumu pārdošanas"): "700000 700100 700200",
    ("6550", "Ieņēmumi no pamatlīdzekļu iznomāšanas"): "700300",
    ("6580", "Papildu ieguldījumi un citi ieņēmumi"): "740000",
    ("8120", "Pārējie ieņēmumi no procentiem"): "750000",
    ("8190", "Pārējie ieņēmumi"): "763000",
})

SASKAITU_PLANAS_LT = _plan({
    ("3011", "Paprastosios akcijos"): "100000",
    ("331", "Privalomasis arba atsargos (rezervinis) kapitalas"): "130000",
    ("3421", "Ankstesnių metų pelnas (nuostoliai)"): "140000",
    ("4220", "Ilgalaikiai įsipareigojimai pagal paskolų sutartis"): "170000 173000",
    ("4211", "Lizingo (finansinės nuomos) ar panašūs įsipareigojimai"): "172000",
    ("1140", "Koncesijų, patentų, licencijų, prekių ženklų įsigijimo savikaina"): "200000",
    ("1130", "Programinės įrangos įsigijimo savikaina"): "210000",
    ("1200", "Žemės įsigijimo savikaina"): "220000",
    ("1210", "Pastatų ir statinių įsigijimo savikaina"): "221000",
    ("1217", "Pastatų ir statinių nusidėvėjimas"): "221900",
    ("1220", "Mašinų ir įrangos įsigijimo savikaina"): "230000 235500",
    ("1227", "Mašinų ir įrangos nusidėvėjimas"): "230900",
    ("1230", "Transporto priemonių įsigijimo savikaina"): "241000 252000",
    ("1237", "Transporto priemonių nusidėvėjimas"): "241900 252900",
    ("1240", "Kitų įrenginių, prietaisų ir įrankių įsigijimo savikaina"): "240000 260000",
    ("1247", "Kitų įrenginių, prietaisų ir įrankių nusidėvėjimas"): "240900 260900",
    ("1682", "Kitas ilgalaikis finansinis turtas"): "280000",
    ("2040", "Pirktos prekės, skirtos perparduoti"): "340000",
    ("2410", "Pirkėjų skolų vertė"): "400000",
    ("292", "Sukauptos pajamos"): "404000",
    ("2441", "Gautinas pridėtinės vertės mokestis"): "411000",
    ("2446", "Kitos gautinos sumos"): "416000 416100",
    ("4411", "Skolų kredito įstaigoms einamųjų metų dalis"): "430000",
    ("4430", "Skolos tiekėjams už prekes ir paslaugas"): "440000",
    ("4492", "Mokėtinas pridėtinės vertės mokestis"): "451000",
    ("4481", "Mokėtinas gyventojų pajamų mokestis"): "453000",
    ("4482", "Mokėtinos socialinio draudimo įmokos"): "454000 454100 459000",
    ("4480", "Mokėtinas darbo užmokestis"): "455000",
    ("4485", "Atostoginių kaupiniai"): "456000",
    ("4420", "Iš pirkėjų gauti avansai"): "460000",
    ("4494", "Kitos mokėtinos sumos"): "480000 488000 489000 499000",
    ("291", "Ateinančių laikotarpių sąnaudos"): "490000",
    ("491", "Sukauptos sąnaudos"): "492000",
    ("492", "Ateinančių laikotarpių pajamos"): "493000",
    ("271", "Sąskaitos bankuose"): "550000",
    ("272", "Kasa"): "570000",
    ("273", "Pinigai kelyje"): "580000",
    ("6000", "Parduotų prekių savikaina"): "600000 604000 604100 609400",
    ("6312", "Kitos bendrosios ir administracinės sąnaudos"): "610000 612700 612710 612720 613000",
    ("6301", "Remonto ir eksploatacijos sąnaudos"): "612730 612740",
    ("6303", "Draudimo sąnaudos"): "612750",
    ("6300", "Nuomos sąnaudos"): "612400",
    ("6304", "Darbuotojų darbo užmokestis ir su juo susijusios sąnaudos"): "618000 620200 620300 621000 625000",
    ("6306", "Ilgalaikio materialiojo turto nusidėvėjimo sąnaudos"): "630200",
    ("6401", "Kitos veiklos sąnaudos"): "640000",
    ("6800", "Palūkanų sąnaudos"): "650000",
    ("6400", "Ilgalaikio turto perleidimo nuostoliai"): "663000",
    ("6900", "Ataskaitinių metų pelno ir panašūs mokesčiai"): "670000",
    ("5001", "Suteiktų paslaugų pajamos"): "700000 700200 700300",
    ("5000", "Parduotų prekių pajamos"): "700100",
    ("5401", "Kitos veiklos pajamos"): "740000",
    ("5802", "Palūkanų pajamos"): "750000",
    ("5400", "Ilgalaikio turto perleidimo pelnas"): "763000",
})

PLANS_BALTES = {
    "EE": {"code": "KONTOPLAAN_EE", "nom": _("Kontoplaan estonien (modèle SmartAccounts, 4 chiffres)"), "comptes": KONTOPLAAN_EE,
           "defaut": regles_usuelles(("2860", "Muud pikaajalised võlad"), KONTOPLAAN_EE), "conseil": _("raamatupidaja"),
           "plages": _("Kassa 1000–1009, Pank 1100–1109"),
           "aide_tresorerie": _("Kontoplaan : 1000 pour la caisse (1001, 1002… pour d'autres caisses), 1100 pour la banque (1101, 1102… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 2110 tarnijad, 1200 ostjad, 4546 üldhalduskulud, 3000 müük…")},
    "LV": {"code": "KONTU_PLANS_LV", "nom": _("Kontu plāns letton (4 chiffres)"), "comptes": KONTU_PLANS_LV,
           "defaut": regles_usuelles(("4310", "Citi uzkrājumi"), KONTU_PLANS_LV), "conseil": _("grāmatvedis"),
           "plages": _("Kase 2610–2619, Banka 2620–2629"),
           "aide_tresorerie": _("Kontu plāns : 2610 pour la caisse (2611, 2612… pour d'autres caisses), 2620 pour la banque (2621, 2622… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 5310 piegādātāji, 2310 pircēji, 7170 pakalpojumi, 6110 ieņēmumi…")},
    "LT": {"code": "SASKAITU_PLANAS_LT", "nom": _("Pavyzdinis sąskaitų planas lituanien"), "comptes": SASKAITU_PLANAS_LT,
           "defaut": regles_usuelles(("413", "Kiti atidėjiniai"), SASKAITU_PLANAS_LT), "conseil": _("buhalteris"),
           "plages": _("Bankas 2710–2719, Kasa 2720–2729"),
           "aide_tresorerie": _("Sąskaitų planas : 2720 pour la caisse (2721, 2722… pour d'autres caisses), 2710 pour la banque (2711, 2712… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 4430 skolos tiekėjams, 2410 pirkėjų skolos, 6312 administracinės sąnaudos, 5001 paslaugų pajamos…")},
}
TRESORERIE_BALTES = {
    "EE": {"55": ("110", "Arveldusarve pangas", 4, 1), "57": ("100", "Kassa", 4, 1)},
    "LV": {"55": ("262", "Norēķinu konti bankās", 4, 1), "57": ("261", "Kase", 4, 1)},
    "LT": {"55": ("271", "Sąskaitos bankuose", 4, 1), "57": ("272", "Kasa", 4, 1)},
    "CY": {"55": ("12", "Bank", 4), "57": ("13", "Petty Cash", 4)},
    "MT": {"55": ("12", "Bank", 4), "57": ("13", "Petty Cash", 4)},
}
INVERSE_BALTES = {
    "KONTOPLAAN_EE": {"2810": "173000", "1930": "210000", "1830": "241000", "1831": "241900", "1840": "260000", "1841": "260900",
                      "1200": "400000", "1226": "416000", "2320": "454000", "2450": "480000", "1224": "580000", "4200": "600000",
                      "4546": "610000", "4524": "612730", "4510": "620200", "3000": "700000"},
    "KONTU_PLANS_LV": {"5140": "173000", "1120": "210000", "1210": "221000", "1220": "230000", "1230": "241000", "1290": "241900",
                       "5721": "451000", "2350": "416000", "5720": "453000", "5610": "455000", "5550": "480000", "7120": "600000",
                       "7170": "610000", "7770": "612710", "7220": "620200", "6110": "700000"},
    "SASKAITU_PLANAS_LT": {"4220": "173000", "1220": "230000", "1230": "241000", "1237": "241900", "1240": "260000", "1247": "260900",
                           "2446": "416000", "4482": "454000", "4494": "480000", "6000": "600000", "6312": "610000", "6301": "612730",
                           "6304": "620200", "5001": "700000"},
}

# Chypre et Malte : intitulés sociaux du pays, sur les nominal codes de Sage 50
SOCIAL_SAGE = {
    "CY": ("P.A.Y.E.", "Social Insurance and GHS", "Employer's Social Insurance and GHS"),
    "MT": ("F.S.S. (income tax)", "Social Security Contributions", "Employer's Social Security Contributions"),
}


def plan_sage(pays, ukgaap, ukgaap_defaut):
    """Plan du Royaume-Uni avec les intitulés sociaux du pays."""
    impot, social, patronal = SOCIAL_SAGE[pays]
    plan = dict(ukgaap)
    plan.update({"453000": (ukgaap["453000"][0], impot), "454000": (ukgaap["454000"][0], social), "454100": (ukgaap["454100"][0], social),
                 "621000": (ukgaap["621000"][0], patronal)})
    return {"code": f"SAGE_{pays}", "comptes": plan, "defaut": ukgaap_defaut,
            "nom": _("Nominal codes (Sage 50, 4 chiffres) – pas de plan national"), "conseil": _("accountant"),
            "plages": _("Bank 1200–1299, Petty Cash 1300–1399"),
            "aide_tresorerie": _("Sage 50 : 1300 pour la caisse (1301, 1302… pour d'autres caisses), 1200 pour la banque (1201, 1202… pour "
                                 "d'autres comptes bancaires)."),
            "aide_contrepartie": _("Ex. : 2100 creditors, 1100 debtors, 8250 sundry expenses, 4000 sales…")}

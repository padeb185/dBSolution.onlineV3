"""
Plans comptables : Pologne, Tchéquie, Slovaquie, Hongrie (intégrés par plans_ue.py).

    PL → zakładowy plan kont : chaque société fixe le sien ; numéros d'un modèle publié pour les sp. z o.o.
         (ksiegowosc-spolek-zoo.pl), avec 130 pour la banque et 100 pour la caisse.
    CZ → směrná účtová osnova pro podnikatele, účtový rozvrh 2026 (az-data.cz) ; la loi impose les groupes à 2 chiffres.
    SK → rámcová účtová osnova pre podnikateľov 2026 (autoerp.sk, annexe 1 de la mesure MF SR 23054/2002-92).
    HU → egységes számlakeret (Számviteli törvény § 160) : la loi fixe les classes ; numéros usuels, en partie recoupés sur un
         számlatükör 2026 publié (njszt.hu). Les comptes 113 et 114 varient selon les sociétés.

Tchéquie et Slovaquie : la TVA collectée et la TVA déductible sont sur le même compte 343 (à subdiviser par le comptable).
⚠ Correspondances à valider par le księgowy (PL), l'účetní (CZ), l'účtovník (SK) ou le könyvelő (HU).
"""
from django.utils.translation import gettext_lazy as _

from .plans_nord import _plan, defaut

PLAN_PL = _plan({
    ("800", "Kapitał podstawowy"): "100000",
    ("801", "Kapitał zapasowy"): "130000",
    ("820", "Rozliczenie wyniku finansowego"): "140000",
    ("242", "Rozrachunki z tytułu pożyczek i kredytów"): "170000 173000",
    ("245", "Inne zobowiązania finansowe (leasing)"): "172000",
    ("020", "Wartości niematerialne i prawne"): "200000 210000",
    ("010", "Środki trwałe"): "220000 221000 230000 235500 240000 241000 252000 260000",
    ("070", "Umorzenie środków trwałych"): "221900 230900 240900 241900 252900 260900",
    ("031", "Długoterminowe aktywa finansowe"): "280000",
    ("331", "Towary"): "340000",
    ("201", "Rozrachunki z odbiorcami"): "400000",
    ("642", "Pozostałe rozliczenia międzyokresowe"): "404000",
    ("223", "VAT naliczony"): "411000",
    ("249", "Pozostałe rozrachunki"): "416000 416100 480000 488000 489000 499000 580000",
    ("138", "Kredyty bankowe"): "430000",
    ("202", "Rozrachunki z dostawcami"): "440000",
    ("222", "VAT należny"): "451000",
    ("225", "Pozostałe rozrachunki z urzędem skarbowym"): "453000",
    ("228", "Rozrachunki z ZUS"): "454000 454100 459000",
    ("231", "Rozrachunki z tytułu wynagrodzeń"): "455000",
    ("234", "Pozostałe rozrachunki z pracownikami"): "456000",
    ("205", "Zaliczki od odbiorców i dla dostawców"): "460000",
    ("641", "Rozliczenia międzyokresowe kosztów"): "490000 492000",
    ("840", "Rozliczenia międzyokresowe przychodów"): "493000",
    ("130", "Rachunek bankowy"): "550000",
    ("100", "Kasa"): "570000",
    ("732", "Wartość sprzedanych towarów w cenie zakupu"): "600000 604000 604100 609400",
    ("409", "Pozostałe koszty"): "610000 612720 612750",
    ("401", "Zużycie materiałów i energii"): "612700 612710",
    ("402", "Usługi obce"): "612730 612740 612400 613000",
    ("404", "Wynagrodzenia"): "618000 620200 620300 625000",
    ("405", "Ubezpieczenia społeczne i inne świadczenia"): "621000",
    ("400", "Amortyzacja"): "630200",
    ("761", "Pozostałe koszty operacyjne"): "640000 663000",
    ("751", "Koszty finansowe"): "650000",
    ("871", "Podatek dochodowy"): "670000",
    ("701", "Sprzedaż usług"): "700000 700200 700300",
    ("730", "Sprzedaż towarów"): "700100",
    ("760", "Pozostałe przychody operacyjne"): "740000 763000",
    ("750", "Przychody finansowe"): "750000",
})


def _tcheco_slovaque(t):
    """Les deux plans ont la même structure : t donne l'intitulé de chaque compte."""
    return _plan({(code, t[code]): comptes for code, comptes in {
        "411": "100000", "421": "130000", "428": "140000", "461": "170000 173000", "474": "172000", "014": "200000", "013": "210000",
        "031": "220000", "021": "221000", "081": "221900", "022": "230000 235500 240000 241000 252000 260000",
        "082": "230900 240900 241900 252900 260900", "063": "280000", "132": "340000", "311": "400000", "385": "404000",
        "343": "411000 451000", "378": "416000 416100", "231": "430000", "321": "440000", "342": "453000", "336": "454000 454100 459000",
        "331": "455000", "333": "456000", "324": "460000", "379": "480000 488000 489000", "395": "499000", "381": "490000",
        "383": "492000", "384": "493000", "221": "550000", "211": "570000", "261": "580000", "504": "600000 604000 604100 609400",
        "518": "610000 612720 612400 613000", "501": "612700", "502": "612710", "511": "612730 612740", "548": "612750 640000",
        "523": "618000", "521": "620200 620300 625000", "524": "621000", "551": "630200", "562": "650000", "541": "663000",
        "591": "670000", "602": "700000 700200 700300", "604": "700100", "648": "740000", "662": "750000", "641": "763000",
    }.items()})


OSNOVA_CZ = _tcheco_slovaque({
    "411": "Základní kapitál", "421": "Rezervní fond", "428": "Nerozdělený zisk minulých let", "461": "Dlouhodobé bankovní úvěry",
    "474": "Závazky z pachtu", "014": "Ostatní ocenitelná práva", "013": "Software", "031": "Pozemky", "021": "Stavby",
    "081": "Oprávky ke stavbám", "022": "Hmotné movité věci a jejich soubory", "082": "Oprávky k hmotným movitým věcem a jejich souborům",
    "063": "Realizovatelné cenné papíry a podíly", "132": "Zboží na skladě a v prodejnách", "311": "Odběratelé", "385": "Příjmy příštích období",
    "343": "Daň z přidané hodnoty", "378": "Jiné pohledávky", "231": "Krátkodobé bankovní úvěry", "321": "Dodavatelé", "342": "Ostatní přímé daně",
    "336": "Zúčtování sociálního zabezpečení a zdravotního pojištění", "331": "Zaměstnanci", "333": "Ostatní závazky vůči zaměstnancům",
    "324": "Přijaté zálohy a závdavky", "379": "Jiné závazky", "395": "Vnitřní zúčtování", "381": "Náklady příštích období",
    "383": "Výdaje příštích období", "384": "Výnosy příštích období", "221": "Bankovní účty", "211": "Pokladna", "261": "Peníze na cestě",
    "504": "Prodané zboží", "518": "Ostatní služby", "501": "Spotřeba materiálu", "502": "Spotřeba energie", "511": "Opravy a udržování",
    "548": "Ostatní provozní náklady", "523": "Odměny členům orgánů obchodní korporace", "521": "Mzdové náklady",
    "524": "Zákonné sociální pojištění", "551": "Odpisy dlouhodobého nehmotného a hmotného majetku", "562": "Úroky (náklad)",
    "541": "Zůstatková cena prodaného dlouhodobého majetku", "591": "Daň z příjmů – splatná", "602": "Tržby z prodeje služeb",
    "604": "Tržby za zboží", "648": "Ostatní provozní výnosy", "662": "Úroky (výnos)", "641": "Tržby z prodeje dlouhodobého majetku",
})
OSNOVA_SK = _tcheco_slovaque({
    "411": "Základné imanie", "421": "Zákonný rezervný fond", "428": "Nerozdelený zisk minulých rokov", "461": "Bankové úvery",
    "474": "Záväzky z nájmu", "014": "Oceniteľné práva", "013": "Softvér", "031": "Pozemky", "021": "Stavby", "081": "Oprávky k stavbám",
    "022": "Samostatné hnuteľné veci a súbory hnuteľných vecí", "082": "Oprávky k samostatným hnuteľným veciam",
    "063": "Realizovateľné cenné papiere a podiely", "132": "Tovar na sklade a v predajniach", "311": "Odberatelia",
    "385": "Príjmy budúcich období", "343": "Daň z pridanej hodnoty", "378": "Iné pohľadávky", "231": "Krátkodobé bankové úvery",
    "321": "Dodávatelia", "342": "Ostatné priame dane", "336": "Zúčtovanie s orgánmi sociálneho poistenia a zdravotného poistenia",
    "331": "Zamestnanci", "333": "Ostatné záväzky voči zamestnancom", "324": "Prijaté preddavky", "379": "Iné záväzky",
    "395": "Vnútorné zúčtovanie", "381": "Náklady budúcich období", "383": "Výdavky budúcich období", "384": "Výnosy budúcich období",
    "221": "Bankové účty", "211": "Pokladnica", "261": "Peniaze na ceste", "504": "Predaný tovar", "518": "Ostatné služby",
    "501": "Spotreba materiálu", "502": "Spotreba energie", "511": "Opravy a udržiavanie", "548": "Ostatné náklady na hospodársku činnosť",
    "523": "Odmeny členom orgánov spoločnosti a družstva", "521": "Mzdové náklady", "524": "Zákonné sociálne poistenie",
    "551": "Odpisy dlhodobého nehmotného a hmotného majetku", "562": "Úroky (náklad)", "541": "Zostatková cena predaného dlhodobého majetku",
    "591": "Splatná daň z príjmov", "602": "Tržby z predaja služieb", "604": "Tržby za tovar", "648": "Ostatné výnosy z hospodárskej činnosti",
    "662": "Úroky (výnos)", "641": "Tržby z predaja dlhodobého majetku",
})

SZAMLAKERET_HU = _plan({
    ("411", "Jegyzett tőke"): "100000",
    ("414", "Lekötött tartalék"): "130000",
    ("413", "Eredménytartalék"): "140000",
    ("444", "Beruházási és fejlesztési hitelek"): "170000 173000",
    ("448", "Pénzügyi lízing miatti kötelezettségek"): "172000",
    ("113", "Vagyoni értékű jogok"): "200000",
    ("114", "Szellemi termékek (szoftver)"): "210000",
    ("121", "Földterület"): "220000",
    ("123", "Épületek"): "221000",
    ("129", "Ingatlanok értékcsökkenése"): "221900",
    ("131", "Termelő gépek, berendezések, szerszámok"): "230000 235500",
    ("139", "Műszaki berendezések értékcsökkenése"): "230900",
    ("142", "Egyéb járművek"): "241000 252000",
    ("143", "Irodai, igazgatási berendezések és felszerelések"): "240000 260000",
    ("149", "Egyéb berendezések, járművek értékcsökkenése"): "240900 241900 252900 260900",
    ("171", "Tartós részesedések"): "280000",
    ("261", "Áruk beszerzési áron"): "340000",
    ("311", "Belföldi követelések (vevők)"): "400000",
    ("391", "Bevételek aktív időbeli elhatárolása"): "404000",
    ("466", "Előzetesen felszámított általános forgalmi adó"): "411000",
    ("368", "Különféle egyéb követelések"): "416000 416100",
    ("452", "Rövid lejáratú hitelek"): "430000",
    ("454", "Szállítók"): "440000",
    ("467", "Fizetendő általános forgalmi adó"): "451000",
    ("462", "Személyi jövedelemadó elszámolása"): "453000",
    ("473", "Társadalombiztosítási kötelezettség"): "454000 454100 459000",
    ("471", "Jövedelemelszámolási számla"): "455000 456000",
    ("453", "Vevőktől kapott előlegek"): "460000",
    ("479", "Különféle egyéb rövid lejáratú kötelezettségek"): "480000 488000 489000 499000",
    ("392", "Költségek, ráfordítások aktív időbeli elhatárolása"): "490000",
    ("482", "Költségek, ráfordítások passzív időbeli elhatárolása"): "492000",
    ("481", "Bevételek passzív időbeli elhatárolása"): "493000",
    ("384", "Elszámolási betétszámla"): "550000",
    ("381", "Pénztár"): "570000",
    ("389", "Átvezetési számla"): "580000",
    ("814", "Eladott áruk beszerzési értéke"): "600000 604000 604100 609400",
    ("529", "Egyéb igénybe vett szolgáltatások költségei"): "610000 612720 613000",
    ("511", "Vásárolt anyagok költségei (üzemanyag, energia)"): "612700 612710",
    ("523", "Karbantartási költségek"): "612730 612740",
    ("533", "Biztosítási díjak"): "612750",
    ("522", "Bérleti díjak"): "612400",
    ("541", "Bérköltség"): "618000 620200 620300 625000",
    ("561", "Szociális hozzájárulási adó"): "621000",
    ("571", "Terv szerinti értékcsökkenési leírás"): "630200",
    ("869", "Különféle egyéb ráfordítások"): "640000",
    ("872", "Fizetendő kamatok"): "650000",
    ("861", "Értékesített tárgyi eszközök könyv szerinti értéke"): "663000",
    ("891", "Társasági adó"): "670000",
    ("911", "Belföldi értékesítés árbevétele"): "700000 700100 700200 700300",
    ("969", "Különféle egyéb bevételek"): "740000",
    ("974", "Kapott kamatok"): "750000",
    ("961", "Értékesített tárgyi eszközök bevétele"): "763000",
})
_REGLES = [
    ("10", "100000"), ("13", "130000"), ("14", "140000"), ("17", "170000"), ("2", "260000"), ("3", "340000"), ("40", "400000"),
    ("41", "416000"), ("44", "440000"), ("4", "480000"), ("55", "550000"), ("57", "570000"), ("5", "580000"), ("60", "600000"),
    ("61", "610000"), ("62", "620200"), ("63", "630200"), ("64", "640000"), ("65", "650000"), ("66", "640000"), ("67", "670000"),
    ("70", "700000"), ("7", "740000"),
]


def regles_usuelles(provision, plan):
    """Règles par préfixe communes à ces pays ; provision : (compte, intitulé) des provisions."""
    return [("16", provision)] + defaut(_REGLES, plan)


PLANS_CENTRE = {
    "PL": {"code": "PLAN_PL", "nom": _("Zakładowy plan kont polonais (modèle sp. z o.o., 3 chiffres)"), "comptes": PLAN_PL,
           "defaut": regles_usuelles(("830", "Rezerwy"), PLAN_PL), "conseil": _("księgowy / biuro rachunkowe"),
           "plages": _("Kasa 10000–10099, Rachunek bankowy 13000–13099"),
           "aide_tresorerie": _("Plan kont : 10000 pour la caisse (10001, 10002… pour d'autres caisses), 13000 pour la banque (13001, 13002… "
                                "pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 202 rozrachunki z dostawcami, 201 rozrachunki z odbiorcami, 402 usługi obce, 701 sprzedaż usług…")},
    "CZ": {"code": "OSNOVA_CZ", "nom": _("Účtová osnova pro podnikatele (3 chiffres)"), "comptes": OSNOVA_CZ,
           "defaut": regles_usuelles(("459", "Ostatní rezervy"), OSNOVA_CZ), "conseil": _("účetní / daňový poradce"),
           "plages": _("Pokladna 211000–211099, Bankovní účty 221000–221099"),
           "aide_tresorerie": _("Účtová osnova : 211000 pour la caisse (211001, 211002… pour d'autres caisses), 221000 pour la banque (221001, "
                                "221002… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 321 dodavatelé, 311 odběratelé, 518 ostatní služby, 602 tržby z prodeje služeb…")},
    "SK": {"code": "OSNOVA_SK", "nom": _("Rámcová účtová osnova pre podnikateľov (3 chiffres)"), "comptes": OSNOVA_SK,
           "defaut": regles_usuelles(("459", "Ostatné rezervy"), OSNOVA_SK), "conseil": _("účtovník / daňový poradca"),
           "plages": _("Pokladnica 211000–211099, Bankové účty 221000–221099"),
           "aide_tresorerie": _("Účtová osnova : 211000 pour la caisse (211001, 211002… pour d'autres caisses), 221000 pour la banque (221001, "
                                "221002… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 321 dodávatelia, 311 odberatelia, 518 ostatné služby, 602 tržby z predaja služieb…")},
    "HU": {"code": "SZAMLAKERET_HU", "nom": _("Egységes számlakeret hongrois (3 chiffres)"), "comptes": SZAMLAKERET_HU,
           "defaut": regles_usuelles(("421", "Céltartalékok"), SZAMLAKERET_HU), "conseil": _("könyvelő / adótanácsadó"),
           "plages": _("Pénztár 3810–3819, Bankszámla 3840–3849"),
           "aide_tresorerie": _("Számlakeret : 3810 pour la caisse (3811, 3812… pour d'autres caisses), 3840 pour la banque (3841, 3842… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 454 szállítók, 311 vevők, 529 egyéb szolgáltatások, 911 értékesítés árbevétele…")},
}
TRESORERIE_CENTRE = {
    "PL": {"55": ("130", "Rachunek bankowy", 5), "57": ("100", "Kasa", 5)},
    "CZ": {"55": ("2210", "Bankovní účty", 6), "57": ("2110", "Pokladna", 6)},
    "SK": {"55": ("2210", "Bankové účty", 6), "57": ("2110", "Pokladnica", 6)},
    "HU": {"55": ("384", "Elszámolási betétszámla", 4, 1), "57": ("381", "Pénztár", 4, 1)},
}
_INVERSE_CS = {"461": "173000", "022": "241000", "082": "241900", "343": "451000", "378": "416000", "336": "454000", "379": "480000",
               "504": "600000", "518": "610000", "511": "612730", "548": "640000", "521": "620200", "602": "700000"}
INVERSE_CENTRE = {
    "PLAN_PL": {"242": "173000", "020": "210000", "010": "241000", "070": "241900", "249": "480000", "228": "454000", "641": "490000",
                "732": "600000", "409": "610000", "401": "612700", "402": "612730", "404": "620200", "761": "640000", "701": "700000",
                "760": "740000"},
    "OSNOVA_CZ": _INVERSE_CS, "OSNOVA_SK": _INVERSE_CS,
    "SZAMLAKERET_HU": {"444": "173000", "142": "241000", "143": "260000", "149": "241900", "131": "230000", "368": "416000", "473": "454000",
                       "479": "480000", "814": "600000", "529": "610000", "511": "612700", "523": "612730", "541": "620200", "911": "700000",
                       "471": "455000"},
}

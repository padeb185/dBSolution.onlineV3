"""
Jantes d'origine — Porsche 911 GT3 / GT3 RS (et S/T), GT2 / GT2 RS à écrou central, 911 GT3 Cup et 911 GT3 R.

Les GT3 / GT3 RS de route à partir de la 997 phase 2 utilisent un écrou central (et non 5 vis) :
- 997 phase 2 : page « classic » Porsche (911 GT3 2009-12 « wheels with central lock system » ; GT3 RS 2010-11
  « 19-inch GT3 wheels with central lock ») ; dimensions reprises de koleso.ee / wheel-size (page 997 2008-2013).
  La GT3 RS 4.0 reste dans origine_porsche.py (la page Porsche ne précise pas sa fixation).
- 991 phases 1 et 2 : Technical Information Porsche « Approved Wheels and Tires » 911 GT3 / GT3 RS (991)
  (« 20-inch GT3 wheel with central lock ») ; dimensions reprises de koleso.ee / wheel-size.
- 992 phase 1 : Manufacturer's Certificate Porsche 26/23 « 911 GT3, 911 GT3 Touring, 911 GT3 RS » (écrou central,
  600 Nm) et 23/25 (S/T) ; dimensions du certificat (jantes « GT3 » 9.5J x 20 RO 46 / 12J x 21 RO 45,
  GT3 RS 10J x 20 RO 45 / 13J x 21 RO 31).
- 992 phase 2 : Manufacturer's Certificate Porsche 36/25 (type 992PA, à partir du millésime 2025).
Modèles course (écrou central) : fiches techniques Porsche Motorsport (911 GT3 Cup 2017 et 2021, 911 GT3 R 2010) ;
911 GT3 R 2023 : fiche stuttcars (« Specifications & Performance »), déport non indiqué (À vérifier).
Non repris : 911 GT3 Cup 1998 et 2006 (pas de fiche constructeur trouvée), couples de serrage non indiqués
(997, 991, modèles course).
"""
from ._outils import Fixation, G, T

P = "Porsche"
N911 = "https://koleso.ee/en/valuveljed/porsche/911/3806/"
CERT_992_23 = "https://static.nhtsa.gov/odi/tsbs/2023/MC-10245050-0001.pdf"
CERT_992_25 = "https://static.nhtsa.gov/odi/tsbs/2025/MC-11024135-0001.pdf"
TI_991 = "https://static.nhtsa.gov/odi/tsbs/2015/SB-10074881-3639.pdf"
CLASSIC_997 = "https://porsche.com/pap/accessoriesandservice/classic/models/997/997-gt3"


def ecrou_central(couple=None):
    return Fixation(1, "", "", "", "ECROU_CENTRAL", couple)


def d(av, pneu_av, ar, pneu_ar, variantes):
    return T(av, pneu_av, jante_ar=ar, pneu_ar=pneu_ar, variantes=variantes)


JANTES = [
    # ------------------------------------------------------------------ route
    G(P, "911", "997", ecrou_central(), phase="2", variantes=r"^GT3 (435|RS 450)$", libelle="GT3 écrou central",
      source=CLASSIC_997, remarques="Dimensions : koleso.ee / wheel-size, page 997 2008-2013 (" + N911 + "997-2008-2013/7674).",
      tailles=[
          d("8.5Jx19 ET53", "235/35 ZR19", "12Jx19 ET63", "305/30 R19", r"^GT3 435$"),
          d("9Jx19 ET47", "245/35 ZR19", "12Jx19 ET48", "325/30 ZR19", r"^GT3 RS"),
      ]),
    G(P, "911", "991", ecrou_central(), phase="1", variantes=r"^GT3", libelle="GT3 écrou central", source=TI_991,
      remarques="Dimensions : koleso.ee / wheel-size, page 991 2011-2017 (" + N911 + "991-2011-2017/7675).", tailles=[
          d("8.5Jx20 ET51", "245/35 R20 91V", "11Jx20 ET59", "295/30 R20 97V", r"^GT3 475$"),
          d("9Jx20 ET55", "245/35 ZR20 91Y", "12Jx20 ET47", "305/30 ZR20 103Y", r"^GT3 \d+$"),
          d("9.5Jx20 ET50", "265/35 ZR20 99Y", "12.5Jx21 ET48", "325/30 ZR21 108Y", r"^GT3 RS"),
      ]),
    G(P, "911", "991", ecrou_central(), phase="2", variantes=r"^(GT3|Speedster|R \d)", libelle="GT3 écrou central phase 2", source=TI_991,
      remarques="Dimensions : koleso.ee / wheel-size, page 991 2015-2020 (" + N911 + "991-2015-2020/7676) ; "
                "écrou central d'après la Technical Information 991 GT3 / GT3 RS et la source (alésage « 101 », écrous). "
                "GT3 Touring (2017) : absente des deux sources, montes de la GT3 reprises (mécanique identique) — À vérifier. "
                "911 R : fiche technique Porsche 2016 (jantes « 20\" GT3 » 9J x 20 ET55 / 12J x 20 ET47, "
                "https://newsroom.porsche.com/dam/jcr:2b3da612-12ca-4458-b37f-22da99433cd7/2016_911_R_Technical_Specifications.pdf.PDF).",
      tailles=[
          d("8.5Jx20 ET51", "245/35 R20 91V", "11Jx20 ET59", "295/30 R20 97V", r"^GT3( Touring)? \d+$"),
          d("9Jx20 ET55", "245/35 R20 91Z ; 245/35 ZR20 91Y", "12Jx20 ET47", "305/30 ZR20 103Y",
            r"^(GT3( Touring)? \d+$|Speedster|R \d)"),
          d("9.5Jx20 ET50", "265/35 ZR20 99Y", "12.5Jx21 ET48", "325/30 ZR21 108Y", r"^GT3 RS"),
      ]),
    G(P, "911", "992", ecrou_central(600), phase="1", variantes=r"^(GT3|S/T)", libelle="GT3 écrou central",
      source=CERT_992_23, tailles=[
          d("9.5Jx20 ET46", "255/35 ZR20 97Y ; 255/35 ZR20 93Y", "12Jx21 ET45", "315/30 ZR21 105Y",
            r"^(GT3( Touring)? \d+$|S/T)"),
          d("10Jx20 ET45", "275/35 ZR20 102Y", "13Jx21 ET31", "335/30 ZR21 109Y", r"^GT3 RS"),
      ]),
    G(P, "911", "992", ecrou_central(600), phase="2", variantes=r"^GT3( Touring| S/C)? \d+$", libelle="GT3 écrou central phase 2",
      source=CERT_992_25, remarques="Manufacturer's Certificate Porsche 36/25, type 992PA (911 GT3 et Touring). GT3 S/C (2026) : absente du "
                "certificat ; pneus 255/35 ZR 20 / 315/30 ZR 21 et jantes magnésium de la S/T d'après le dossier de presse "
                "Porsche du 14/04/2026, largeurs et déports de la S/T (certificat 26/23) — À vérifier.",
      tailles=[
          d("9.5Jx20 ET46", "255/35 ZR20 97Y", "12Jx21 ET45", "315/30 ZR21 105Y", r"^GT3( Touring| S/C)? \d+$"),
      ]),
    # ------------------------------------------------------------------ GT2 / GT2 RS
    G(P, "911", "993", Fixation(5, "130", "71.6", "M14 x 1,5", "ECROUS", 130), variantes=r"^GT2", libelle="GT2",
      source="https://www.alloywheelsdirect.net/porsche_alloy_wheels/911_993_gt2_alloys/18_porsche_techno_wheel_1829",
      remarques="Jantes « Techno » d'origine (revendeur Porsche) ; pneus 235/40 R18 / 285/35 R18 d'après koleso.ee "
                "(page 993, sans monte OEM) ; fixation de la page 993 (À vérifier).", tailles=[
          d("8Jx18 ET52", "235/40 ZR18", "10Jx18 ET40", "285/35 ZR18", r"^GT2"),
      ]),
    G(P, "911", "997", ecrou_central(), phase="2", variantes=r"^GT2 RS", libelle="GT2 RS écrou central",
      source="https://www.stuttcars.com/wp-content/uploads/2021/05/911-997-GT2-RS-2010-01-EN.pdf",
      remarques="Catalogue Porsche 911 GT2 RS 2010 (jantes 19\" à écrou central) ; dimensions : koleso.ee / wheel-size, "
                "page 997 2008-2013.", tailles=[
          d("9Jx19 ET47", "245/35 ZR19", "12Jx19 ET48", "325/30 ZR19", r"^GT2 RS"),
      ]),
    G(P, "911", "991", ecrou_central(), phase="2", variantes=r"^GT2 RS", libelle="GT2 RS écrou central",
      source="https://static.nhtsa.gov/odi/tsbs/2019/MC-10165157-9999.pdf",
      remarques="Technical Information Porsche 10/19 « 911 GT2 RS / GT3 RS » (monte été ; jantes GT2 RS à écrou central).",
      tailles=[
          d("9.5Jx20 ET50", "265/35 ZR20 99Y", "12.5Jx21 ET48", "325/30 ZR21 108Y", r"^GT2 RS"),
      ]),
    # ------------------------------------------------------------------ course
    G(P, "911 GT3 Cup", "Cup", ecrou_central(470), variantes=r"^3\.8 450$", libelle="997",
      source="https://www.carreracup.com.au/wp-content/uploads/2018/04/PA07_0002_Technical_Manual_GT3-Cup_2007_en_en.pdf",
      remarques="Technical handbook Porsche 911 GT3 Cup modèle 2007 : jantes BBS 3 pièces à écrou central (470 Nm), "
                "pneus pluie Michelin à la livraison. Versions 2010+ (jantes 9.5J / 12J) — À vérifier.",
      tailles=[d("9Jx18 ET43", "24/64-18", "11Jx18 ET30", "27/68-18", r"^3\.8 450$")]),
    G(P, "911 GT3 Cup", "Cup", ecrou_central(), variantes=r"^4\.0 485$", libelle="991",
      source="https://newsroom.porsche.com/en_AU/motorsports/media-guide/race-cars/porsche-911-gt3-cup.html",
      remarques="Jantes monobloc APP-Tech ; pneus course Michelin.", tailles=[
          d("10.5Jx18 ET28", "27/65-18", "12Jx18 ET53", "31/71-18", r"^4\.0 485$"),
      ]),
    G(P, "911 GT3 Cup", "Cup", ecrou_central(), variantes=r"^4\.0 510$", libelle="992",
      source="https://download.newsroom.porsche.com/dam/jcr:584909f3-fb23-4181-b134-ab56d3ba3153/"
             "PI20201212e_TechSpecs_Porsche%20911%20GT3%20Cup.pdf",
      remarques="Déport non indiqué par la fiche Porsche ; pneus course Michelin.", tailles=[
          d("12Jx18", "30/65-18", "13Jx18", "31/71-18", r"^4\.0 510$"),
      ]),
    G(P, "911 GT3 R", "GT3 R", ecrou_central(), variantes=r"^4\.0 500$", libelle="997",
      source="https://19january2021snapshot.epa.gov/sites/static/files/2017-03/documents/911_gt3_r_specs.pdf",
      remarques="Fiche « Specifications Porsche 911 GT3 R » : jantes forgées Rays.", tailles=[
          d("11Jx18 ET35", "27/65-18", "13Jx18 ET12.5", "31/71-18", r"^4\.0 500$"),
      ]),
    G(P, "911 GT3 R", "GT3 R", ecrou_central(), variantes=r"^4\.2 565$", libelle="992",
      source="https://www.stuttcars.com/?p=545800",
      remarques="Jantes BBS ; déport non indiqué ; arrière 13.5J sur le millésime 2026 selon Porsche (À vérifier).",
      tailles=[
          d("12.5Jx18", "30/68-18", "13Jx18", "31/71-18", r"^4\.2 565$"),
      ]),
]

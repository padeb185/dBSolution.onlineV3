LOT="Lot 258 (31 déc. 2026) : Dodge, Chrysler, reste de Jeep (fiches constructeur Amérique du Nord)"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
c="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/"
l=", lue le 31/12/2026 ; « Curb weight »"; x=", lue le 31/12/2026 dans l extrait de recherche ; « Curb weight »"
S=[("dodge_ca_charger_2021","Dodge Canada, fiche technique Charger 2021"+l+" : SXT propulsion 292 hp 1795 ; SXT AWD 300 hp 1911 ; R/T 1944 ; Scat Pack 392 1983"+d,c+"CANADA_2021_DG_Charger_ChargerSRT_SP.pdf"),
("dodge_na_challenger_2023","Dodge, fiche technique Challenger 2023"+l+" : SXT 1742 ; R/T automatique 1877 (manuelle 1885) ; Scat Pack manuelle 1915"+d,c+"2023_DG_Challenger_ChallengerSRT_SP.pdf"),
("dodge_na_durango_2018","Dodge, fiche technique Durango 2018"+l+" : 3.6 SXT propulsion 2123 ; 5.7 R/T propulsion 2348"+d,c+"2018_DG_Durango_SP.pdf"),
("dodge_na_journey_2013","Dodge, fiche technique Journey 2013"+l+" : 5 places, 2.4 traction 1735 ; 3.6 traction 1843"+d,c+"2013_DG_Journey_SP.pdf"),
("dodge_na_gcaravan_2017","Dodge, fiche technique Grand Caravan 2017"+x+" : 3.6 2050"+d,c+"2017_DG_Grand_Caravan_SP25p0eecmt1om4c7tdu85aatmik.pdf"),
("dodge_na_hornet_2023","Dodge, fiche technique Hornet 2023"+x+" : GT 3715 lb (1685 kg ; la fiche imprime 1600 kg, conversion erronée, 3715 lb confirmé par Edmunds et Cars.com) ; R/T PHEV 1875"+d,c+"2023_DG_Hornet_Specificationsvv3tgh6qrvokt8hluamra63unr.pdf"),
("chrysler_na_pacifica_2019","Chrysler, fiche technique Pacifica 2019"+x+" EPA : 3.6 1964"+d,c+"2019_CH_Pacifica_SPol8m710qko3vjksi9c1evjh8p3.pdf"),
("chrysler_na_pacificah_2020","Chrysler, fiche technique Pacifica Hybrid 2020"+x+" EPA : 2262"+d,c+"2020_CH_Pacifica_Hybrid_SPe4i264tuu0o9kv57qj7ttsprm9.pdf"),
("edmunds_voyager_2021","Edmunds, Chrysler Voyager 2021"+x+" 4330 lb (1964 kg) ; source secondaire, identique à la fiche constructeur du Pacifica"+d,"https://www.edmunds.com/chrysler/voyager/2021/features-specs/"),
("chrysler_na_200_2015","Chrysler, fiche technique 200 2015"+l+" : véhicule de base (2.4 traction) 1575"+d,c+"2015_CH_200_SP.pdf"),
("chrysler_na_300_2020","Chrysler, fiche technique 300 2020"+l+" : 3.6 propulsion 1820 (292 et 300 hp non distingués) ; 5.7 propulsion 1987"+d,c+"2020_CH_300_SPk6jnaodkq1u6l6t7818do2jm6s.pdf"),
("jeep_na_compass_2016","Jeep, fiche technique Compass 2016"+x+" : Sport 2 roues motrices manuelle 2.0 1409 ; 2.4 1407"+d,c+"2016_JP_Compass_SP4q80tvc58o7t88qle4p90ctivh.pdf"),
("jeep_na_patriot_2016","Jeep, fiche technique Patriot 2016"+x+" : Sport 2 roues motrices manuelle 2.0 1421 ; 2.4 3137 lb (1423 kg) d après la reprise de new-cars.com"+d,c+"2016_JP_Patriot_SP7oa3r8ans7dpqr4di0atp0t6b2.pdf"),
("jeep_na_wrangler_jk_2018","Jeep, fiche technique Wrangler JK 2018"+x+" : Sport manuelle 4075 lb (1848 kg)"+d,c+"2018JP_Wrangler_JK_SPfomog98ru906ulan5eg7d89s4s.pdf"),
("autopadre_wagoneer","Autopadre, Jeep Wagoneer"+x+" : 3.0 Hurricane propulsion 5825 lb (2642 kg), même valeur chez HotCars ; source secondaire"+d,"https://www.autopadre.com/vehicle-weight/jeep-wagoneer")]
def r(mo,g,p,k,*vs): return [(mo,g,p,v,w,k) for v,w in vs]
V={"Dodge":r("Charger","LD","1","dodge_ca_charger_2021",("3.6 V6 296",1795),("3.6 V6 304",1911),("R/T 5.7 V8 375",1944),("Scat Pack 6.4 V8 492",1983))
+r("Challenger","LC","1","dodge_na_challenger_2023",("3.6 V6 309",1742),("R/T 5.7 V8 380",1877),("Scat Pack 6.4 V8 492",1915))
+r("Durango","WD","1","dodge_na_durango_2018",("3.6 V6 294",2123),("R/T 5.7 V8 365",2348))
+r("Journey","JC","1","dodge_na_journey_2013",("2.4 174",1735),("3.6 V6 287",1843))+r("Grand Caravan","RT","1","dodge_na_gcaravan_2017",("3.6 V6 287",2050))
+r("Hornet","GT","1","dodge_na_hornet_2023",("GT 2.0 Turbo 272",1685),("R/T 1.3 PHEV 292",1875)),
"Chrysler":r("Pacifica","RU","1","chrysler_na_pacifica_2019",("3.6 V6 291",1964))+r("Pacifica","RU","1","chrysler_na_pacificah_2020",("Hybrid 264",2262))
+r("Voyager","RU","V","edmunds_voyager_2021",("3.6 V6 291",1964))+r("200","UF","1","chrysler_na_200_2015",("2.4 187",1575))
+r("300","LD","1","chrysler_na_300_2020",("3.6 V6 296",1820),("3.6 V6 304",1820),("5.7 Hemi V8 368",1987)),
"Jeep":r("Compass","MK","1","jeep_na_compass_2016",("2.0 160",1409),("2.4 174",1407))+r("Patriot","MK74","1","jeep_na_patriot_2016",("2.0 160",1421),("2.4 174",1423))
+r("Wrangler","JK","1","jeep_na_wrangler_jk_2018",("3.6 V6 289",1848))+r("Wagoneer","WS","1","autopadre_wagoneer",("3.0 Hurricane 426",2642))}

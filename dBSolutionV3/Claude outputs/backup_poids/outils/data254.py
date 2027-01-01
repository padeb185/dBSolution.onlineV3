LOT="Lot 254 (31 déc. 2026) : Range Rover (L405 2018, L460 hybrides), Discovery Sport, Honda"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
h="https://hondanews.eu/"
S=[("landrover_uk_rr_2018","Land Rover UK, brochure Range Rover 2018 (copie xr793.com), lue le 31/12/2026 ; « Weight from », définition non donnée : P400e 2509 ; V8 SC 525 2383 ; V8 SC 565 2497"+d,"https://xr793.com/wp-content/uploads/2022/10/2018-Range-Rover-UK.pdf"),
("landrover_td_rr_2022","Land Rover, Range Rover Technical Specification 2022, lue le 31/12/2026 ; « Unladen weight (EU) » : conducteur 75 kg, tous les pleins et 90 % de carburant inclus ; châssis court : P440e 2770 ; P510e 2810"+d,"https://www.landrover.ca/content/dam/lrdx/pdfs/xi/wltp/Range-Rover-WLTP-Insert-1L4602300000WXXEN01P.pdf"),
("landrover_uk_discosport_2015","Land Rover UK, brochure Discovery Sport 2015 (copie xr793.com), lue le 31/12/2026 ; « Weight from », définition non donnée : TD4 150 manuelle 5 places 1775 ; TD4 180 manuelle 5+2 places 1874"+d,"https://xr793.com/wp-content/uploads/2022/10/2015-Land-Rover-Discovery-Sport-UK.pdf"),
("honda_eu_crv_2018","Honda Europe, dossier de presse CR-V VTEC TURBO 2018, lu le 31/12/2026 ; « Kerb weight » non défini, données préliminaires : 173 PS manuelle 2 roues motrices 1501-1523 ; version 193 non saisie (colonnes contradictoires)"+d,h+"eu/en/cars/media/pressreleases/134941/2018-honda-cr-v-vtec-turbo-petrol4"),
("honda_eu_hrv_2021","Honda Europe, dossier de presse HR-V e:HEV 2021, lu le 31/12/2026 ; « Kerb weight » non défini : 1380-1401"+d,h+"eu/en/cars/media/pressreleases/346733/2021-honda-hr-v-ehev-3"),
("honda_eu_jazz_2020","Honda Europe, dossier de presse Jazz et Jazz Crosstar 2020, lu le 31/12/2026 ; « Kerb weight » non défini : Jazz 1228-1246 (Crosstar 1253-1255)"+d,h+"eu/en/cars/media/pressreleases/303367/2020-honda-jazz-and-jazz-crosstar-1"),
("honda_uk_civic_2015","Honda UK, dossier de presse Civic 2015, lu le 31/12/2026 ; « Kerb weight » non défini, 5 portes manuelle : 1.4 1184-1275 ; 1.8 1271-1341 ; 1.6 i-DTEC 1307-1425"+d,h+"gb/en/media/pressreleases/60499/2015-civic-and-civic-tourer-uk-press-kit"),
("honda_uk_hrv_2015","Honda UK, dossier de presse HR-V 2015, lu le 31/12/2026 ; « Kerb weight » avec 100 % de carburant, données préliminaires, manuelle : 1.5 i-VTEC 1241-1313 ; 1.6 i-DTEC 1324-1404"+d,h+"gb/en/cars/media/pressreleases/57030/honda-hr-v-uk-press-kit")]
def r(mo,g,p,k,*vs): return [(mo,g,p,v,w,k) for v,w in vs]
V={"Range Rover":r("Range Rover","L405","1","landrover_uk_rr_2018",("P400e 2.0 PHEV 404",2509),("5.0 V8 SC 525",2383),("SVAutobiography 5.0 V8 SC 565",2497))
+r("Range Rover","L460","1","landrover_td_rr_2022",("P440e 3.0 PHEV 440",2770),("P510e 3.0 PHEV 510",2810)),
"Land Rover":r("Discovery Sport","L550","1","landrover_uk_discosport_2015",("TD4 2.0 150",1775),("TD4 2.0 180",1874)),
"Honda":r("CR-V","RW","1","honda_eu_crv_2018",("1.5 VTEC Turbo 173",1501))+r("HR-V","RV","1","honda_eu_hrv_2021",("e:HEV 131",1380))
+r("Jazz","GR","1","honda_eu_jazz_2020",("e:HEV 109",1228))
+r("Civic","FK2","2","honda_uk_civic_2015",("1.4 100",1184),("1.8 i-VTEC 142",1271),("1.6 i-DTEC 120",1307))
+r("HR-V","RU","1","honda_uk_hrv_2015",("1.5 i-VTEC 130",1241),("1.6 i-DTEC 120",1324))}

LOT="Lot 256 (31 déc. 2026) : Suzuki, Honda Civic 2001-2005, Insight, CR-Z"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
h="https://hondanews.eu/"; l="https://www.levoissuzuki.co.uk/media/other/"; m="https://media.suzuki.co.uk/assets/documents/original/"
o="« Kerb weight inc full options »"
x="lu le 31/12/2026 dans l extrait de recherche"
S=[("suzuki_za_jimny_15","Suzuki Afrique du Sud, brochure Jimny 1.5 3 portes (copie Penta Motor Group), "+x+" ; « Kerb weight (min./with full option) » 1095 / 1110"+d,"https://pentamotorgroup.co.za/brochures/suzuki/jimny.pdf"),
("suzuki_uk_across_2020","Suzuki UK, dossier de presse Across, "+x+" ; "+o+" 1940, 306 HP"+d,m+"5364-SuzukiAcrossbooklet.pdf"),
("suzuki_uk_swace_122","Suzuki UK, brochure Swace 1.8 (moteur essence 102 PS et moteur électrique 53 kW, soit la version 122 ch), lue le 31/12/2026 ; "+o+" 1420"+d,"https://bluesky-cogcms.cdn.imgeng.in/media/2ipopgtp/new-suzuki-swace-hybrid-brochure-good-different.pdf"),
("suzuki_uk_evitara_2025","Suzuki UK, brochure e Vitara, "+x+" ; "+o+" : 49 kWh 106 kW 1702 ; 61 kWh 128 kW 1799 ; 61 kWh ALLGRIP-e 135 kW 1899"+d,l+"53545015/suzuki-eVitara-eBrochure.pdf"),
("suzuki_uk_swiftsport_16","Suzuki UK, Swift Press Pack 01/07/2013, "+x+" ; Swift Sport 1.6 136 PS : "+o+" 1045"+d,m+"1972-tech+spec.pdf"),
("suzuki_uk_swift_k12b","Suzuki UK, Swift Dualjet Technical Specifications, "+x+" ; 1.2 K12B 94 PS 5 portes SZ4 : "+o+" 1020"+d,m+"352-Dualjet+vs+Swift+Tech+Spec+&+Equipment.pdf"),
("suzuki_uk_vitara_2019","Suzuki UK, dossier de presse Vitara 2019, "+x+" ; "+o+" : 1160 / 1180 / 1230 / 1170 / 1195 / 1240 / 1265 ; rattachement par l ordre des colonnes (1.0 111 PS puis 1.4 140 PS)"+d,m+"4408-2019MYVitaraPressPackOct18.pdf"),
("suzuki_uk_grandvitara_2013","Suzuki UK, Grand Vitara Press Pack 28/03/2013, "+x+" ; 3 portes, "+o+" : 1.6 manuelle 1407 ; 2.4 manuelle 1446"+d,m+"2217-grand%20vitara%20tech%20spec.pdf"),
("honda_eu_civic_2003","Honda Europe, Civic range, 01/09/2003, lu le 31/12/2026 ; « Kerb weight » non défini, manuelle : 3 portes 1.4 1107-1141, 1.6 1133-1171, 1.7 CTDi 1266-1301 ; 4 portes IMA 1196-1210 ; berlines 4 portes 1.4 et 1.6 plus légères (1087 et 1102), autre carrosserie, non retenues"+d,h+"eu/en/cars/media/pressreleases/34263/civic-range"),
("honda_uk_insight_2009","Honda UK, dossier de presse Insight, "+x+" ; « Kerb weight » non défini : 1240"+d,h+"gb/en/cars/media/pressreleases/3541/honda-insight-press-kit"),
("honda_eu_hybrids_25","Honda Europe, 25 Years of Honda Hybrids, "+x+" ; coupé 124 PS / 174 Nm (CR-Z) : kerb weight 1198, non défini"+d,h+"eu/en/cars/media/pressreleases/481251/press-kit-25-years-of-honda-hybrids")]
def r(mo,g,p,k,*vs): return [(mo,g,p,v,w,k) for v,w in vs]
V={"Suzuki":r("Jimny","JB74","1","suzuki_za_jimny_15",("1.5 102",1095))+r("Across","AXAH54","1","suzuki_uk_across_2020",("2.5 Plug-in Hybrid 306",1940))
+r("Swace","E210","1","suzuki_uk_swace_122",("1.8 Hybrid 122",1420))
+r("e Vitara","YY8","1","suzuki_uk_evitara_2025",("e Vitara 144",1702),("e Vitara 174",1799),("e Vitara AWD 184",1899))
+r("Swift","FZ","1","suzuki_uk_swiftsport_16",("Sport 1.6 136",1045))+r("Swift","FZ","1","suzuki_uk_swift_k12b",("1.2 94",1020))
+r("Vitara","LY","1","suzuki_uk_vitara_2019",("1.0 Boosterjet 111",1160),("1.4 Boosterjet 140",1170))
+r("Grand Vitara","JT","1","suzuki_uk_grandvitara_2013",("1.6 106",1407),("2.4 169",1446)),
"Honda":r("Civic","EP","1","honda_eu_civic_2003",("1.4 90",1107),("1.6 110",1133),("1.7 i-CTDi 100",1266),("1.3 IMA 86",1196))
+r("Insight","ZE2","1","honda_uk_insight_2009",("1.3 IMA 98",1240))+r("CR-Z","ZF1","1","honda_eu_hybrids_25",("1.5 IMA 124",1198))}

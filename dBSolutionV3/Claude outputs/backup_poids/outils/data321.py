LOT="Lot 321 (31 déc. 2026) : documents constructeurs Volkswagen, Kia et Dacia (suite)"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_v=" ; Leergewicht avec conducteur 68 kg, 7 kg de bagages et reservoir a 90 %"
_s=" ; masse a vide en ordre de marche (MVODM) SANS conducteur, donc environ 75 kg sous la masse UE"
_n=" ; conducteur non precise dans le document"
_e=" (lu dans l extrait de recherche)"
_a="https://autocatalogarchive.com/wp-content/uploads/"
_c=" (copie autocatalogarchive.com), lu le 31/12/2026"
S=[
("vw_at_golf_2021_l321","Volkswagen Autriche, brochure Golf, novembre 2021"+_c+_v+" : GTD 200 DSG 1465 ; GTI Clubsport 300 DSG 1461 ; R 320 DSG 1551"+_f,_a+"2021/12/VW-Golf-2021-AT.pdf"),
("vw_at_passat_2021_l321","Volkswagen Autriche, brochure Passat, novembre 2021"+_c+_v+" : berline 2.0 TDI 122 DSG 1527"+_f,_a+"2021/12/VW-Passat-2021-AT.pdf"),
("vw_at_passat_2025_l321","Volkswagen Autriche, brochure Passat Variant, janvier 2025"+_c+_v+" : 2.0 TDI 122 1668"+_f,_a+"2025/02/VW-Passat-Variant-2025-AT.pdf"),
("vw_de_trocr_2021_l321","Volkswagen, Technik und Preise T-Roc R, annee-modele 2021, lu le 31/12/2026"+_v+" : R 2.0 TSI 300 DSG 1572"+_e+_f,"https://www.volkswagen.de/idhub/content/dam/onehub_pkw/importers/de/besitzer-und-nutzer/hilfe-und-dialogcenter/downloads/produktbroschueren/t-roc-a1/t-roc-r_technische_daten_preisliste.pdf"),
("kia_be_sportage_2022_l321","Kia Belgique, prix et specifications Sportage, 01/08/2022, lu le 31/12/2026 ; poids a vide"+_n+" : 1.6 T-GDi 150 manuelle 1451 ; 1.6 CRDi 115 manuelle 1490"+_f,"https://www.kia.com/content/dam/kwcms/kme/be/price-specs/my22/KIA_Sportage_Pricelist_MY22_BFR.pdf"),
("kia_de_sportage_2027_l321","Kia Deutschland, Preise und Daten Sportage, 01/01/2027, lu le 31/12/2026 ; EG-Leergewicht avec conducteur 75 kg et reservoir a 90 %, mini (colonne deduite de l ordre des boites et des consommations) : 1.6 CRDi 48V 136 manuelle 1632"+_f,"https://www.kia.com/content/dam/kwcms/kme/de/de/assets/contents/utility/Preisliste/Kia-Germany-Sportage-Preisliste.pdf"),
("dacia_fr_logan_2013_l321","Dacia France, brochure Logan 2013"+_c+_s+" : 1.2 16V 75 974 ; TCe 90 998 ; dCi 75 1059 ; dCi 90 1059"+_f,_a+"2016/05/Dacia-Logan-2013-FR.pdf"),
("dacia_fr_logan_2020_l321","Dacia France, brochure Logan 2020"+_c+_s+" : SCe 75 974 ; TCe 90 1013 ; ECO-G 100 1084 ; Blue dCi 95 1116"+_e+_f,_a+"2020/03/Dacia-Logan-2020-FR.pdf"),
("dacia_fr_duster_2013_l321","Dacia France, brochure Duster 2013"+_c+" ; MVODM"+_n+" : dCi 90 4x2 1221"+_f,_a+"2016/08/Dacia-Duster-2013-FR.pdf"),
("dacia_fr_duster_2016_l321","Dacia France, brochure Duster 2016"+_c+" ; a vide en ordre de marche"+_n+", somme avant 688 + arriere 477 : SCe 115 4x2 1165"+_e+_f,_a+"2016/08/Dacia-Duster-2016-FR.pdf"),
]
K=[x[0] for x in S]
L1=("Logan","L52","1");L2=("Logan","L52","2");G=("Golf","Mk8","1")
V={"Volkswagen":[G+("GTD 2.0 TDI 200",1465,K[0]),G+("GTI Clubsport 2.0 TSI 300",1461,K[0]),G+("R 2.0 TSI 320",1551,K[0]),
("Passat","B8","2","2.0 TDI 122",1527,K[1]),("Passat","B9","1","2.0 TDI 122",1668,K[2]),("T-Roc","A1","1","R 2.0 TSI 300",1572,K[3])],
"Kia":[("Sportage","NQ5","1","1.6 T-GDi 150",1451,K[4]),("Sportage","NQ5","1","1.6 CRDi 115",1490,K[4]),("Sportage","NQ5","2","1.6 CRDi 48V 136",1632,K[5])],
"Dacia":[L1+("1.2 16V 75",974,K[6]),L1+("TCe 90",998,K[6]),L1+("1.5 dCi 75",1059,K[6]),L1+("1.5 dCi 90",1059,K[6]),
L2+("SCe 75",974,K[7]),L2+("TCe 90",1013,K[7]),L2+("TCe 100 ECO-G 100",1084,K[7]),L2+("Blue dCi 95",1116,K[7]),
("Duster","HSA","2","1.5 dCi 90",1221,K[8]),("Duster","HSA","2","1.6 SCe 115",1165,K[9])]}

LOT="Lot 482 (1er janv. 2027) : Mazda, Hyundai, Kia, Subaru et Mitsubishi, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
Z="Mazda"; H="Hyundai"; K="Kia"; U="Subaru"; M="Mitsubishi"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(Z,"Mazda CX-50","CX-50","1","2.5 190",3706,1681,"2023 AWD, 187 hp : 3706 lb chez cars.com, KBB et iSeeCars","https://www.cars.com/research/mazda-cx_50-2023/specs"),
(Z,"Mazda CX-50","CX-50","1","2.5 Turbo 260",3907,1772,"2023 AWD, 256 hp : 3907 lb chez cars.com et iSeeCars","https://www.cars.com/research/mazda-cx_50-2023/specs/426923"),
(Z,"Mazda CX-50","CX-50","1","2.5 Hybrid 222",4008,1818,"CONSTRUCTEUR: fiche Mazda USA CX-50 Hybrid, 219 hp : 4008 lb","https://www.mazdausa.com/vehicles/cx-50-hybrid/compare-specs-and-trims-results"),
(Z,"Mazda CX-70","KK","1","3.3 Turbo MHEV 345",4863,2206,"2025 Turbo S AWD, 340 hp : 4863 lb chez cars.com et KBB","https://cars.com/research/mazda-cx_70-2025/specs/452544"),
(Z,"Mazda CX-90","KK","1","3.3 Turbo MHEV 284",4709,2136,"2024 Turbo Select AWD, 280 hp : 4709 lb chez cars.com ; The Drive : gamme de 4709 a 5243","https://www.cars.com/research/mazda-cx_90-2024/specs"),
(Z,"Mazda CX-90","KK","1","PHEV 2.5 328",5243,2378,"2024 PHEV Preferred AWD : 5243 lb chez cars.com ; The Drive : gamme de 4709 a 5243","https://www.cars.com/research/mazda-cx_90_phev-2024/specs/437366/"),
(H,"Palisade","LX2","1","3.8 V6 295",4127,1872,"2020 SE traction, 291 hp : 4127 lb chez cars.com et Autoblog","https://www.cars.com/research/hyundai-palisade-2020/specs/407906/"),
(H,"Palisade","LX3","1","3.5 V6 291",4420,2005,"2026 SE traction, 287 hp : 4420 lb chez cars.com et iSeeCars","https://www.cars.com/research/hyundai-palisade-2026/specs"),
(K,"Telluride","ON","1","3.8 V6 295",4112,1865,"2020 traction, 291 hp : 4112 lb chez cars.com (EX) et iSeeCars","https://www.cars.com/research/kia-telluride-2020/specs/405596/"),
(K,"K5 / Optima","DL3","1","1.6T 183",3115,1413,"CONSTRUCTEUR: fiche Kia USA K5 2021, LX traction, 180 hp : 3115 lb","https://www.KiaMedia.com/us/es/models/k5/2021/specifications"),
(K,"K5 / Optima","DL3","1","2.5 194",3230,1465,"CONSTRUCTEUR: fiche Kia USA K5 2025, traction, 191 hp : 3230 lb","https://kiamedia.com/us/en/models/k5/2025/specifications"),
(K,"Sorento","UM","1","2.4 GDI 188",3704,1680,"2016 L traction, 185 hp : 3704 lb chez autopadre, Edmunds et Autoblog","https://www.autopadre.com/vehicle-weight/kia-sorento/2016-l-32008"),
(U,"WRX","VA","1","2.0 Turbo 272",3267,1482,"2015 boite manuelle, 268 hp : 3267 lb chez cars.com, Edmunds et KBB","https://www.cars.com/research/subaru-wrx-2015/specs/"),
(U,"WRX","VB","1","2.4 Turbo 275",3297,1495,"CONSTRUCTEUR: fiche Subaru WRX 2022, boite manuelle, 271 hp : 3297 lb","https://s3.amazonaws.com/subarumedia.iconicweb.com/mediasite/attachments/2022_WRX_Specs-FINAL.pdf"),
(U,"Baja","BT","1","2.5 167",3480,1579,"2004 Sport, 165 hp : 3480 lb chez cars.com et KBB","https://www.cars.com/research/subaru-baja-2004/specs"),
(U,"Baja","BT","1","Turbo 2.5 Turbo 213",3610,1637,"2004 boite manuelle, 210 hp : 3610 lb chez cars.com et KBB","https://www.cars.com/research/subaru-baja-2004/specs/263677/"),
(U,"Forester","SH","1","2.5 Turbo 230",3460,1569,"2009 XT Limited, 224 hp : 3460 lb chez cars.com et Edmunds ; XT simple : 3440 chez cars.com et autopadre","https://www.cars.com/research/subaru-forester-2009/specs/302227/"),
(M,"Lancer","CY","1","Ralliart 2.0 Turbo 240",3462,1570,"2009, 237 hp : 3462 lb chez autopadre, Edmunds, KBB et WardsAuto","https://www.autopadre.com/vehicle-weight/mitsubishi-lancer/2009-ralliart-37946"),
(M,"Outlander","GF","1","2.4 167",3318,1505,"CONSTRUCTEUR: fiche Mitsubishi USA Outlander 2016, ES traction, 166 hp : 3318 lb","https://media.mitsubishicars.com/en-US/releases/2016-outlander-technical-and-mechanical-features"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l482"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 483 (1er janv. 2027) : Mazda, Hyundai, Kia et Genesis, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
Z="Mazda"; H="Hyundai"; K="Kia"; G="Genesis"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(Z,"Mazda CX-90","KK","1","3.3 Turbo MHEV 345",4899,2222,"2024 Turbo S AWD, 340 hp : 4899 lb chez cars.com et iSeeCars","https://www.cars.com/research/mazda-cx_90-2024/specs/437233"),
(H,"Palisade","LX3","1","2.5 Turbo Hybrid 334",4652,2110,"2026 Blue SEL traction, 329 hp : 4652 lb chez cars.com ; aussi chez iSeeCars et KBB","https://www.cars.com/research/hyundai-palisade_hybrid-2026/specs"),
(K,"Carnival / Sedona","KA4","1","1.6 T-GDi HEV 245",4852,2201,"2025 LXS, 242 hp : 4852 lb chez cars.com et iSeeCars ; KBB : 4967","https://www.cars.com/research/kia-carnival_hybrid-2025/specs"),
(G,"G80","DH","1","3.8 V6 GDI 4WD 315",4453,2020,"CONSTRUCTEUR: fiche Genesis G80 (newsroom.genesis.com), 3.8 V6 AWD : 4453 lb ; aussi iSeeCars et Edmunds 2017","https://newsroom.genesis.com/download/1389653/470173.pdf"),
(G,"GV80","JX1","2","2.5T AWD 304",4850,2200,"2025 Standard, 300 hp : 4850 lb chez cars.com et iSeeCars","https://www.cars.com/research/genesis-gv80-2025/specs/458466/"),
(G,"GV80","JX1","2","3.5T AWD 380",5082,2305,"2025 Advanced, 375 hp : 5082 lb chez iSeeCars, 5085 chez cars.com","https://www.iseecars.com/car/2025-genesis-gv80-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l483"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

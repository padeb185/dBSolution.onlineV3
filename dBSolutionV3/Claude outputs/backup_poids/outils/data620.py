LOT="Lot 620 (1er janv. 2027) : Alfa Romeo 33, 75, 155, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alfa Romeo', '33', '907', '1', '1.3 IE 88', None, 940, 'ADAC Herstellerangabe, 33 1.4 I.E. L 1351 cm3 88 PS 1993-1994, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/33/907/252095/'),
('Alfa Romeo', '75', '162B', '1', '1.6 110', None, 1060, 'ADAC Herstellerangabe, 75 1.6 110 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/75/162/253809/'),
('Alfa Romeo', '75', '162B', '1', '1.8 120', None, 1100, 'ADAC Herstellerangabe, 75 1.8 IE 120 PS 1989-1990, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/75/162-facelift/253819/'),
('Alfa Romeo', '75', '162B', '1', '2.0 Twin Spark 148', None, 1120, 'ADAC Herstellerangabe, 75 2.0 T. Spark 148 PS 1987-1988, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/75/162/253815/'),
('Alfa Romeo', '155', '167', '1', '1.8 Twin Spark 126', None, 1300, 'ADAC Herstellerangabe, 155 1.8 T.Spark Formula 126 PS 1994-1995, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167/289772/'),
('Alfa Romeo', '155', '167', '1', '2.0 Twin Spark 143', None, 1325, 'ADAC Herstellerangabe, 155 2.0 T.Spark 144 PS 1992-1993, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167/252121/'),
('Alfa Romeo', '155', '167', '1', '2.5 V6 165', None, 1405, 'ADAC Herstellerangabe, 155 2.5 V6 165 PS 1992-1993, boite manuelle, Leergewicht (EU) : 1405 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167/252122/'),
('Alfa Romeo', '155', '167', '1', 'Q4 2.0 Turbo 190', None, 1520, 'ADAC Herstellerangabe, 155 Q4 16V Turbo 190 PS 1993, boite manuelle, Leergewicht (EU) : 1520 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167/252124/'),
('Alfa Romeo', '155', '167', '1', '2.5 TD 125', None, 1470, 'ADAC Herstellerangabe, 155 2.5 TD 125 PS 1994-1995, boite manuelle, Leergewicht (EU) : 1470 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167/252127/'),
('Alfa Romeo', '155', '167', '1', '1.8 TS 16V 140', None, 1325, 'ADAC Herstellerangabe, 155 1.8 16V T.Spark S 140 PS 1996-1997, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167-facelift/974332/'),
('Alfa Romeo', '155', '167', '1', '2.0 TS 16V 150', None, 1325, 'ADAC Herstellerangabe, 155 2.0 16V T.Spark S 150 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/155/167-facelift/972023/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l620"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

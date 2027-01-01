LOT="Lot 590 (1er janv. 2027) : BMW Serie 3 E36 et E30, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('BMW', 'Série 3', 'E36', '1', '318i 113', None, 1235, 'ADAC Herstellerangabe, 318i 113 PS 4 portes 1990-1993, boite manuelle, Leergewicht (EU) : 1235 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/252133/'),
('BMW', 'Série 3', 'E36', '1', '320i 150', None, 1300, 'ADAC Herstellerangabe, 320i 150 PS 4 portes 1990-1998, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/981479/'),
('BMW', 'Série 3', 'E36', '1', '325i 192', None, 1320, 'ADAC Herstellerangabe, 325i 192 PS 4 portes 1990-1995, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/252134/'),
('BMW', 'Série 3', 'E36', '1', '318tds 90', None, 1280, 'ADAC Herstellerangabe, 318tds 90 PS 4 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/983004/'),
('BMW', 'Série 3', 'E36', '1', '325td 115', None, 1355, 'ADAC Herstellerangabe, 325td 115 PS 4 portes 1991-1998, boite manuelle, Leergewicht (EU) : 1355 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/981738/'),
('BMW', 'Série 3', 'E36', '1', '325tds 143', None, 1365, 'ADAC Herstellerangabe, 325tds 143 PS 4 portes 1993-1998, boite manuelle, Leergewicht (EU) : 1365 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e36/982602/'),
('BMW', 'Série 3', 'E30', '1', '316 90', None, 1000, 'ADAC Herstellerangabe, 316 90 PS 2 portes 1982-1987, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/3er-reihe/e30/254388/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l590"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

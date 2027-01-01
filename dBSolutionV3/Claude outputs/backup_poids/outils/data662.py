LOT="Lot 662 (1er janv. 2027) : Toyota Land Cruiser J70 et J80, Hilux N140, Corolla E70, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Toyota', 'Land Cruiser', 'J70', '1', 'LJ70 2.4 TD 86', None, 1700, 'ADAC Herstellerangabe, Land Cruiser LJ 70 2.4 Turbo Diesel 86 PS 1986-1990, boite manuelle, Leergewicht (EU) : 1700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/land-cruiser-j7-j9-j12-j15-j25/j7/290389/'),
('Toyota', 'Land Cruiser', 'J70', '1', 'KZJ70 3.0 TD 125', None, 1730, 'ADAC Herstellerangabe, Land Cruiser KJ 70 Turbo Diesel (2982 cm3) 125 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/land-cruiser-j7-j9-j12-j15-j25/j7/962605/'),
('Toyota', 'Land Cruiser', 'J80', '1', 'HDJ80 4.2 TD 167', None, 2210, 'ADAC Herstellerangabe, Land Cruiser Station HDJ 80 4.2 24V Diesel 167 PS 1990-1992, boite manuelle, Leergewicht (EU) : 2210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/land-cruiser-j8-j10-j20/j8/286346/'),
('Toyota', 'Land Cruiser', 'J80', '1', 'FZJ80 4.5 205', None, 2180, 'ADAC Herstellerangabe, Land Cruiser Station FZJ 80 4.5 24V Automatik 205 PS 1995-1998, boite automatique, Leergewicht (EU) : 2180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/land-cruiser-j8-j10-j20/j8/983633/'),
('Toyota', 'Hilux', 'N140', '1', '2.4 D 79', None, 1415, 'ADAC Herstellerangabe, Hilux Single Cab 2.5 Diesel (2446 cm3) 79 PS 1997, boite manuelle, Leergewicht (EU) : 1415 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/hilux/rzn/985102/'),
('Toyota', 'Corolla', 'E70', '1', '1.3 65', None, 872, 'ADAC Herstellerangabe, Corolla Liftback 1300 DX 65 PS 1982-1983, boite manuelle, Leergewicht (EU) : 872 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e7/267986/'),
('Toyota', 'Corolla', 'E70', '1', '1.6 75', None, 940, 'ADAC Herstellerangabe, Corolla Liftback 1600 DX 75 PS 1982-1983, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e7/267987/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l662"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

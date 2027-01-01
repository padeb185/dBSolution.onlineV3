LOT="Lot 638 (1er janv. 2027) : Toyota Celica et MR2, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Toyota', 'Celica', 'T200', '1', '1.8 116', None, 1110, 'ADAC Herstellerangabe, Celica 1.8 115 PS 1994-1999, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t20/982877/'),
('Toyota', 'Celica', 'T200', '1', '2.0 GT 175', None, 1210, 'ADAC Herstellerangabe, Celica 2.0 GT 175 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t20/982878/'),
('Toyota', 'Celica', 'T200', '1', '2.0 GT-Four 242', None, 1390, 'ADAC Herstellerangabe, Celica 2.0 GT-FOUR 242 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1390 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t20/252090/'),
('Toyota', 'Celica', 'T180', '1', '2.0 GTi 156', None, 1275, 'ADAC Herstellerangabe, Celica 2.0 GTi 156 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1275 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t18/258859/'),
('Toyota', 'Celica', 'T160', '1', '1.6 GT 16V 124', None, 1125, 'ADAC Herstellerangabe, Celica 1.6 GT 124 PS 1986-1987, boite manuelle, Leergewicht (EU) : 1125 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t16/258863/'),
('Toyota', 'Celica', 'T160', '1', '2.0 GT 16V 150', None, 1161, 'ADAC Herstellerangabe, Celica 2.0 GT 150 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1161 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t16/258864/'),
('Toyota', 'Celica', 'T160', '1', 'GT-Four 2.0 Turbo 185', None, 1430, 'ADAC Herstellerangabe, Celica 2.0 Turbo GT 4x4 185 PS 1988-1990, boite manuelle, Leergewicht (EU) : 1430 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/t16/258862/'),
('Toyota', 'MR2', 'W10', '1', '1.6 Twin Cam 124', None, 1030, 'ADAC Herstellerangabe, MR2 Coupe 124 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1030 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/mr2/w1/258856/'),
('Toyota', 'MR2', 'W20', '1', '2.0 GTi 156', None, 1265, 'ADAC Herstellerangabe, MR2 Coupe T-Bar GTi 156 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/mr2/w2/253355/'),
('Toyota', 'MR2', 'W20', '1', '2.0 GTi 175', None, 1285, 'ADAC Herstellerangabe, MR2 Coupe T-Bar 175 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/mr2/w2/253356/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l638"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

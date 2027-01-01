LOT="Lot 658 (1er janv. 2027) : Jaguar XJ, XJS, E-Type, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Jaguar', 'XJ', 'Series 3', '1', 'XJ6 3.4 163', None, 1770, 'ADAC Herstellerangabe, XJ 6 3.4 162 PS 1982-1985, boite manuelle, Leergewicht (EU) : 1770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/xj/serie-iii-facelift-2/259105/'),
('Jaguar', 'XJ', 'Series 3', '1', 'XJ6 4.2 205', None, 1780, 'ADAC Herstellerangabe, XJ 6 4.2 205 PS 1979-1986, boite manuelle, Leergewicht (EU) : 1780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/xj/serie-iii-facelift-2/259110/'),
('Jaguar', 'XJ', 'XJ40', '1', '3.2 200', None, 1735, 'ADAC Herstellerangabe, XJ 6 3.2 Kat. Sovereign 199 PS 1991-1992, boite manuelle, Leergewicht (EU) : 1735 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/xj/xj40/259125/'),
('Jaguar', 'XJ', 'XJ40', '1', '4.0 223', None, 1800, 'ADAC Herstellerangabe, XJ 6 4.0 Kat. 222 PS 1989-1994, boite manuelle, Leergewicht (EU) : 1800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/xj/xj40/259131/'),
('Jaguar', 'XJ-S', 'XJS', '1', '4.0 223', None, 1730, 'ADAC Herstellerangabe, XJS Coupe 4.0 222 PS 1991-1993, boite manuelle, Leergewicht (EU) : 1730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/xjs/1generation-facelift/259097/'),
('Jaguar', 'E-Type', 'Series 1', '1', '3.8 269', None, 1300, 'ADAC Herstellerangabe, E-Type Coupe Fixed Head 3.8 269 PS 1961-1964, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/e-type/serie-i/266642/'),
('Jaguar', 'E-Type', 'Series 3', '1', '5.3 V12 276', None, 1511, 'ADAC Herstellerangabe, E-Type Coupe 5.3 V12 2+2 276 PS 1971-1973, boite manuelle, Leergewicht (EU) : 1511 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/jaguar/e-type/serie-iii-facelift-2/266632/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l658"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

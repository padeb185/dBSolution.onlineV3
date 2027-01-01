LOT="Lot 609 (1er janv. 2027) : Citroen ZX, Xantia, Saxo, XM, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Citroën', 'ZX', 'N2', '1', '1.6 88', None, 1008, 'ADAC Herstellerangabe, ZX 1.6 Avantage 88 PS 3 portes 1992-1994, boite manuelle, Leergewicht (EU) : 1008 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/zx/1generation/254517/'),
('Citroën', 'ZX', 'N2', '1', '1.9 TD 90', None, 1102, 'ADAC Herstellerangabe, ZX 1.9 TD Aura 90 PS 3 portes 1993-1994, boite manuelle, Leergewicht (EU) : 1102 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/zx/1generation/254523/'),
('Citroën', 'ZX', 'N2', '2', '1.4 75', None, 970, 'ADAC Herstellerangabe, ZX 1.4 Blue Note 75 PS 3 portes 1996, boite manuelle, Leergewicht (EU) : 970 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/zx/1generation-facelift/289847/'),
('Citroën', 'ZX', 'N2', '2', '2.0 16v 150', None, 1170, 'ADAC Herstellerangabe, ZX 2.0 16V 150 PS 3 portes 1994-1996, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/zx/1generation-facelift/254489/'),
('Citroën', 'ZX', 'N2', '2', '1.9 TD 90', None, 1087, 'ADAC Herstellerangabe, ZX 1.9 TD Avantage 90 PS 3 portes 1994-1996, boite manuelle, Leergewicht (EU) : 1087 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/zx/1generation-facelift/254494/'),
('Citroën', 'Xantia', 'X', '1', '1.6 88', None, 1170, 'ADAC Herstellerangabe, Xantia 1.6 X 88 PS 1993-1997, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xantia/1generation/352015/'),
('Citroën', 'Xantia', 'X', '1', '1.9 TD 90', None, 1312, 'ADAC Herstellerangabe, Xantia 1.9 Turbo D SX 90 PS 1995-1998, boite manuelle, Leergewicht (EU) : 1312 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xantia/1generation/983622/'),
('Citroën', 'Xantia', 'X', '1', '2.1 TD 110', None, 1381, 'ADAC Herstellerangabe, Xantia Turbo D 12 SX 109 PS 1995-1998, boite manuelle, Leergewicht (EU) : 1381 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xantia/1generation/983842/'),
('Citroën', 'Saxo', 'S0', '1', '1.1 60', None, 825, 'ADAC Herstellerangabe, Saxo 1.1 Tonic II 60 PS 3 portes 1998-1999, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/saxo/1generation/988389/'),
('Citroën', 'Saxo', 'S0', '1', '1.4 75', None, 860, 'ADAC Herstellerangabe, Saxo 1.4 Tonic II 75 PS 3 portes 1998-1999, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/saxo/1generation/988390/'),
('Citroën', 'XM', 'Y', '1', '2.0 122', None, 1303, 'ADAC Herstellerangabe, XM Injection Classic 121 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1303 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xm/1generation/286149/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l609"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

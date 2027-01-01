LOT="Lot 680 (1er janv. 2027) : Alpina 1978-1999, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alpina', 'B3', 'E36', '1', 'B3 3.0 250', None, 1330, 'ADAC Herstellerangabe, B3 3.0 berline 250 PS 1993-1996, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/e36/283046/'),
('Alpina', 'B8', 'E36', '1', 'B8 4.6 333', None, 1490, 'ADAC Herstellerangabe, B8 4.6 berline 333 PS 1995-1998, boite manuelle, Leergewicht (EU) : 1490 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/e36/283055/'),
('Alpina', 'B6', 'E30', '1', 'B6 3.5 254', None, 1290, 'ADAC Herstellerangabe, B6 3.5 Kat. 254 PS 1987-1990, boite manuelle, Leergewicht (EU) : 1290 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/e30/283070/'),
('Alpina', 'C1', 'E21', '1', 'C1 2.3 170', None, 1110, 'ADAC Herstellerangabe, C1 2.3 170 PS 1980-1983, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/e21/283108/'),
('Alpina', 'B6', 'E21', '1', 'B6 2.8 200', None, 1195, 'ADAC Herstellerangabe, B6 2.8 200 PS 1978-1981, boite manuelle, Leergewicht (EU) : 1195 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/e21/283107/'),
('Alpina', 'B10', 'E34', '1', 'B10 3.5 254', None, 1540, 'ADAC Herstellerangabe, B10 3.5 254 PS 1988-1992, boite manuelle, Leergewicht (EU) : 1540 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b5-b7-b9-b10-d5-d10-5er-reihe/e34/283098/'),
('Alpina', 'B9', 'E28', '1', 'B9 3.5 245', None, 1350, 'ADAC Herstellerangabe, B9 3.5 245 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1350 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b5-b7-b9-b10-d5-d10-5er-reihe/e28/283111/'),
('Alpina', 'B7 Turbo', 'E28', '1', 'B7 Turbo 3.5 300', None, 1410, 'ADAC Herstellerangabe, B7 Turbo/1 300 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b5-b7-b9-b10-d5-d10-5er-reihe/e28/283110/'),
('Alpina', 'B7 Turbo', 'E12', '1', 'B7 Turbo 3.0 300', None, 1485, 'ADAC Herstellerangabe, B7 Turbo 300 PS 1978-1982, boite manuelle, Leergewicht (EU) : 1485 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b5-b7-b9-b10-d5-d10-5er-reihe/e12/283115/'),
('Alpina', 'B12', 'E32', '1', 'B12 5.0 350', None, 1860, 'ADAC Herstellerangabe, B12 5.0 350 PS 1988-1994, boite automatique, Leergewicht (EU) : 1860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b7-b11-b12-7er-reihe/e32/283121/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l680"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

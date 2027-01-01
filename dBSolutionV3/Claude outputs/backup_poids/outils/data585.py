LOT="Lot 585 (1er janv. 2027) : Audi 80 B2, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '80', 'B2', '1', '1.3 55', None, 890, 'ADAC Herstellerangabe, Audi 80 1.3 55 PS 2 portes 1978-1981, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262404/'),
('Audi', '80', 'B2', '1', '1.3 60', None, 950, 'ADAC Herstellerangabe, Audi 80 1.3 C 60 PS 2 portes 1981-1984, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262412/'),
('Audi', '80', 'B2', '1', '1.6 75', None, 950, 'ADAC Herstellerangabe, Audi 80 1.6 S 75 PS 2 portes 1978-1981, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262408/'),
('Audi', '80', 'B2', '1', '1.6 85', None, 950, 'ADAC Herstellerangabe, Audi 80 1.6 LS 85 PS 2 portes 1978-1981, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262410/'),
('Audi', '80', 'B2', '1', '1.8 90', None, 950, 'ADAC Herstellerangabe, Audi 80 1.8 CL 90 PS 2 portes 1983-1984, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262420/'),
('Audi', '80', 'B2', '1', 'GTE 1.8 112', None, 980, 'ADAC Herstellerangabe, Audi 80 1.8 GTE 112 PS 2 portes 1983-1984, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262416/'),
('Audi', '80', 'B2', '1', 'quattro 2.1 136', None, 1190, 'ADAC Herstellerangabe, Audi 80 quattro 2144 cm3 136 PS 4 portes 1983-1984, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262422/'),
('Audi', '80', 'B2', '1', '1.6 D 54', None, 980, 'ADAC Herstellerangabe, Audi 80 1.6 Diesel 54 PS 2 portes 1981-1984, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262414/'),
('Audi', '80', 'B2', '1', '1.6 TD 70', None, 1020, 'ADAC Herstellerangabe, Audi 80 1.6 Turbodiesel C 70 PS 4 portes 1982-1984, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b2/262419/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l585"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

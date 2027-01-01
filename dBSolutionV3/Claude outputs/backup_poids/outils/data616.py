LOT="Lot 616 (1er janv. 2027) : Fiat Ritmo, Regata, Argenta, 132, 124, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', 'Ritmo', '138', '1', '60 1.1 60', None, 860, 'ADAC Herstellerangabe, Ritmo 60 L 60 PS 3 portes 1978-1981, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/ritmo/138/263230/'),
('Fiat', 'Ritmo', '138', '1', '65 1.3 65', None, 860, 'ADAC Herstellerangabe, Ritmo 65 L 65 PS 5 portes 1979-1981, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/ritmo/138/263237/'),
('Fiat', 'Ritmo', '138', '1', '75 1.5 75', None, 870, 'ADAC Herstellerangabe, Ritmo 75 CL 75 PS 3 portes 1978-1983, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/ritmo/138/263232/'),
('Fiat', 'Ritmo', '138', '1', '1.7 D 55', None, 960, 'ADAC Herstellerangabe, Ritmo Diesel 1714 cm3 54 PS 5 portes 1981-1983, boite manuelle, Leergewicht (EU) : 960 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/ritmo/138/263241/'),
('Fiat', 'Regata', '138 R', '1', '70 1.3 65', None, 890, 'ADAC Herstellerangabe, Regata 70 ES 65 PS 1983-1985, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/regata/138/263121/'),
('Fiat', 'Regata', '138 R', '1', '100 S 1.6 100', None, 970, 'ADAC Herstellerangabe, Regata 100 Super 100 PS 1983-1986, boite manuelle, Leergewicht (EU) : 970 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/regata/138/263128/'),
('Fiat', 'Regata', '138 R', '1', 'D 1.9 65', None, 1000, 'ADAC Herstellerangabe, Regata Diesel Super 1929 cm3 65 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/regata/138/263126/'),
('Fiat', 'Argenta', '132A', '1', '2.0 113', None, 1180, 'ADAC Herstellerangabe, Argenta 2000 113 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/argenta/132-facelift/263145/'),
('Fiat', 'Argenta', '132A', '1', '2.0 i.e. 122', None, 1190, 'ADAC Herstellerangabe, Argenta 2000 i.e. 122 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/argenta/132-facelift/263146/'),
('Fiat', '132', '132', '1', '1.6 98', None, 1105, 'ADAC Herstellerangabe, 132 1600 98 PS 1977-1979, boite manuelle, Leergewicht (EU) : 1105 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/132/1generation-facelift-2/265292/'),
('Fiat', '124', '124', '1', '1.2 60', None, 900, 'ADAC Herstellerangabe, 124 60 PS 1966-1969, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/124/1generation/286800/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l616"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

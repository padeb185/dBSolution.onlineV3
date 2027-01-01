LOT="Lot 586 (1er janv. 2027) : Audi 100 C4, C3, C2, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '100', 'C4', '1', '2.0 101', None, 1310, 'ADAC Herstellerangabe, Audi 100 2.0 101 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1310 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941463/'),
('Audi', '100', 'C4', '1', '2.0 115', None, 1310, 'ADAC Herstellerangabe, Audi 100 2.0 E 116 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1310 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941602/'),
('Audi', '100', 'C4', '1', '2.3 133', None, 1370, 'ADAC Herstellerangabe, Audi 100 2.3 E 133 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941839/'),
('Audi', '100', 'C4', '1', '2.8 V6 174', None, 1400, 'ADAC Herstellerangabe, Audi 100 2.8 E 174 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1400 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941465/'),
('Audi', '100', 'C4', '1', '2.4 D 82', None, 1385, 'ADAC Herstellerangabe, Audi 100 2.4 D 82 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1385 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941603/'),
('Audi', '100', 'C4', '1', '2.5 TDI 115', None, 1425, 'ADAC Herstellerangabe, Audi 100 2.5 TDI 5 vitesses 116 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1425 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c4/941604/'),
('Audi', '100', 'C3', '1', '1.8 75', None, 1059, 'ADAC Herstellerangabe, Audi 100 1.8 75 PS 1982-1988, boite manuelle, Leergewicht (EU) : 1059 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3/253858/'),
('Audi', '100', 'C3', '1', '1.8 90', None, 1084, 'ADAC Herstellerangabe, Audi 100 1.8 Kat. 90 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1084 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3/253890/'),
('Audi', '100', 'C3', '1', '2.0 115', None, 1210, 'ADAC Herstellerangabe, Audi 100 2.0 115 PS 1984-1988, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3/253869/'),
('Audi', '100', 'C3', '1', '2.3 136', None, 1223, 'ADAC Herstellerangabe, Audi 100 2.3 E Kat. 136 PS 1988-1989, boite manuelle, Leergewicht (EU) : 1223 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3-facelift/262899/'),
('Audi', '100', 'C3', '1', '2.0 D 70', None, 1223, 'ADAC Herstellerangabe, Audi 100 2.0 Diesel 70 PS 1982-1988, boite manuelle, Leergewicht (EU) : 1223 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3/253884/'),
('Audi', '100', 'C3', '1', '2.0 TD 87', None, 1223, 'ADAC Herstellerangabe, Audi 100 2.0 Turbodiesel 87 PS 1983-1988, boite manuelle, Leergewicht (EU) : 1223 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c3/253866/'),
('Audi', '100', 'C2', '1', '1.6 85', None, 1110, 'ADAC Herstellerangabe, Audi 100 1.6 85 PS 2 portes 1976-1979, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c2/263185/'),
('Audi', '100', 'C2', '1', '2.0 115', None, 1170, 'ADAC Herstellerangabe, Audi 100 2.0 S 115 PS 2 portes 1977-1978, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c2/263187/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l586"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

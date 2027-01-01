LOT="Lot 584 (1er janv. 2027) : Audi 80 B3 et B4, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '80', 'B4', '1', '1.6 101', None, 1230, 'ADAC Herstellerangabe, Audi 80 1.6 E 100 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/952812/'),
('Audi', '80', 'B4', '1', '2.0 90', None, 1190, 'ADAC Herstellerangabe, Audi 80 2.0 90 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951779/'),
('Audi', '80', 'B4', '1', '2.0 115', None, 1230, 'ADAC Herstellerangabe, Audi 80 2.0 E 115 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951780/'),
('Audi', '80', 'B4', '1', '2.3 133', None, 1270, 'ADAC Herstellerangabe, Audi 80 2.3 E 133 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1270 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951781/'),
('Audi', '80', 'B4', '1', '2.6 V6 150', None, 1330, 'ADAC Herstellerangabe, Audi 80 2.6 E 150 PS 1992-1994, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/952071/'),
('Audi', '80', 'B4', '1', '2.8 V6 174', None, 1330, 'ADAC Herstellerangabe, Audi 80 2.8 E 174 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951778/'),
('Audi', '80', 'B4', '1', '1.9 TD 75', None, 1270, 'ADAC Herstellerangabe, Audi 80 1.9 TD 75 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1270 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951785/'),
('Audi', '80', 'B4', '1', '1.9 TDI 90', None, 1270, 'ADAC Herstellerangabe, Audi 80 1.9 TDI 90 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1270 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b4/951786/'),
('Audi', '80', 'B3', '1', '1.6 75', None, 1020, 'ADAC Herstellerangabe, Audi 80 1.6 75 PS 1986-1987, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253732/'),
('Audi', '80', 'B3', '1', '1.8 75', None, 1020, 'ADAC Herstellerangabe, Audi 80 1.8 75 PS 1986-1989, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253717/'),
('Audi', '80', 'B3', '1', '1.8 90', None, 1020, 'ADAC Herstellerangabe, Audi 80 1.8 S 90 PS 1986-1991, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253709/'),
('Audi', '80', 'B3', '1', '1.8 112', None, 1050, 'ADAC Herstellerangabe, Audi 80 1.8 E 112 PS 1986-1991, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253714/'),
('Audi', '80', 'B3', '1', '2.0 113', None, 1080, 'ADAC Herstellerangabe, Audi 80 2.0 E Kat. 113 PS 1988-1990, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253723/'),
('Audi', '80', 'B3', '1', '1.6 TD 80', None, 1090, 'ADAC Herstellerangabe, Audi 80 1.6 Turbodiesel 80 PS 1988-1990, boite manuelle, Leergewicht (EU) : 1090 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/80/b3/253730/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l584"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

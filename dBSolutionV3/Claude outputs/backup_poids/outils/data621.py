LOT="Lot 621 (1er janv. 2027) : Alfa Romeo 164, 145, 146, Spider, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alfa Romeo', '164', '164', '1', '2.0 V6 Turbo 205', None, 1515, 'ADAC Herstellerangabe, 164 2.0 V6 Turbo 204 PS 1991-1993, boite manuelle, Leergewicht (EU) : 1515 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/164/1generation/253261/'),
('Alfa Romeo', '164', '164', '1', '3.0 V6 24V 210', None, 1530, 'ADAC Herstellerangabe, 164 Super V6 24V 210 PS 1993-1997, boite manuelle, Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/164/1generation-facelift/982395/'),
('Alfa Romeo', '145', '930', '1', '1.3 90', None, 1147, 'ADAC Herstellerangabe, 145 1.4 1351 cm3 90 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1147 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/145/930/973327/'),
('Alfa Romeo', '145', '930', '1', '1.6 103', None, 1147, 'ADAC Herstellerangabe, 145 1.6 103 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1147 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/145/930/973032/'),
('Alfa Romeo', '146', '930', '1', '1.3 90', None, 1175, 'ADAC Herstellerangabe, 146 1.4 1351 cm3 90 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/146/930/973328/'),
('Alfa Romeo', '146', '930', '1', '1.6 103', None, 1175, 'ADAC Herstellerangabe, 146 1.6 103 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/146/930/973329/'),
('Alfa Romeo', 'Spider', '105 Spider', '1', '2000 Veloce 131', None, 1040, 'ADAC Herstellerangabe, Spider 2000 Veloce 131 PS 1971-1976, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/spider/105-115-gen2/263035/'),
('Alfa Romeo', 'Spider', '916', '1', '1.8 TS 16V 144', None, 1350, 'ADAC Herstellerangabe, Spider 1.8 16V T.Spark 144 PS 1998-2000, boite manuelle, Leergewicht (EU) : 1350 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/spider/916/986027/'),
('Alfa Romeo', 'Spider', '916', '1', '3.0 V6 192', None, 1420, 'ADAC Herstellerangabe, Spider 3.0 V6 24V 192 PS 1995-2000, boite manuelle, Leergewicht (EU) : 1420 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/spider/916/983434/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l621"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

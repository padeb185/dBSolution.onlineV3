LOT="Lot 660 (1er janv. 2027) : Skoda 105, 120 et Felicia, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Skoda', 'Felicia', '6U', '1', '1.3 54', None, 1010, 'ADAC Herstellerangabe, Felicia 1.3 X 54 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/felicia/1generation/983315/'),
('Skoda', 'Felicia', '6U', '1', '1.3 68', None, 1010, 'ADAC Herstellerangabe, Felicia 1.3 LX 68 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/felicia/1generation/268507/'),
('Skoda', 'Felicia', '6U', '1', '1.6 75', None, 1040, 'ADAC Herstellerangabe, Felicia 1.6 LX 75 PS 1995-1998, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/felicia/1generation/268508/'),
('Skoda', 'Felicia', '6U', '1', '1.9 D 64', None, 1095, 'ADAC Herstellerangabe, Felicia 1.9 D LX 64 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1095 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/felicia/1generation/984324/'),
('Skoda', '105', '742', '1', '105 46', None, 865, 'ADAC Herstellerangabe, S105 S 45 PS 1983-1986, boite manuelle, Leergewicht (EU) : 865 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/s105-120-130-135/1generation/269088/'),
('Skoda', '105', '742', '1', '120 52', None, 885, 'ADAC Herstellerangabe, S120 L 52 PS 1983-1988, boite manuelle, Leergewicht (EU) : 885 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/s105-120-130-135/1generation/269092/'),
('Skoda', '105', '742', '1', '120 58', None, 895, 'ADAC Herstellerangabe, S120 GLS 58 PS 1983-1986, boite manuelle, Leergewicht (EU) : 895 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/s105-120-130-135/1generation/269093/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l660"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

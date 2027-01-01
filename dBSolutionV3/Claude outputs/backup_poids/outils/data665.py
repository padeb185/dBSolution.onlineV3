LOT="Lot 665 (1er janv. 2027) : VW Type 2 T1 et T2a, Transporter T3, Ford Taunus 12M et 15M, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volkswagen', 'Type 2', 'T1', '1', '1.2 30', None, 1110, 'ADAC Herstellerangabe, T1 Kombi 1200 30 PS 1954-1960, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t1/282401/'),
('Volkswagen', 'Type 2', 'T1', '1', '1.2 34', None, 1125, 'ADAC Herstellerangabe, T1 Kombi 1200 34 PS 1960-1963, boite manuelle, Leergewicht (EU) : 1125 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t1/282402/'),
('Volkswagen', 'Type 2', 'T1', '1', '1.5 42', None, 1140, 'ADAC Herstellerangabe, T1 Kombi 1500 42 PS 1963-1965, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t1/282403/'),
('Volkswagen', 'Type 2', 'T2', '1', '1.6 47', None, 1360, 'ADAC Herstellerangabe, T2 Bus 1.6 47 PS 1967-1970, carrosserie Bus 7 a 9 places, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t2/282413/'),
('Volkswagen', 'Transporter', 'T3', '2', '1.9 78', None, 1395, 'ADAC Herstellerangabe, T3 Multivan 1.9 78 PS 1984-1990, carrosserie Multivan, boite manuelle, Leergewicht (EU) : 1395 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t3/264578/'),
('Volkswagen', 'Transporter', 'T3', '2', '2.1 95', None, 1480, 'ADAC Herstellerangabe, T3 Multivan 2.1 Kat. 95 PS 1985-1989, carrosserie Multivan, boite manuelle, Leergewicht (EU) : 1480 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t3/264608/'),
('Volkswagen', 'Transporter', 'T3', '2', '2.1 112', None, 1480, 'ADAC Herstellerangabe, T3 Multivan 2.1 112 PS 1984-1989, carrosserie Multivan, boite manuelle, Leergewicht (EU) : 1480 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t3/264604/'),
('Volkswagen', 'Transporter', 'T3', '2', '1.6 TD 70', None, 1480, 'ADAC Herstellerangabe, T3 Multivan 1.6 Turbodiesel 70 PS 1984-1990, carrosserie Multivan, boite manuelle, Leergewicht (EU) : 1480 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t3/264577/'),
('Volkswagen', 'Transporter', 'T3', '2', '1.7 D 57', None, 1465, 'ADAC Herstellerangabe, T3 Multivan 1.7 Diesel 57 PS 1987-1990, carrosserie Multivan, boite manuelle, Leergewicht (EU) : 1465 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw-nutzfahrzeuge/transporter/t3/264576/'),
('Ford', 'Taunus 12M', 'G13', '1', '12M 1.2 38', None, 850, 'ADAC Herstellerangabe, 12M 38 PS 2 portes 1955-1957, boite manuelle, Leergewicht (EU) : 850 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-12m-15m/g13-g4b-facelift/348554/'),
('Ford', 'Taunus 12M', 'G13', '1', '15M 1.5 55', None, 930, 'ADAC Herstellerangabe, 15M 55 PS 2 portes 1955-1957, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-12m-15m/g13-g4b-facelift/348555/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l665"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

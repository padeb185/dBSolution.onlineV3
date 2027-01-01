LOT="Lot 601 (1er janv. 2027) : Renault 12, 14, 20, 30, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', '12', 'R1170', '1', '1.3 54', None, 900, 'ADAC Herstellerangabe, R12 L 54 PS 1969-1975, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r12/1generation/267915/'),
('Renault', '12', 'R1170', '1', 'TS 1.3 60', None, 920, 'ADAC Herstellerangabe, R12 TS 60 PS 1972-1975, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r12/1generation/267917/'),
('Renault', '14', 'R1210', '1', '1.2 57', None, 865, 'ADAC Herstellerangabe, R14 1.2 L 57 PS 1977, boite manuelle, Leergewicht (EU) : 865 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r14/1generation/267865/'),
('Renault', '14', 'R1210', '1', 'TS 1.4 70', None, 890, 'ADAC Herstellerangabe, R14 1.4 LS 71 PS 1979-1981, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r14/1generation/267867/'),
('Renault', '20', 'R1270', '1', '1.6 90', None, 1175, 'ADAC Herstellerangabe, R20 1.6 L 90 PS 1976-1977, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r20/1generation/267862/'),
('Renault', '20', 'R1270', '1', '2.0 104', None, 1280, 'ADAC Herstellerangabe, R20 2.0 LS 103 PS 1981-1983, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r20/1generation/267856/'),
('Renault', '20', 'R1270', '1', '2.2 115', None, 1290, 'ADAC Herstellerangabe, R20 2.2 TX 115 PS 1980-1984, boite manuelle, Leergewicht (EU) : 1290 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r20/1generation/267860/'),
('Renault', '30', 'R1275', '1', 'V6 2.7 128', None, 1320, 'ADAC Herstellerangabe, R30 2.7 V6 TS 129 PS 1978-1981, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r30/1generation/267847/'),
('Renault', '30', 'R1275', '1', 'V6 2.7 144', None, 1340, 'ADAC Herstellerangabe, R30 2.7 V6 TX 143 PS 1979-1984, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r30/1generation/267848/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l601"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

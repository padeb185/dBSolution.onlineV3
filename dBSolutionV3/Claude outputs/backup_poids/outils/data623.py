LOT="Lot 623 (1er janv. 2027) : Alfa Romeo 90, Alfetta, Arna, SZ, 2600, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alfa Romeo', '90', '162', '1', '2.0 128', None, 1090, 'ADAC Herstellerangabe, 90 2.0 Iniezione 128 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1090 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/90/162/253849/'),
('Alfa Romeo', '90', '162', '1', '2.4 TD 110', None, 1250, 'ADAC Herstellerangabe, 90 2.4 Turbodiesel 110 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/90/162/253851/'),
('Alfa Romeo', 'Alfetta', '116', '1', '2.4 TD 95', None, 1250, 'ADAC Herstellerangabe, Alfetta 2.4 Turbo Diesel 95 PS 1983-1984, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/alfetta/116-facelift-3/263019/'),
('Alfa Romeo', 'Arna', '920', '1', 'ti 1.3 86', None, 920, 'ADAC Herstellerangabe, Arna 1.3 Ti 85 PS 3 portes 1983-1986, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/arna/920/253855/'),
('Alfa Romeo', 'SZ', 'ES-30', '1', '3.0 V6 210', None, 1260, 'ADAC Herstellerangabe, SZ Zagato 210 PS 1989-1992, boite manuelle, Leergewicht (EU) : 1260 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/sz-rz-zagato/es-30/253847/'),
('Alfa Romeo', '2600', '2600', '1', 'Berlina 2.6 L6 130', None, 1420, 'ADAC Herstellerangabe, 2600 Berlina 130 PS 1962-1969, boite manuelle, Leergewicht (EU) : 1420 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/2600/106/350082/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l623"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 650 (1er janv. 2027) : Mazda fin, Ford Scorpio, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mazda', 'Mazda 121', 'DB', '1', '1.3 73', None, 832, 'ADAC Herstellerangabe, 121 1.3 16V Canvas Top Chic 72 PS 1993-1994, boite manuelle, Leergewicht (EU) : 832 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/121/db/263638/'),
('Mazda', 'Xedos 6', 'CA', '1', '1.6 107', None, 1140, 'ADAC Herstellerangabe, Xedos 6 1.6 107 PS 1994-1998, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/xedos-6/ca-facelift/982937/'),
('Mazda', 'Mazda 323', 'BF', '1', '1.6 85', None, 950, 'ADAC Herstellerangabe, 323 1.6i Kat. LX 86 PS 3 portes 1986-1987, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/323/bf/263734/'),
('Mazda', '626', 'CB / GC', '1', '2.0 90', None, 1060, 'ADAC Herstellerangabe, 626 2.0 90 PS 4 portes 1979-1980, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/626/cb2/263960/'),
('Mazda', 'Mazda RX-7', 'SA/FB', '1', '12A Rotatif 105', None, 1060, 'ADAC Herstellerangabe, RX-7 SA2 105 PS 1979-1981, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/rx-7/sa2/263977/'),
('Mazda', '929', 'HB / HC / HD', '1', '2.0 120', None, 1180, 'ADAC Herstellerangabe, 929 2.0i GLX 120 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mazda/929/hb-facelift/263988/'),
('Ford', 'Scorpio', 'Scorpio', '1', '2.0 115', None, 1239, 'ADAC Herstellerangabe, Scorpio 2.0 CL 115 PS 5 portes 1985-1988, boite manuelle, Leergewicht (EU) : 1239 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/scorpio/i/284745/'),
('Ford', 'Scorpio', 'Scorpio', '1', '2.9 V6 150', None, 1329, 'ADAC Herstellerangabe, Scorpio 2.9i V6 GL 150 PS propulsion 1987-1988, boite manuelle, Leergewicht (EU) : 1329 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/scorpio/i/284759/'),
('Ford', 'Scorpio', 'Scorpio', '1', 'Cosworth 2.9 V6 24V 195', None, 1460, 'ADAC Herstellerangabe, Scorpio 2.9 V6 24V GL Automatik 194 PS 1989-1992, boite automatique, Leergewicht (EU) : 1460 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/scorpio/i-facelift/284785/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l650"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

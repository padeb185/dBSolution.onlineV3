LOT="Lot 641 (1er janv. 2027) : Nissan 300ZX Z31, Sunny B11, Cherry, Patrol, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Nissan', '300ZX', 'Z31', '1', '3.0 V6 170', None, 1414, 'ADAC Herstellerangabe, 300ZX 170 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1414 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/300zx/z31/259537/'),
('Nissan', '300ZX', 'Z31', '1', 'Turbo 3.0 V6 Turbo 228', None, 1479, 'ADAC Herstellerangabe, 300ZX Turbo 228 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1479 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/300zx/z31/259538/'),
('Nissan', 'Sunny', 'B11', '1', '1.5 75', None, 830, 'ADAC Herstellerangabe, Sunny 1.5 GL 75 PS 1982-1986, boite manuelle, Leergewicht (EU) : 830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/sunny/b11/259463/'),
('Nissan', 'Sunny', 'B11', '1', '1.7 D 54', None, 910, 'ADAC Herstellerangabe, Sunny 1.7 Diesel GL 54 PS 1982-1986, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/sunny/b11/259466/'),
('Nissan', 'Cherry', 'N12', '1', '1.3 60', None, 745, 'ADAC Herstellerangabe, Cherry 1.3 GL 60 PS 3 portes 1982-1986, boite manuelle, Leergewicht (EU) : 745 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/cherry/n12/259548/'),
('Nissan', 'Cherry', 'N12', '1', '1.5 75', None, 795, 'ADAC Herstellerangabe, Cherry 1.5 Special 75 PS 3 portes 1983-1984, boite manuelle, Leergewicht (EU) : 795 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/cherry/n12/259549/'),
('Nissan', 'Cherry', 'N12', '1', '1.7 D 54', None, 900, 'ADAC Herstellerangabe, Cherry 1.7 Diesel 54 PS 5 portes 1985-1986, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/cherry/n12/259550/'),
('Nissan', 'Patrol', 'Y60', '1', '2.8 TD 115', None, 1835, 'ADAC Herstellerangabe, Patrol GR 2.8 TD 115 PS 3 portes 1988-1995, boite manuelle, Leergewicht (EU) : 1835 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/patrol/y60a-k260-w260/286295/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l641"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 689 (1er janv. 2027) : Fin du rattrapage des ecarts de puissance infimes : Ford, Isuzu, SsangYong, Opel, Alpina, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford', 'Escort', 'Mk1', '1', '1.1 50', None, 825, 'ADAC Herstellerangabe, Escort 1.1 2 portes 48 PS (ecart de puissance accepte) 1970-1974, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/i/285193/'),
('Ford', 'Escort', 'Mk2', '1', '1.3 60', None, 905, 'ADAC Herstellerangabe, Escort 1.3 Automatik 2 portes 60 PS 1979-1980, boite automatique (seule listee), Leergewicht (EU) : 905 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/ii/265930/'),
('Ford', 'Escort', 'Erika', '2', '1.3 63', None, 840, 'ADAC Herstellerangabe, Escort 1.3 C 3 portes 60 PS (ecart de puissance accepte) 1986-1988, boite manuelle, Leergewicht (EU) : 840 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/iv/259864/'),
('Isuzu', 'Trooper', 'UBS', '1', '2.8 TD 95', None, 1730, 'ADAC Herstellerangabe, Trooper 2.8 TD court 3 portes 97 PS (ecart de puissance accepte) 1987-1988, boite manuelle, Leergewicht (EU) : 1730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/isuzu/trooper/1generation-facelift/350981/'),
('SsangYong', 'Musso', 'FJ', '1', '2.9 D 98', None, 1830, 'ADAC Herstellerangabe, Musso 2.9 diesel 100 PS (ecart de puissance accepte) 1996-1998, boite manuelle, Leergewicht (EU) : 1830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ssangyong/musso/3generation/985077/'),
('Opel', 'Omega', 'Omega A', '1', '1.8 90', None, 1252, 'ADAC Herstellerangabe, Omega 1.8 GL 88 PS (ecart de puissance accepte) 1987-1989, boite manuelle, Leergewicht (EU) : 1252 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/omega/a/252935/'),
('Alpina', 'B11', 'E32', '1', 'B11 3.5 250', None, 1600, 'ADAC Herstellerangabe, ALPINA B11 3.5 250 PS 1987, boite manuelle, Leergewicht (EU) : 1600 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b7-b11-b12-7er-reihe/e32/283119/'),
('Alpina', 'B11', 'E32', '1', 'B11 4.0 V8 315', None, 1790, 'ADAC Herstellerangabe, ALPINA B11 4.0 315 PS 1993-1994, boite automatique (seule listee), Leergewicht (EU) : 1790 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b7-b11-b12-7er-reihe/e32/283120/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l689"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

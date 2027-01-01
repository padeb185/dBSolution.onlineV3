LOT="Lot 694 (1er janv. 2027) : Mercedes SL R129, Classe S W126 et W140, Classe G W460, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mercedes-Benz', 'SL', 'R129', '1', '500 SL 326', None, 1800, 'ADAC Herstellerangabe, 500 SL Automatik 326 PS 1989-1992, boite automatique (seule listee), Leergewicht (EU) : 1800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/sl-klasse/129/252432/'),
('Mercedes-Benz', 'SL', 'R129', '1', 'SL 500 320', None, 1800, 'ADAC Herstellerangabe, SL 500 Automatik 320 PS 1993-1995 (500 SL rebaptisee), boite automatique (seule listee), Leergewicht (EU) : 1800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/sl-klasse/129/252438/'),
('Mercedes-Benz', 'SL', 'R129', '2', 'SL 320 231', None, 1850, 'ADAC Herstellerangabe, SL 320 Automatik 231 PS 1995-1998, boite automatique (seule listee), Leergewicht (EU) : 1850 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/sl-klasse/129-facelift/252444/'),
('Mercedes-Benz', 'Classe S', 'W126', '2', '500 SE 252', None, 1620, 'ADAC Herstellerangabe, 500 SE Kat. Automatik 252 PS 1987-1991, boite automatique (seule listee), Leergewicht (EU) : 1620 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/s-klasse/126-facelift/254328/'),
('Mercedes-Benz', 'Classe S', 'W126', '2', '560 SE 272', None, 1800, 'ADAC Herstellerangabe, 560 SE Automatik 272 PS 1986-1987, boite automatique (seule listee), Leergewicht (EU) : 1800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/s-klasse/126-facelift/254326/'),
('Mercedes-Benz', 'Classe S', 'W140', '2', 'S 420 279', None, 1990, 'ADAC Herstellerangabe, S 420 Automatik 279 PS 1994-1998, boite automatique (seule listee), Leergewicht (EU) : 1990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/s-klasse/140-facelift/982525/'),
('Mercedes-Benz', 'Classe G', 'W460', '1', '240 GD 72', None, 1900, 'ADAC Herstellerangabe, 240 GD Station-Wagen court 3 portes 72 PS 1979-1987, boite manuelle, Leergewicht (EU) : 1900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/g-klasse/460/262322/'),
('Mercedes-Benz', 'Classe G', 'W460', '1', '280 GE 150', None, 1945, 'ADAC Herstellerangabe, 280 GE Station-Wagen court 3 portes 150 PS 1979-1991, boite manuelle, Leergewicht (EU) : 1945 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/g-klasse/460/262307/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l694"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

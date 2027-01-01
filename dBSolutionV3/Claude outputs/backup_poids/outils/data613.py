LOT="Lot 613 (1er janv. 2027) : Fiat Uno, Cinquecento, Punto, Tipo, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', 'Uno', '146', '1', '45 0.9 45', None, 700, 'ADAC Herstellerangabe, Uno 45 903 cm3 45 PS 3 portes 1983-1984, boite manuelle, Leergewicht (EU) : 700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/uno/146/253622/'),
('Fiat', 'Uno', '146', '1', '55 1.1 55', None, 730, 'ADAC Herstellerangabe, Uno 55 55 PS 5 portes 1983-1984, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/uno/146/253625/'),
('Fiat', 'Uno', '146', '1', '70 1.3 68', None, 780, 'ADAC Herstellerangabe, Uno 70 Super 68 PS 5 portes 1983-1984, boite manuelle, Leergewicht (EU) : 780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/uno/146/253627/'),
('Fiat', 'Uno', '146', '1', '1.7 D 60', None, 860, 'ADAC Herstellerangabe, Uno 60 D 1698 cm3 60 PS 3 portes 1986-1989, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/uno/146/253638/'),
('Fiat', 'Uno', '146', '2', '1.0 Fire 45', None, 785, 'ADAC Herstellerangabe, Uno 45 i.e. Kat. 999 cm3 45 PS 3 portes 1989-1993, boite manuelle, Leergewicht (EU) : 785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/uno/146-facelift/253647/'),
('Fiat', 'Cinquecento', '170', '1', '0.9 41', None, 710, 'ADAC Herstellerangabe, Cinquecento 0.9 i.e. 40 PS 1993-1995, boite manuelle, Leergewicht (EU) : 710 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/cinquecento/170/253574/'),
('Fiat', 'Cinquecento', '170', '1', 'Sporting 1.1 54', None, 735, 'ADAC Herstellerangabe, Cinquecento 1.1 Sporting 55 PS 1994-1998, boite manuelle, Leergewicht (EU) : 735 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/cinquecento/170/983175/'),
('Fiat', 'Punto', '176', '1', '55 1.1 54', None, 842, 'ADAC Herstellerangabe, Punto 55 S 55 PS 3 portes 1993-1999, boite manuelle, Leergewicht (EU) : 842 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/176/985058/'),
('Fiat', 'Punto', '176', '1', '60 1.2 60', None, 867, 'ADAC Herstellerangabe, Punto 60 SX 60 PS 3 portes 1995-1999, boite manuelle, Leergewicht (EU) : 867 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/176/985061/'),
('Fiat', 'Punto', '176', '1', '75 1.2 73', None, 872, 'ADAC Herstellerangabe, Punto 75 S 73 PS 3 portes 1993-1995, boite manuelle, Leergewicht (EU) : 872 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/176/253611/'),
('Fiat', 'Punto', '176', '1', 'GT 1.4 Turbo 133', None, 976, 'ADAC Herstellerangabe, Punto GT 133 PS 3 portes 1993-1997, boite manuelle, Leergewicht (EU) : 976 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/176/253608/'),
('Fiat', 'Punto', '176', '1', '1.7 TD 70', None, 992, 'ADAC Herstellerangabe, Punto TD 70 S 70 PS 3 portes 1993-1997, boite manuelle, Leergewicht (EU) : 992 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/punto/176/253616/'),
('Fiat', 'Tipo', '160', '1', '1.4 i.e. 72', None, 990, 'ADAC Herstellerangabe, Tipo 1.4 1372 cm3 71 PS 5 portes 1988-1990, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/tipo/160/253671/'),
('Fiat', 'Tipo', '160', '1', '1.6 i.e. 90', None, 1100, 'ADAC Herstellerangabe, Tipo 1.6 i.e. 90 PS 5 portes 1988-1990, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/tipo/160/253683/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l613"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

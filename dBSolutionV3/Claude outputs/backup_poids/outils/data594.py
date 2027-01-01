LOT="Lot 594 (1er janv. 2027) : BMW Series 6, 7, 8 et 02, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('BMW', 'Série 7', 'E32', '1', '750i 300', None, 1800, 'ADAC Herstellerangabe, 750i Automatic 300 PS 1987-1994, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/7er-reihe/e32/940031/'),
('BMW', 'Série 6', 'E24', '1', 'M635CSi 286', None, 1500, 'ADAC Herstellerangabe, M635 CSi 286 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1500 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24-facelift/254436/'),
('BMW M', 'M635CSi', 'E24', '1', 'M635CSi 286', None, 1500, 'ADAC Herstellerangabe, M635 CSi 286 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1500 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24-facelift/254436/'),
('BMW', 'Série 6', 'E24', '1', '635CSi 218', None, 1430, 'ADAC Herstellerangabe, 635 CSi 218 PS 1982-1987, boite manuelle, Leergewicht (EU) : 1430 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24-facelift/254437/'),
('BMW', 'Série 6', 'E24', '1', '628CSi 184', None, 1410, 'ADAC Herstellerangabe, 628 CSi 184 PS 1982-1987, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24-facelift/254435/'),
('BMW', 'Série 8', 'E31', '1', '850i 300', None, 1865, 'ADAC Herstellerangabe, 850i (fiche nommee 850Ci) 300 PS 6 vitesses 1989-1994, boite manuelle, Leergewicht (EU) : 1865 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/8er-reihe/e31/252424/'),
('BMW', 'Série 8', 'E31', '1', '840Ci 286', None, 1855, 'ADAC Herstellerangabe, 840Ci 286 PS 6 vitesses 1993-1996, boite manuelle, Leergewicht (EU) : 1855 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/8er-reihe/e31/291881/'),
('BMW', 'Série 8', 'E31', '1', '850CSi 380', None, 1940, 'ADAC Herstellerangabe, 850CSi 380 PS 1992-1996, boite manuelle, Leergewicht (EU) : 1940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/8er-reihe/e31/252423/'),
('BMW', 'Série 8', 'E31', '1', '850Ci 326', None, 1955, 'ADAC Herstellerangabe, 850Ci Automatic 326 PS 1994-1999, boite automatique (seule version listee par ADAC), Leergewicht (EU) : 1955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/8er-reihe/e31/982242/'),
('BMW', '02', '114', '1', '1802 1.8 90', None, 970, 'ADAC Herstellerangabe, 1802 90 PS 1971-1973, boite manuelle, Leergewicht (EU) : 970 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/02er-reihe/114-114c-e6-e10/264934/'),
('BMW', '02', '114', '1', '2002 2.0 100', None, 940, 'ADAC Herstellerangabe, 2002 100 PS 1968-1973, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/02er-reihe/114-114c-e6-e10/264931/'),
('BMW', '02', '114', '1', '2002 ti 2.0 120', None, 940, 'ADAC Herstellerangabe, 2002 ti 120 PS 1968-1972, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/02er-reihe/114-114c-e6-e10/264937/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l594"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 572 (1er janv. 2027) : Opel Kadett B, C, D, E, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Kadett', 'Kadett B', '1', '1.1 45', None, 745, 'ADAC Herstellerangabe, Kadett 1.1 1965, 45 PS, 2 portes, boite manuelle, Leergewicht (EU) : 745 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/b/345436/'),
('Opel', 'Kadett', 'Kadett B', '1', '1.1 S 55', None, 745, 'ADAC Herstellerangabe, Kadett 1.1 S 1965, 55 PS, 2 portes, boite manuelle, Leergewicht (EU) : 745 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/b/345448/'),
('Opel', 'Kadett', 'Kadett C', '1', '1.0 40', None, 770, 'ADAC Herstellerangabe, Kadett 1.0 N 1973, 40 PS, 2 portes, boite manuelle, Leergewicht (EU) : 770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/c/265543/'),
('Opel', 'Kadett', 'Kadett C', '1', '1.2 52', None, 770, 'ADAC Herstellerangabe, Kadett 1.2 N 1973, 52 PS, 2 portes, boite manuelle, Leergewicht (EU) : 770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/c/265555/'),
('Opel', 'Kadett', 'Kadett C', '1', '1.2 S 60', None, 800, 'ADAC Herstellerangabe, Kadett 1.2 S 1973, 60 PS, 2 portes, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/c/265547/'),
('Opel', 'Kadett', 'Kadett D', '1', '1.2 53', None, 814, 'ADAC Herstellerangabe, Kadett 1.2 N 1979, 53 PS, 2 portes, boite manuelle, Leergewicht (EU) : 814 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/d/260344/'),
('Opel', 'Kadett', 'Kadett D', '1', '1.3 75', None, 828, 'ADAC Herstellerangabe, Kadett 1.3 S 1979, 75 PS, 2 portes, boite manuelle, Leergewicht (EU) : 828 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/d/260347/'),
('Opel', 'Kadett', 'Kadett D', '1', '1.6 D 54', None, 900, 'ADAC Herstellerangabe, Kadett 1.6 Diesel 1982, 54 PS, 2 portes, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/d/260349/'),
('Opel', 'Kadett', 'Kadett E', '1', '1.2 55', None, 814, 'ADAC Herstellerangabe, Kadett 1.2 LS 1984, 54 PS, 3 portes, boite manuelle, Leergewicht (EU) : 814 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/e/256211/'),
('Opel', 'Kadett', 'Kadett E', '1', '1.3 75', None, 828, 'ADAC Herstellerangabe, Kadett 1.3 LS 1984, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 828 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/e/256214/'),
('Opel', 'Kadett', 'Kadett E', '1', '1.6 75', None, 875, 'ADAC Herstellerangabe, Kadett 1.6i LS 1986, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 875 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/e/256257/'),
('Opel', 'Kadett', 'Kadett E', '1', '1.7 D 57', None, 900, 'ADAC Herstellerangabe, Kadett 1.7 Diesel LS 1989, 57 PS, 3 portes, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kadett/e-facelift/256025/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l572"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 619 (1er janv. 2027) : Fiat 124 Spider, VW Type 3, Santana, Iltis, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', '124 Sport Spider', '124 AS', '1', '1.8 118', None, 960, 'ADAC Herstellerangabe, 124 Sport Spider 1800 118 PS 1973-1975, boite manuelle, Leergewicht (EU) : 960 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/124-spider/bs-cs-facelift/265240/'),
('Fiat', '124 Sport Spider', '124 AS', '1', '2.0 105', None, 1039, 'ADAC Herstellerangabe, Spider 2000 105 PS 1978-1982, boite manuelle, Leergewicht (EU) : 1039 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/124-spider/cs-facelift-2/265239/'),
('Volkswagen', 'Type 3', 'Type 3', '1', '1600 1.6 54', None, 920, 'ADAC Herstellerangabe, 1600 TL 54 PS 2 portes 1965-1969, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/1500-1600/typ-3/282385/'),
('Volkswagen', 'Santana', 'B2', '1', '1.6 75', None, 955, 'ADAC Herstellerangabe, Santana 1.6 CX 75 PS 1983-1984, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/santana/b2/254112/'),
('Volkswagen', 'Santana', 'B2', '1', '1.9 5 cylindres 115', None, 1050, 'ADAC Herstellerangabe, Santana 1.9 CL 115 PS 1981-1982, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/santana/b2/254103/'),
('Volkswagen', 'Iltis', '183', '1', '1.7 75', None, 1340, 'ADAC Herstellerangabe, Iltis 1.7 75 PS 1978-1982, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/iltis/typ-183/263003/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l619"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

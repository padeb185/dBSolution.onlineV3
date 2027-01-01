LOT="Lot 693 (1er janv. 2027) : Mercedes 1951-1976, ADAC (meme base que les archives du constructeur), sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mercedes-Benz', '/8', 'W115', '2', '200 94', None, 1330, 'ADAC Herstellerangabe, 200 95 PS (ecart de puissance accepte) 1973-1976, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-114-115/1generation-facelift/265358/'),
('Mercedes-Benz', '/8', 'W115', '2', '200 D 55', None, 1365, 'ADAC Herstellerangabe, 200 D 55 PS 1973-1976, boite manuelle, Leergewicht (EU) : 1365 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-114-115/1generation-facelift/265354/'),
('Mercedes-Benz', '/8', 'W115', '2', '250 129', None, 1395, 'ADAC Herstellerangabe, 250 (2.8) 130 PS (ecart de puissance accepte) 1973-1976, boite manuelle, Leergewicht (EU) : 1395 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-114-115/1generation-facelift/265361/'),
('Mercedes-Benz', '/8', 'W115', '1', '250 130', None, 1360, 'ADAC Herstellerangabe, 250 130 PS 1967-1973, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-114-115/1generation/265370/'),
('Mercedes-Benz', '/8', 'W115', '1', '280 E 185', None, 1455, 'ADAC Herstellerangabe, 280 E 185 PS 1972-1973, boite manuelle, Leergewicht (EU) : 1455 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-114-115/1generation/265372/'),
('Mercedes-Benz', 'Ponton', 'W120', '1', '180 b 68', None, 1165, 'ADAC Herstellerangabe, 180 b 68 PS 1959-1961, boite manuelle, Leergewicht (EU) : 1165 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-120-121/1generation-facelift/282589/'),
('Mercedes-Benz', 'Ponton', 'W120', '1', '190 D 50', None, 1210, 'ADAC Herstellerangabe, 190 Db 50 PS 1959-1961, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-120-121/1generation-facelift/282594/'),
('Mercedes-Benz', 'Ponton', 'W180', '1', '220 a 85', None, 1280, 'ADAC Herstellerangabe, 220 a 85 PS 1954-1956, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-105-128-180/1generation/282595/'),
('Mercedes-Benz', 'Heckflosse', 'W110', '1', '200 95', None, 1275, 'ADAC Herstellerangabe, 200 95 PS 1965-1968, boite manuelle, Leergewicht (EU) : 1275 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-110/1generation/282506/'),
('Mercedes-Benz', 'Classe S', 'W108', '1', '250 S 130', None, 1440, 'ADAC Herstellerangabe, 250 S 130 PS 1965-1969, boite manuelle, Leergewicht (EU) : 1440 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-108-109/1generation/282518/'),
('Mercedes-Benz', '220', 'W187', '1', '2.2 L6 80', None, 1325, 'ADAC Herstellerangabe, 220 80 PS 1951-1954, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-187/1generation/345684/'),
('Mercedes-Benz', '300 Adenauer', 'W186 / W189', '1', '3.0 L6 115', None, 1770, 'ADAC Herstellerangabe, 300 115 PS 1951-1954, boite manuelle, Leergewicht (EU) : 1770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/w-186-189/1generation/345703/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l693"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

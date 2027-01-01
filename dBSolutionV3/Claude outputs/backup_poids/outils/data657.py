LOT="Lot 657 (1er janv. 2027) : Talbot Sunbeam, Simca 1000, 1100, 1200 S, 1307, Isuzu Trooper, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Talbot', 'Sunbeam', 'Sunbeam', '1', 'Ti 1.6 100', None, 900, 'ADAC Herstellerangabe, Sunbeam 1.6 TI 100 PS 1979-1981, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/talbot/sunbeam/1generation/266866/'),
('Simca', '1000', '1000', '1', '0.9 40', None, 730, 'ADAC Herstellerangabe, 1000 944 cm3 40 PS 1968-1969, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1000/1generation/351214/'),
('Simca', '1100', '1100', '1', '1.1 50', None, 930, 'ADAC Herstellerangabe, 1100 GLX 50 PS 3 portes 1975-1977, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1100/1generation/351247/'),
('Simca', '1100', '1100', '1', '1.1 60', None, 930, 'ADAC Herstellerangabe, 1100 LS 60 PS 3 portes 1969-1975, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1100/1generation/351236/'),
('Simca', '1100', '1100', '1', 'Ti 1.3 82', None, 950, 'ADAC Herstellerangabe, 1100 TI 82 PS 5 portes 1973-1978, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1100/1generation/351246/'),
('Simca', '1200 S', '1200 S', '1', '1.2 80', None, 890, 'ADAC Herstellerangabe, 1200 S Coupe 80 PS 1967-1968, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1200-s-coupe/1generation/351228/'),
('Simca', '1200 S', '1200 S', '1', '1.2 85', None, 890, 'ADAC Herstellerangabe, 1200 S Coupe 86 PS 1968-1971, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1200-s-coupe/1generation/351226/'),
('Simca', '1307', '1307 / 1308', '1', '1307 1.3 68', None, 1040, 'ADAC Herstellerangabe, 1307 1.3 GLS 68 PS 1975-1979, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1307-1308-1309/1generation/351199/'),
('Simca', '1307', '1307 / 1308', '1', '1307 S 1.3 82', None, 1070, 'ADAC Herstellerangabe, 1307 1.3 S 82 PS 1975-1978, boite manuelle, Leergewicht (EU) : 1070 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1307-1308-1309/1generation/351202/'),
('Simca', '1307', '1307 / 1308', '1', '1308 1.4 85', None, 1075, 'ADAC Herstellerangabe, 1308 GT (1442 cm3) 85 PS 1975-1978, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1307-1308-1309/1generation/351203/'),
('Simca', '1307', '1307 / 1308', '1', '1309 1.6 88', None, 1085, 'ADAC Herstellerangabe, 1309 1.6 SX Automatik 88 PS 1978-1979, boite automatique, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/simca/1307-1308-1309/1generation/351201/'),
('Isuzu', 'Trooper', 'UBS', '1', '2.6 115', None, 1630, 'ADAC Herstellerangabe, Trooper 2.6 DLX court 115 PS 3 portes 1988-1991, boite manuelle, Leergewicht (EU) : 1630 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/isuzu/trooper/1generation-facelift/350964/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l657"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

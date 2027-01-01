LOT="Lot 647 (1er janv. 2027) : Honda Accord, Civic, Prelude anciennes, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Honda', 'Accord', 'SY', '1', '1.6 80', None, 930, 'ADAC Herstellerangabe, Accord 1.6 80 PS 3 portes 1981-1983, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/2generation/258589/'),
('Honda', 'Accord', 'SY', '1', '1.8 102', None, 980, 'ADAC Herstellerangabe, Accord 1.8 EX 101 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/2generation/258588/'),
('Honda', 'Accord', 'SJ', '1', '1.6 80', None, 890, 'ADAC Herstellerangabe, Accord 1600 80 PS 3 portes 1976-1979, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/1generation/291847/'),
('Honda', 'Civic', 'AG', '1', '1.3 71', None, 793, 'ADAC Herstellerangabe, Civic 1.3 L 71 PS 3 portes 1983-1987, boite manuelle, Leergewicht (EU) : 793 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/3generation/258535/'),
('Honda', 'Civic', 'AG', '1', '1.5 85', None, 825, 'ADAC Herstellerangabe, Civic 1.5 S 86 PS 3 portes 1983-1987, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/3generation/258536/'),
('Honda', 'Civic', 'SR', '1', '1.3 60', None, 750, 'ADAC Herstellerangabe, Civic 1.3 SL 60 PS 3 portes 1979-1983, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/2generation/258532/'),
('Honda', 'Civic', 'SR', '1', '1.5 70', None, 780, 'ADAC Herstellerangabe, Civic 1.5 SL 69 PS 3 portes 1979-1983, boite manuelle, Leergewicht (EU) : 780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/2generation/258530/'),
('Honda', 'Prelude', 'AB', '1', '1.8 105', None, 975, 'ADAC Herstellerangabe, Prelude 1.8 EX 105 PS 1983-1987, boite manuelle, Leergewicht (EU) : 975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/prelude/2generation/258629/'),
('Honda', 'Prelude', 'AB', '1', '2.0i 16V 137', None, 1040, 'ADAC Herstellerangabe, Prelude 2.0i-16 EX 137 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/prelude/2generation/258630/'),
('Honda', 'Prelude', 'SN', '1', '1.6 80', None, 920, 'ADAC Herstellerangabe, Prelude 1.6 80 PS 1979-1983, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/prelude/1generation/258626/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l647"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

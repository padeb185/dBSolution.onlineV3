LOT="Lot 654 (1er janv. 2027) : Hyundai Accent, Pony, Lantra, Daewoo Espero, Nexia, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Hyundai', 'Accent', 'X3', '1', '1.3 75', None, 1026, 'ADAC Herstellerangabe, Accent 1.3 LS 75 PS 3 portes 1995-1999, boite manuelle, Leergewicht (EU) : 1026 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/accent/1generation/986141/'),
('Hyundai', 'Pony', 'X2', '1', '1.5 72', None, 945, 'ADAC Herstellerangabe, Pony 1.5 LS 72 PS 3 portes 1991-1994, boite manuelle, Leergewicht (EU) : 945 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/pony/1generation/260928/'),
('Hyundai', 'Lantra', 'J1', '1', '1.6 114', None, 1130, 'ADAC Herstellerangabe, Lantra 1.6i 16V GLS 114 PS 1991-1993, boite manuelle, Leergewicht (EU) : 1130 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/lantra/1generation/260914/'),
('Hyundai', 'Lantra', 'J1', '1', '1.8 126', None, 1155, 'ADAC Herstellerangabe, Lantra 1.8i 16V GT 126 PS 1992-1993, boite manuelle, Leergewicht (EU) : 1155 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/lantra/1generation/260916/'),
('Hyundai', 'Lantra', 'J2', '1', '1.8 128', None, 1242, 'ADAC Herstellerangabe, Lantra 1.8 GT 128 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1242 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hyundai/lantra/2generation/276771/'),
('Daewoo', 'Espero', 'KLEJ', '1', '2.0 105', None, 1195, 'ADAC Herstellerangabe, Espero 2.0 CD 105 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1195 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daewoo/espero/1generation/285578/'),
('Daewoo', 'Nexia', 'KLETN', '1', '1.5 75', None, 915, 'ADAC Herstellerangabe, Nexia 1.5 Junior 75 PS 3 portes 1996-1997, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daewoo/nexia/1generation/285570/'),
('Daewoo', 'Nexia', 'KLETN', '1', '1.5 16V 90', None, 1068, 'ADAC Herstellerangabe, Nexia 1.5 16V GTX Royal 90 PS 3 portes 1996, boite manuelle, Leergewicht (EU) : 1068 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/daewoo/nexia/1generation/285569/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l654"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

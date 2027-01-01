LOT="Lot 633 (1er janv. 2027) : Porsche 911, 928, Boxster, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Porsche', '911', '964', '1', 'Carrera 2 250', None, 1370, 'ADAC Herstellerangabe, 911 Carrera 2 Coupe 250 PS 1989-1993, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/964/253502/'),
('Porsche', '911', '964', '1', 'Carrera RS 3.8 300', None, 1249, 'ADAC Herstellerangabe, 911 Carrera RS Coupe 3.8 300 PS 1993, boite manuelle, Leergewicht (EU) : 1249 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/964/253503/'),
('Porsche', '911', 'G', '2', '911 SC 188', None, 1160, 'ADAC Herstellerangabe, 911 SC Coupe 188 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/930-g-serie-facelift/265773/'),
('Porsche', '911', '901', '1', '911 2.0 130', None, 1080, 'ADAC Herstellerangabe, 911 Coupe 2.0 130 PS 1964-1968, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/urmodell/282149/'),
('Porsche', '911', '901', '1', '911 L 2.0 130', None, 1080, 'ADAC Herstellerangabe, 911 Coupe 2.0 L 130 PS 1968, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/urmodell/282152/'),
('Porsche', '928', '928', '1', '928 GT 330', None, 1655, 'ADAC Herstellerangabe, 928 GT Kat. 330 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1655 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/928/1generation-facelift/253450/'),
('Porsche', '928', '928', '1', '928 GTS 350', None, 1695, 'ADAC Herstellerangabe, 928 GTS 350 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1695 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/928/1generation-facelift-2/253445/'),
('Porsche', 'Boxster', '986', '1', 'Boxster 204', None, 1250, 'ADAC Herstellerangabe, Boxster 2.5 204 PS 1996-1999, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/boxster/986/984146/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l633"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

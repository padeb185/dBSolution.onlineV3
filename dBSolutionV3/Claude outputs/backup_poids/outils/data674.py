LOT="Lot 674 (1er janv. 2027) : Alpine A310 V6, Lamborghini, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alpine', 'A310', 'A310', '2', 'A310 V6 150', None, 1040, 'ADAC Herstellerangabe, A310 V6 150 PS 1976-1985, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpine/renault-alpine-a310-v6/1generation-facelift/267603/'),
('Lamborghini', 'Espada', 'Espada', '1', 'Series II 3.9 V12 350', None, 1695, 'ADAC Herstellerangabe, Espada S2 350 PS 1970-1972, boite manuelle, Leergewicht (EU) : 1695 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/espada/1generation/266480/'),
('Lamborghini', 'Urraco', 'Urraco', '1', 'P250 2.5 V8 220', None, 1270, 'ADAC Herstellerangabe, Urraco P250 220 PS 1973-1976, boite manuelle, Leergewicht (EU) : 1270 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/urraco/1generation/284039/'),
('Lamborghini', 'Islero', 'Islero', '1', '3.9 V12 320', None, 1380, 'ADAC Herstellerangabe, Islero 400 GT 320 PS 1968-1970, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/islero/1generation/284043/'),
('Lamborghini', 'Jarama', 'Jarama', '1', 'GT 3.9 V12 350', None, 1540, 'ADAC Herstellerangabe, Jarama 400 GT 350 PS 1970-1972, boite manuelle, Leergewicht (EU) : 1540 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/jarama/1generation/284041/'),
('Lamborghini', 'LM002', 'LM002', '1', '5.2 V12 450', None, 2950, 'ADAC Herstellerangabe, LM002 450 PS 1986-1993, boite manuelle, Leergewicht (EU) : 2950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/lm002/1generation/284018/'),
('Lamborghini', 'Diablo', 'Diablo', '1', '5.7 V12 492', None, 1576, 'ADAC Herstellerangabe, Diablo 5.7 V12 492 PS 1990-1998 (probablement poids a sec), boite manuelle, Leergewicht (EU) : 1576 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/diablo/1generation/981180/'),
('Lamborghini', 'Diablo', 'Diablo', '1', 'VT 5.7 V12 492', None, 1625, 'ADAC Herstellerangabe, Diablo 5.7 V12 VT 492 PS 1993-1999 (probablement poids a sec), boite manuelle, Leergewicht (EU) : 1625 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/diablo/1generation/983897/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l674"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

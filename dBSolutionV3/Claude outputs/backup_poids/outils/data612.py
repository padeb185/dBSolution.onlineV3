LOT="Lot 612 (1er janv. 2027) : Citroen DS, LNA, Ami, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Citroën', 'DS', 'DS', '1', 'ID19 1.9 66', None, 1150, 'ADAC Herstellerangabe, ID 19 Luxus 66 PS 1957-1963, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ds/1generation/350647/'),
('Citroën', 'DS', 'DS', '1', 'DS19 1.9 75', None, 1170, 'ADAC Herstellerangabe, DS 19 75 PS 1955-1963, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ds/1generation/350645/'),
('Citroën', 'LNA', 'LN', '1', '602 32', None, 705, 'ADAC Herstellerangabe, LN 602 cm3 32 PS 1976-1978, boite manuelle, Leergewicht (EU) : 705 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ln/1generation/267398/'),
('Citroën', 'LNA', 'LN', '1', '652 36', None, 710, 'ADAC Herstellerangabe, LN 652 cm3 36 PS 1978-1981, boite manuelle, Leergewicht (EU) : 710 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ln/1generation-facelift/262518/'),
('Citroën', 'LNA', 'LN', '1', '1.1 50', None, 750, 'ADAC Herstellerangabe, LN 11 E 50 PS 1982-1985, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ln/1generation-facelift/262520/'),
('Citroën', 'Ami', 'AM6', '1', '602 25', None, 630, 'ADAC Herstellerangabe, Ami 6 25 PS 1963-1968, boite manuelle, Leergewicht (EU) : 630 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ami-6/1generation/350113/'),
('Citroën', 'Ami', 'AM8', '1', '602 32', None, 730, 'ADAC Herstellerangabe, Ami 8 32 PS 1969-1973, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/ami-8-super/1generation/350111/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l612"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

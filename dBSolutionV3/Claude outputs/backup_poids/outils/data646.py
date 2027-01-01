LOT="Lot 646 (1er janv. 2027) : Honda CRX, NSX, Accord, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Honda', 'CRX', 'EF', '1', '1.6 i 16V 125', None, 909, 'ADAC Herstellerangabe, CRX 1.6i-16 Kat. 125 PS 1989-1991, boite manuelle, Leergewicht (EU) : 909 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/crx/2generation/258583/'),
('Honda', 'CRX', 'EF', '1', '1.6 VTEC 150', None, 1010, 'ADAC Herstellerangabe, CRX 1.6i-16 VT Kat. 150 PS 1990-1991, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/crx/2generation/258585/'),
('Honda', 'CRX', 'AS', '1', '1.5 100', None, 825, 'ADAC Herstellerangabe, CRX 1.5 101 PS 1983-1986, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/crx/1generation/258581/'),
('Honda', 'CRX', 'AS', '1', '1.6 16V 125', None, 881, 'ADAC Herstellerangabe, CRX 1.6i-16 125 PS 1986-1987, boite manuelle, Leergewicht (EU) : 881 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/crx/1generation/258582/'),
('Honda', 'NSX', 'NA1', '1', '3.0 V6 274', None, 1370, 'ADAC Herstellerangabe, NSX 3.0 24V 274 PS 1990-1997, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/nsx/1generation/324010/'),
('Honda', 'Accord', 'CE', '1', '1.8 115', None, 1320, 'ADAC Herstellerangabe, Accord 1.8i 115 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/5generation-facelift/984087/'),
('Honda', 'Accord', 'CE', '1', '2.2 VTEC 150', None, 1375, 'ADAC Herstellerangabe, Accord 2.2i 150 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1375 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/5generation-facelift/984091/'),
('Honda', 'Accord', 'CE', '1', '2.0 TDi 105', None, 1405, 'ADAC Herstellerangabe, Accord 2.0 TD 105 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1405 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/5generation-facelift/984092/'),
('Honda', 'Accord', 'CA', '1', '2.0 106', None, 1024, 'ADAC Herstellerangabe, Accord 2.0 EX 106 PS 1985-1989, boite manuelle, Leergewicht (EU) : 1024 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/3generation/258598/'),
('Honda', 'Accord', 'CA', '1', '2.0i 16V 137', None, 1146, 'ADAC Herstellerangabe, Accord 2.0i-16 EX 137 PS 1987, boite manuelle, Leergewicht (EU) : 1146 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/3generation/258601/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l646"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

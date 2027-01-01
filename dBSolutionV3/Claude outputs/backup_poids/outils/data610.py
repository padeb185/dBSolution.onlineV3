LOT="Lot 610 (1er janv. 2027) : Citroen XM, CX, GSA, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Citroën', 'XM', 'Y', '1', '3.0 V6 24v 200', None, 1450, 'ADAC Herstellerangabe, XM V6 24V Pallas 200 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1450 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xm/1generation/254536/'),
('Citroën', 'XM', 'Y', '1', '2.1 TD 110', None, 1423, 'ADAC Herstellerangabe, XM Turbo D 12 Tecnic 109 PS 1990-1993, boite manuelle, Leergewicht (EU) : 1423 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/xm/1generation/254534/'),
('Citroën', 'CX', 'MA', '1', '2.4 115', None, 1315, 'ADAC Herstellerangabe, CX 2400 Super 115 PS 1976-1979, boite manuelle, Leergewicht (EU) : 1315 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation/267456/'),
('Citroën', 'CX', 'MA', '1', '2.2 D 66', None, 1340, 'ADAC Herstellerangabe, CX 2200 D 67 PS 1974-1978, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation/267466/'),
('Citroën', 'CX', 'MA', '1', '2.5 D 75', None, 1370, 'ADAC Herstellerangabe, CX 2500 D Confort 75 PS 1978-1980, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation/267447/'),
('Citroën', 'CX', 'MA', '1', '2.5 TD 95', None, 1405, 'ADAC Herstellerangabe, CX 25 D Turbo RD 95 PS 1983-1985, boite manuelle, Leergewicht (EU) : 1405 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation/267413/'),
('Citroën', 'CX', 'MA', '2', '2.0 106', None, 1235, 'ADAC Herstellerangabe, CX 20 RE 106 PS 1985-1986, boite manuelle, Leergewicht (EU) : 1235 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation-facelift/262671/'),
('Citroën', 'CX', 'MA', '2', '2.5 D 75', None, 1370, 'ADAC Herstellerangabe, CX 25 D RD 74 PS 1985-1989, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation-facelift/262679/'),
('Citroën', 'CX', 'MA', '2', '2.5 TD 95', None, 1405, 'ADAC Herstellerangabe, CX 25 D Turbo RD 95 PS 1985-1987, boite manuelle, Leergewicht (EU) : 1405 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation-facelift/262672/'),
('Citroën', 'CX', 'MA', '2', 'GTi Turbo 2.5 168', None, 1370, 'ADAC Herstellerangabe, CX 25 Turbo GTI 2 167 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/cx/1generation-facelift/262680/'),
('Citroën', 'GS', 'G', '2', '1.2 65', None, 955, 'ADAC Herstellerangabe, GSA Special 1229 cm3 65 PS 1981-1985, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/gs-gsa/1generation-facelift/266938/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l610"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

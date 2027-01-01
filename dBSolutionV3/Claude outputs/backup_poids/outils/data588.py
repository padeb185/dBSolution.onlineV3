LOT="Lot 588 (1er janv. 2027) : Audi 90 B2, Coupe B2 et B3, 50, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '90', 'B2', '1', '2.2 136', None, 1060, 'ADAC Herstellerangabe, Audi 90 2.2 136 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/90/b2/254048/'),
('Audi', 'Coupé', '8B', '1', '2.0 115', None, 1190, 'ADAC Herstellerangabe, Coupe 2.0 115 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b3-facelift/962443/'),
('Audi', 'Coupé', '8B', '1', '2.6 V6 150', None, 1305, 'ADAC Herstellerangabe, Coupe 2.6 E 150 PS 1992-1995, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b3-facelift/962236/'),
('Audi', 'Coupé', '8B', '1', '2.8 V6 174', None, 1305, 'ADAC Herstellerangabe, Coupe 2.8 E 174 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b3-facelift/951837/'),
('Audi', 'Coupé', 'B2', '1', '1.8 90', None, 950, 'ADAC Herstellerangabe, Coupe 1.8 GL 90 PS 1981-1984, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b2/262403/'),
('Audi', 'Coupé', 'B2', '1', '1.9 115', None, 1020, 'ADAC Herstellerangabe, Coupe 1.9 5S GT 115 PS 1983-1984, boite manuelle, Leergewicht (EU) : 1020 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b2/253754/'),
('Audi', 'Coupé', 'B2', '1', '2.0 115', None, 1050, 'ADAC Herstellerangabe, Coupe 2.0 5E GT 115 PS 1980-1983, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b2/253763/'),
('Audi', 'Coupé', 'B2', '1', 'GT 2.2 136', None, 1060, 'ADAC Herstellerangabe, Coupe 2.2 GT 136 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/coupe/b2-facelift/253758/'),
('Audi', '50', '86', '1', '1.1 50', None, 685, 'ADAC Herstellerangabe, Audi 50 1.1 LS 50 PS 1974-1978, boite manuelle, Leergewicht (EU) : 685 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/50/86/262997/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l588"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 639 (1er janv. 2027) : Toyota Carina, Celica, Camry, Paseo, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Toyota', 'Carina E', 'T190', '1', '1.6 XLi 107', None, 1130, 'ADAC Herstellerangabe, Carina Liftback 1.6 XLi 107 PS 1992-1995, boite manuelle, Leergewicht (EU) : 1130 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/carina/t19/951998/'),
('Toyota', 'Carina E', 'T190', '1', '2.0 GLi 133', None, 1278, 'ADAC Herstellerangabe, Carina Liftback 2.0 133 PS 1995-1996, boite manuelle, Leergewicht (EU) : 1278 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/carina/t19/962000/'),
('Toyota', 'Carina E', 'T190', '1', '2.0 TD 83', None, 1308, 'ADAC Herstellerangabe, Carina Liftback 2.0 TD 83 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1308 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/carina/t19-facelift/974096/'),
('Toyota', 'Celica', 'A60', '1', '1.6 86', None, 1035, 'ADAC Herstellerangabe, Celica Coupe 1600 ST 86 PS 1982-1983, boite manuelle, Leergewicht (EU) : 1035 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/celica/ta6/258865/'),
('Toyota', 'Camry', 'V10', '1', '1.8 90', None, 1045, 'ADAC Herstellerangabe, Camry Liftback 1.8 DX 90 PS 1983-1985, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/camry/v10/258881/'),
('Toyota', 'Camry', 'V20', '1', '2.0 121', None, 1205, 'ADAC Herstellerangabe, Camry 2.0 16V Kat. GLi 121 PS 1987-1991, boite manuelle, Leergewicht (EU) : 1205 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/camry/v20/258891/'),
('Toyota', 'Camry', 'V20', '1', '2.5 V6 160', None, 1300, 'ADAC Herstellerangabe, Camry 2.5 V6 Kat. GXi 160 PS 1988-1991, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/camry/v20/258888/'),
('Toyota', 'Paseo', 'L40 / L50', '1', '1.5 90', None, 995, 'ADAC Herstellerangabe, Paseo Coupe 1.5 90 PS 1996-1999, boite manuelle, Leergewicht (EU) : 995 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/paseo/l5/984027/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l639"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

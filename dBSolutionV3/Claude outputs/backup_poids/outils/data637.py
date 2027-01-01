LOT="Lot 637 (1er janv. 2027) : Rover 800, Toyota Corolla et Supra, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Rover', '800', 'R17', '1', '820 2.0 136', None, 1335, 'ADAC Herstellerangabe, 820i 136 PS 1992-1994, boite manuelle, Leergewicht (EU) : 1335 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/800/rs-facelift/268989/'),
('Rover', '800', 'R17', '1', '827 2.7 V6 169', None, 1410, 'ADAC Herstellerangabe, 827i 169 PS 1992-1996, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/800/rs-facelift/268985/'),
('Rover', '800', 'R17', '1', '825 SD 2.5 118', None, 1425, 'ADAC Herstellerangabe, 825D 118 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1425 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/800/rs-facelift/268987/'),
('Toyota', 'Corolla', 'E110', '1', '1.3 86', None, 1110, 'ADAC Herstellerangabe, Corolla Compact 1.4 (1332 cm3) 86 PS 3 portes 1997-2000, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e11/985106/'),
('Toyota', 'Corolla', 'E110', '1', '1.6 G6 110', None, 1125, 'ADAC Herstellerangabe, Corolla Compact 1.6 G6 110 PS 3 portes 1997-2000, boite manuelle, Leergewicht (EU) : 1125 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e11/985249/'),
('Toyota', 'Corolla', 'E100', '1', '1.3 XLi 75', None, 980, 'ADAC Herstellerangabe, Corolla Compact 1.4 XLi (1332 cm3) 75 PS 3 portes 1995-1997, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e10/973747/'),
('Toyota', 'Corolla', 'E100', '1', '1.6 GLi 114', None, 1045, 'ADAC Herstellerangabe, Corolla Compact 1.6 Si 114 PS 3 portes 1992-1997, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e10/972224/'),
('Toyota', 'Corolla', 'E100', '1', '2.0 D 72', None, 1075, 'ADAC Herstellerangabe, Corolla Compact 2.0 D XL 72 PS 3 portes 1993-1997, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e10/972790/'),
('Toyota', 'Corolla', 'E90', '1', '1.3 75', None, 915, 'ADAC Herstellerangabe, Corolla Compact 1.3 Kat. XLi 75 PS 3 portes 1989-1992, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e9/258828/'),
('Toyota', 'Corolla', 'E90', '1', '1.8 D 64', None, 1000, 'ADAC Herstellerangabe, Corolla Compact 1.8 Diesel XL 64 PS 5 portes 1987-1989, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/corolla/e9/258830/'),
('Toyota', 'Supra', 'A70', '1', '3.0i 204', None, 1665, 'ADAC Herstellerangabe, Supra 3.0 24V 204 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1665 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/supra/a70/253352/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l637"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

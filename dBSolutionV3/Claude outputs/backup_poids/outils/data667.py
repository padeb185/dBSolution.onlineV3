LOT="Lot 667 (1er janv. 2027) : Autobianchi A111, NSU, Triumph TR7 et Spitfire, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Autobianchi', 'A111', 'A111', '1', '1.4 70', None, 930, 'ADAC Herstellerangabe, A111 70 PS 1969-1972, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/autobianchi/a111/1generation/350119/'),
('Triumph', 'TR7', 'TR7', '1', '2.0 105', None, 1015, 'ADAC Herstellerangabe, TR7 Coupe 2.0 106 PS 1975-1980, boite manuelle, Leergewicht (EU) : 1015 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/triumph/tr/tr7/351430/'),
('Triumph', 'Spitfire', 'Spitfire', '1', 'Mk3 1.3 75', None, 748, 'ADAC Herstellerangabe, Spitfire 1.3 75 PS 1967-1970, boite manuelle, Leergewicht (EU) : 748 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/triumph/spitfire/mk-iii-facelift-2/351458/'),
('NSU', 'Prinz 1000', 'Prinz 1000', '1', '1.0 43', None, 650, 'ADAC Herstellerangabe, NSU 1000 43 PS 1964-1967, boite manuelle, Leergewicht (EU) : 650 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/prinz-1000/1generation/283450/'),
('NSU', 'Typ 110', 'Typ 110', '1', '1.1 53', None, 720, 'ADAC Herstellerangabe, Typ 110 53 PS 1965-1967, boite manuelle, Leergewicht (EU) : 720 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/typ-110---1200/1generation/283451/'),
('NSU', 'Wankel Spider', 'Spider', '1', 'Wankel 0.5 50', None, 700, 'ADAC Herstellerangabe, Wankel-Spider 50 PS 1964-1967, boite manuelle, Leergewicht (EU) : 700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/wankel-spider/1generation/283440/'),
('NSU', 'Sport Prinz', 'Sport Prinz', '1', '0.6 30', None, 535, 'ADAC Herstellerangabe, Sport-Prinz 30 PS 1959-1961, boite manuelle, Leergewicht (EU) : 535 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nsu/sport-prinz/1generation/283463/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l667"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

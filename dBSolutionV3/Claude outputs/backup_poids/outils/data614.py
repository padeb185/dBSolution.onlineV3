LOT="Lot 614 (1er janv. 2027) : Fiat Panda, Tempra, Croma, Coupe, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', 'Panda', '141', '1', '45 0.9 45', None, 680, 'ADAC Herstellerangabe, Panda 45 N 45 PS 1980-1981, boite manuelle, Leergewicht (EU) : 680 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/panda/141/298212/'),
('Fiat', 'Panda', '141', '2', '4x4 1100 50', None, 800, 'ADAC Herstellerangabe, Panda 1.1 i.e. Trekking 4x4 50 PS 1992-1995, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/panda/141-facelift-2/253586/'),
('Fiat', 'Tempra', '159', '1', '1.6 i.e. 78', None, 1046, 'ADAC Herstellerangabe, Tempra 1.6 i.e. 78 PS 1990-1992, boite manuelle, Leergewicht (EU) : 1046 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/tempra/159/255086/'),
('Fiat', 'Tempra', '159', '1', '2.0 i.e. 113', None, 1142, 'ADAC Herstellerangabe, Tempra 2.0 i.e. 113 PS 1992-1993, boite manuelle, Leergewicht (EU) : 1142 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/tempra/159/255092/'),
('Fiat', 'Tempra', '159', '1', '1.9 TD 90', None, 1149, 'ADAC Herstellerangabe, Tempra 1.9 T.ds 90 PS 1991-1992, boite manuelle, Leergewicht (EU) : 1149 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/tempra/159/255089/'),
('Fiat', 'Croma', '154', '1', '2.0 i.e. 120', None, 1120, 'ADAC Herstellerangabe, Croma 2000 i.e. Super 120 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/croma/154/260162/'),
('Fiat', 'Croma', '154', '1', '2.0 Turbo i.e. 155', None, 1180, 'ADAC Herstellerangabe, Croma 2000 Turbo i.e. 155 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/croma/154/260163/'),
('Fiat', 'Coupé', '175', '1', '2.0 16V 139', None, 1237, 'ADAC Herstellerangabe, Coupe 2.0 16V 139 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1237 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/coupe/175/963120/'),
('Fiat', 'Coupé', '175', '1', '2.0 16V Turbo 190', None, 1303, 'ADAC Herstellerangabe, Coupe 2.0 16V Turbo 190 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1303 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/coupe/175/962959/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l614"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

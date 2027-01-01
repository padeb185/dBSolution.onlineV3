LOT="Lot 540 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Alpina', 'B8 Gran Coupé', 'G16', '1', 'B8 GT 634', None, 2175, 'CONSTRUCTEUR: ADAC, fiche B8 GT Gran Coupe (634 PS, Herstellerangabe) : 2175 kg EU, conducteur compris ; encycarpedia.com : 2100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b8-b12-8er-reihe/g16-facelift/340191'),
('Alpina', 'XB7', 'G07', '1', 'XB7 631', 5986, 2715, 'kbb.com, carbuzz.com et edmunds.com (XB7 2023) : 5986 lb', 'https://carbuzz.com/cars/bmw/alpina-xb7/2023/specs-and-trims'),
('Alpina', 'Roadster', 'E85', '1', 'Roadster V8 4.8 375', None, 1620, 'ultimatespecs.com 1620 kg et encycarpedia.com 1695 kg (376 hp), soit 75 kg d ecart ; supercars.net : 1635 kg', 'https://www.ultimatespecs.com/car-specs/Alpina/123688/Alpina-Z8-Roadster-V8-Limited-Edition.html'),
('Mazda', 'RT24-P', 'DPi', '1', '2.0 Turbo 600', None, 930, 'CONSTRUCTEUR: Mazda Motorsports, fiche officielle RT24-P (600 hp) : 930 kg sans pilote ni carburant', 'https://clasicosalvolante.com/wp-content/uploads/2016/11/MRT24-P-Official-Specs.pdf'),
('Iran Khodro', 'Tara', 'Tara', '1', '1.6 16v 110', None, 1170, 'bama.ir et khodro45.com (Tara V1, boite manuelle) : 1170 kg ; zoomit.ir (110 hp) : 1150 kg', 'https://bama.ir/car-reviews/tara/manual-specs-1371'),
('SAIPA', 'SAIPA Saina', 'Saina', '1', '1.5 88', None, 1050, 'bama.ir et hamrah-mechanic.com (boite manuelle), comme Wikipedia : 1050 kg', 'https://bama.ir/car-reviews/saina/sxmt-specs-1110'),
('SsangYong', 'XLV', 'X100', '1', '1.5 T-GDI 163', None, 1405, 'CONSTRUCTEUR: ADAC, fiche Tivoli Grand 1.5 GDI-T 2WD de 2021 (nom suivant du XLV, 163 PS, Herstellerangabe) : 1405 kg EU, conducteur compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ssangyong/tivoli/1generation-facelift/322412/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l540"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

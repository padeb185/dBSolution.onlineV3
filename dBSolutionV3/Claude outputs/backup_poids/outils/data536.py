LOT="Lot 536 (1er janv. 2027) : sous-marques sportives, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Nissan Nismo', 'Juke Nismo', 'F15', '2', 'Juke Nismo RS 218', None, 1342, 'CONSTRUCTEUR: ADAC (Herstellerangabe), Juke Nismo RS 218 PS traction, 07/15-11/19 : 1342 kg ; ATTENTION base differente : poids UE, conducteur de 75 kg compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/nissan/juke/f15-facelift/249619'),
('BMW M', 'M5', 'F10', '1', 'M5 Competition 575', None, 1870, 'zeperfs.com (poids annonce DIN) et autoplenum.de (M5 Competition 575 PS) : 1870 kg', 'https://zeperfs.com/it/fiche4825-bmw-m5-competition.htm'),
('Audi S', 'SQ5', 'GU', '1', 'SQ5 367', None, 2040, 'CONSTRUCTEUR: Audi, fiche SQ5 SUV 270 kW : 2040 kg sans conducteur, 2115 kg avec', 'https://www.audi-mediacenter.com/de/audi-sq5-11326'),
('Audi S', 'SQ6 e-tron', 'PPE', '1', 'SQ6 e-tron 517', None, 2350, 'CONSTRUCTEUR: Audi, fiche SQ6 SUV e-tron : 2350 kg sans conducteur, 2425 kg avec', 'https://www.audi-mediacenter.com/de/audi-sq6-e-tron-16046'),
('Audi S', 'S e-tron GT', 'J1', '2', 'S e-tron GT 679', None, 2310, 'CONSTRUCTEUR: Audi, fiche S e-tron GT : 2310 kg sans conducteur, 2385 kg avec', 'https://www.audi-mediacenter.com/de/audi-s-e-tron-gt-16049'),
('Jaguar R', 'XE SV Project 8', 'X760', '1', 'Project 8 5.0 V8 SC 600', None, 1745, 'topgear.com, pistonheads.com et auto-data.net (600 PS) : 1745 kg ; magazine evo : 1757 kg', 'https://www.topgear.com/car-reviews/jaguar/xe/50-supercharged-v8-sv-project-8-4dr-auto/spec'),
('Alfa Romeo', 'MiTo', '955', '1', 'QV 1.4 MultiAir 170', None, 1145, 'automoto.it, ultimatespecs.com et alvolante.it (170 CV) : 1145 kg', 'https://www.automoto.it/prove/a-misano-con-la-alfa-romeo-mito-quadrifoglio-verde.html'),
('Alfa Romeo', 'Giulia', '952', '1', 'GTA 2.9 V6 540', None, 1520, 'CONSTRUCTEUR: Alfa Romeo, communique Giulia GTA (540 CV) : 1520 kg ; moins sur : motor1.com environ 1550 kg, un peu plus de 1600 kg en ordre de marche', 'https://www.media.stellantis.com/it-it/alfa-romeo/press/giulia-gta-l-impetuoso-ritorno-di-una-leggenda-alfa-romeo'),
('Alfa Romeo', 'Giulia', '952', '2', 'Quadrifoglio 2.9 V6 520', None, 1735, 'CONSTRUCTEUR: ADAC (Herstellerangabe), Giulia Quadrifoglio AT8 520 PS : 1735 kg ; ATTENTION base differente : poids UE, conducteur de 75 kg compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alfa-romeo/giulia/952-facelift/328902/'),
('Ruf', 'Rt 12', '997', '1', '3.6 Biturbo 659', None, 1500, 'zeperfs.com (poids annonce DIN, 650 PS) et Wikipedia : 1500 kg', 'https://zeperfs.com/en/fiche2128-porsche-911-ruf-rt-12.htm'),
('Karma', 'Revero', 'Revero', '1', 'EREV 409', 5400, 2449, 'cars.com (2018) et velocityjournal.com (403 hp) : 5400 lb ; auto-data.net : 2449 kg', 'https://www.cars.com/research/karma-revero-2018/specs'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l536"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

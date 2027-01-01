LOT="Lot 515 (1er janv. 2027) : Mercury, Lincoln, Rezvani et Morgan, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mercury', 'Milan', 'CD3', '1', 'Hybrid 2.5 194', 3729, 1691, 'Edmunds et cars.com, Milan Hybrid 2010', 'https://www.edmunds.com/mercury/milan-hybrid/2010/st-101142052/features-specs'),
('Mercury', 'Mariner', 'Mariner', '1', 'Hybrid 2.5 179', 3669, 1664, 'Edmunds (177 hp) et iseecars.com, traction ; cars.com 2010 : 3665 lb ; 4x4 : 3829 lb', 'https://www.edmunds.com/mercury/mariner-hybrid/2010/features-specs'),
('Mercury', 'Mariner', 'Mariner', '1', '2.5 173', 3341, 1515, 'Edmunds (2010, 171 hp, traction) et cars.com (3335 lb)', 'https://www.edmunds.com/mercury/mariner/2010/features-specs'),
('Lincoln', 'Navigator', 'U554', '1', '3.5 V6 EcoBoost 446', 5633, 2555, 'cars.com et autoblog.com, Navigator 2022 440 hp, 2 roues motrices ; 4x4 : 5854 lb', 'https://www.cars.com/research/lincoln-navigator-2022/specs/'),
('Lincoln', 'Aviator', 'U611', '1', 'Grand Touring 3.0 V6 PHEV 501', 5673, 2573, 'cars.com, autoblog.com et autopadre.com, Aviator Grand Touring 494 hp ; iseecars.com recopie 4897 lb', 'https://www.cars.com/research/lincoln-aviator-2022/specs/420762/'),
('Lincoln', 'Corsair', 'CX483', '1', 'Grand Touring 2.5 PHEV 270', 4398, 1995, 'cars.com et kbb.com, Corsair Grand Touring 2021 a 2023 ; 4493 lb a partir de 2024', 'https://www.cars.com/research/lincoln-corsair-2021/specs/416269'),
('Lincoln', 'Nautilus', 'U540', '1', '2.0 EcoBoost 254', 4142, 1879, 'CONSTRUCTEUR: Lincoln, fiche technique Nautilus 2019, traction ; transmission integrale : 4305 lb ; iseecars.com : 4142 lb', 'https://xr793.com/wp-content/uploads/2025/02/2019-Lincoln-Nautilus-Tech-Specs.pdf'),
('Lincoln', 'Nautilus', 'U540 (2024)', '1', '2.0 EcoBoost 254', 4349, 1973, 'CONSTRUCTEUR: Lincoln, fiche technique Nautilus 2024, 2.0 essence', 'https://xr793.com/wp-content/uploads/2025/02/2024-Lincoln-Nautilus-Tech-Specs.pdf'),
('Lincoln', 'Nautilus', 'U540 (2024)', '1', '2.0 Hybrid 314', 4517, 2049, 'CONSTRUCTEUR: Lincoln, fiche technique Nautilus 2024, 2.0 hybride', 'https://xr793.com/wp-content/uploads/2025/02/2024-Lincoln-Nautilus-Tech-Specs.pdf'),
('Rezvani', 'Beast', 'Beast', '1', '2.4 319', 1470, 667, 'autoblog.com (Beast 300, 1470 lb) et gtspirit.com (666 kg) ; 315 hp, mais moteur annonce en 2.0 turbo ; Fox News : environ 1500 lb en 2.4', 'https://www.autoblog.com/2014/05/07/rezvani-beast-shows-full-form/'),
('Rezvani', 'Beast', 'Beast', '1', 'Alpha 2.4 Compresseur 507', 1950, 885, 'Fox News et topspeed.com, Beast Alpha 500 hp ; le roadster Beast 500 est donne a 1550 ou 1650 lb', 'https://www.foxnews.com/auto/the-rezvani-beast-alpha-coupe-has-the-craziest-doors-youll-see-today/'),
('Rezvani', 'Beast', 'Beast', '1', 'X 2.5 Turbo 710', 1850, 839, 'digitaltrends.com et news.dupontregistry.com, Beast X 700 hp ; Wikipedia : 750 kg', 'https://digitaltrends.com/cars/rezvani-beast-x'),
('Morgan', 'Plus 4', 'Plus 4 (2005)', '1', '2.0 Duratec 154', None, 927, 'CONSTRUCTEUR: morgan-motor.com, Plus 4 154 bhp : 927 kg a sec', 'https://morgan-motor.com/models/past-models/plus-4/'),
('Morgan', 'Plus 8', 'Plus 8 (2012)', '1', '4.8 V8 367', None, 1100, 'Top Gear et parkers.co.uk, Plus Eight 367 bhp : 1100 kg ; auto-data.net : 1220 kg, encycarpedia.com : 1145 kg ; conducteur non mentionne', 'https://www.topgear.com/car-reviews/morgan/48-v8-2dr/spec'),
('Morgan', '3 Wheeler', '3 Wheeler', '1', '2.0 V-twin 82', None, 525, 'CONSTRUCTEUR: morgan-motor.com, 3 Wheeler : 525 kg a sec ; evo : 525 a 585 kg', 'https://morgan-motor.com/models/past-models/3-wheeler/'),
('Morgan', 'Super 3', 'Super 3', '1', '1.5 118', None, 635, 'CONSTRUCTEUR: morgan-motor.com, Super 3 : 635 kg a sec', 'https://www.morgan-motor.com/super-3/'),
('Morgan', 'Plus Four', 'CX', '2', '2.0 255', None, 1013, 'CONSTRUCTEUR: morgan-motor.com, Plus Four manuelle 255 bhp : 1013 kg a sec', 'https://morgan-motor.com/models/plus/plus-four/'),
('Morgan', 'Midsummer', 'CX', '1', '3.0 340', None, 1000, 'carsales.com.au et evo : 1000 kg a sec, chiffre annonce par Morgan ; Autocar : moins de 1000 kg', 'https://www.carsales.com.au/editorial/details/morgan-and-pininfarina-create-midsummer-roadster-145951'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l515"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 523 (1er janv. 2027) : Toyota, Porsche et BMW, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Toyota', 'bZ4X Touring', 'XEAM10', '1', 'bZ4X Touring FWD 224', None, 1900, 'CONSTRUCTEUR: fiche technique Toyota UK bZ4X Touring : kerb weight 1900 a 1965 kg en FWD, bas de fourchette ; ADAC Teamplayer : Leergewicht (EU) 1900', 'https://media.toyota.co.uk/wp-content/uploads/sites/5/pdf/260513-bZ4X-Touring-Tech-Specs.pdf'),
('Toyota', 'bZ4X Touring', 'XEAM10', '1', 'bZ4X Touring AWD 380', None, 2015, 'CONSTRUCTEUR: fiche technique Toyota UK bZ4X Touring : kerb weight 2015 a 2095 kg en AWD 380 ch, bas de fourchette ; meme base que la FWD', 'https://media.toyota.co.uk/wp-content/uploads/sites/5/pdf/260513-bZ4X-Touring-Tech-Specs.pdf'),
('Toyota', 'Century', 'G40 / G50', '1', '5.0 V12 280', None, 1990, 'CONSTRUCTEUR: catalogue toyota.jp, Century GZG50 version standard, avril 2000 et avril 2004 : 1990 kg ; 2050 en 2008, 2070 a partir de 2010 ; norme japonaise', 'https://toyota.jp/ucar/catalog/brand-TOYOTA/car-CENTURY/200004/1007648/'),
('Toyota', 'GR Yaris Rally1', 'GR Yaris', 'R', '1.6 Turbo Hybride 500', None, 1260, 'CONSTRUCTEUR: fiche Toyota Gazoo Racing GR Yaris Rally1 Hybrid : minimum weight 1260 kg (1180 depuis le retrait de l hybride)', 'https://toyotagazooracing.com/wrc/cars/2023'),
('Toyota', 'Hilux Dakar', 'GR DKR Hilux', 'R', 'T1+ 3.5 V6 Biturbo 400', None, 2000, 'CONSTRUCTEUR: Toyota UK, GR DKR Hilux T1+ : 2000 kg, poids a sec minimum fixe par la FIA', 'https://media.toyota.co.uk/?p=51773'),
('Toyota', 'GR Supra GT4', 'A90', 'C', '3.0 Turbo 430', None, 1350, 'CONSTRUCTEUR: Toyota, communique du 29 octobre 2019, GR Supra GT4 430 ch : 1350 kg, selon equilibrage des performances', 'https://global.toyota/en/newsroom/toyota/30434801.html'),
('Porsche', '911', '996', '2', 'GT2 483', None, 1420, 'auto-data.net (GT2 3.6 483 ch) et more-cars.net (996.2, 483 PS) : 1420 kg ; carsales Australie 1440 ; meme base DIN que les voisines', 'https://www.auto-data.net/en/porsche-911-996-facelift-2001-gt2-3.6-483hp-6593'),
('Porsche', 'Panamera', '970', '1', 'Panamera Turbo S 550', None, 1995, 'autoplenum.de 1995 kg et encycarpedia.com 2070 kg : 75 kg d ecart exact entre sans et avec conducteur ; 1995 = base DIN des voisines', 'https://www.autoplenum.de/auto/porsche/panamera/limousine-2009/panamera-turbo-s-550-ps'),
('Porsche', 'RS Spyder', 'RS Spyder', '1', '3.4 V8 503', None, 775, 'stuttcars.com (RS Spyder 2006, 503 PS) et supercars.net (RS Spyder Evo 2007) : 775 kg ; 825 kg apres le changement de reglement', 'https://www.supercars.net/blog/2007-porsche-rs-spyder-evo/'),
('Porsche', '919 Hybrid', '919', '1', '2.0 V4 Turbo Hybrid 900', None, 875, 'CONSTRUCTEUR: guide presse Porsche Motorsport 2017, 919 Hybrid : minimum weight 875 kg ; 870 kg annonces pour la voiture de 2014', 'https://presskit.porsche.de/motorsport/en/mediaguide-2017/topic/lmp1-programs/porsche-919-hybrid.html'),
('Porsche', '911 GT3 Cup', 'Cup', '1', '3.8 450', None, 1200, 'autobild.de et evo.co.uk, 911 GT3 Cup 2010 (3.8, 450 ch) : 1200 kg', 'https://www.autobild.de/artikel/porsche-911-gt3-cup-auf-der-iaa_962793.html'),
('Porsche', '99X Electric', 'Formule E', '1', 'Électrique 476', None, 850, 'CONSTRUCTEUR: Porsche, 99X Electric Gen3 (350 kW, 476 PS) : 850 kg ; Gen3 Evo : 862 kg pilote compris ; la Gen2 de 2019 (340 PS) : 903 kg', 'https://newsroom.porsche.com/pdf/edf8c55d-3fca-4a89-b378-f33645d7664e'),
('BMW', 'Z4 GT3', 'E89', 'C', '4.4 V8 515', None, 1200, 'CONSTRUCTEUR: communique BMW Motorsport, Z4 GT3 : 1200 kg ; borusanotomotivmotorsport.com (515 hp) 1190 kg', 'https://www.press.bmwgroup.com/greece/article/attachment/T0078716EL/125476'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l523"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

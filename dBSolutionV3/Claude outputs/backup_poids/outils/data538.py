LOT="Lot 538 (1er janv. 2027) : petites marques, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Gordon Murray Automotive', 'T.33 Spider', 'T.33 Spider', '1', '3.9 V12 617', None, 1108, 'CONSTRUCTEUR: Gordon Murray Automotive, fiche technique T.33 Spider (617 PS) : dry weight 1108 kg ; poids a sec', 'https://www.autoevolution.com/pdf/news_attachements/the-gordon-murray-automotive-t33-spider-packs-11100-rpm-cosworth-v12-with-609-hp-212976.pdf'),
('StreetScooter', 'Work', 'Work', '1', 'Électrique 40 kWh 65', None, 1520, 'CONSTRUCTEUR: StreetScooter, tarif Work Box 40 kWh : 1595 kg conducteur de 75 kg compris, soit 1520 kg sans conducteur ; puissance non vue dans la source', 'https://www.goingelectric.de/wiki/media/Streetscooter_Modelle_Preise.pdf'),
('StreetScooter', 'Work XL', 'Work XL', '1', 'Électrique 122', None, 2900, 'CONSTRUCTEUR: Deutsche Post DHL, fiche Work XL (122 PS) : tare weight 2900 kg, PTAC 4050 kg', 'https://group.dhl.com/content/dam/deutschepostdhl/en/media-center/media-relations/documents/2019/fact-sheet-streetscooter-work-xl-en.pdf'),
('Lordstown', 'Endurance', 'Endurance', '1', 'Électrique 446', 6450, 2926, 'carbuzz.com et autoblog.com (440 hp) : 6450 lb ; hagerty.com : 6450 lb', 'https://autoblog.com/buy/2023-Lordstown-Endurance/'),
('Detroit Electric', 'SP:01', 'SP:01', '1', 'Électrique 37 kWh 286', None, 1175, 'automotivepowertraintechnologyinternational.com (285 PS) et topgear.com (282 bhp) : 1175 kg', 'https://automotivepowertraintechnologyinternational.com/features/first-detroit-electric-sp01-rolls-off-the-line.html'),
('Melkus', 'RS 2000', 'RS 2000', '1', 'GT 2.0 TFSI 300', None, 975, 'autobild.de (GT 300 PS) et allcarindex.com (GT, 325 hp) : 975 kg', 'https://www.autobild.de/artikel/melkus-rs-2000-gt-gts-1605406.html'),
('SAIC', 'Roewe RX5', 'RX5', '1', '1.5 T-GDI 170', None, 1592, 'chinamobil.ru (1.5T 169 hp) : 1592 kg ; Wikipedia : 1592 kg, bas de la fourchette du modele', 'https://www.chinamobil.ru/eng/roewe/rx5/2016/?view=props'),
('Gillet', 'Vertigo .5', 'Vertigo .5', '1', '3.6 V6 350', None, 990, 'zeperfs.com (350 ch) : poids annonce 990 kg DIN, 1065 kg UE ; Wikipedia : Vertigo 990 kg', 'https://zeperfs.com/fiche2146-gillet-vertigo-5.htm'),
('Gillet', 'Vertigo .5', 'Vertigo .5', '2', 'Spirit 4.2 V8 420', None, 990, 'highmotor.com et carfasion07.blogspot.com (420 ch) : 990 kg ; moins sur : motorpasion.com 1100 kg', 'https://www.highmotor.com/gillet-vertigo-5-spirit.html'),
('Gemballa', 'Mirage GT', '980', '1', '5.7 V10 670', None, 1380, 'supercars.net 1380 kg et conceptcarz.com (Carbon Edition, 670 bhp) 3042 lb ; meme valeur que la Porsche Carrera GT d origine', 'https://www.conceptcarz.com/s16718/porsche-mirage-gt-carbon-edition.aspx'),
('Equus', 'Bass 770', 'Bass 770', '1', '6.2 V8 Compresseur 647', 3640, 1651, 'topspeed.com et newatlas.com (640 hp) : 3640 lb ; Equus annonce 3459 lb a sec', 'https://www.topspeed.com//cars/equus/2014-equus-bass770-ar160473.html'),
('Wiesmann', 'GT MF4', 'MF4', 'CS', 'CS 4.0 V8 420', None, 1350, 'autohaus.de et fastestlaps.com (MF4-CS, 420 PS) : 1350 kg ; moins sur : auto-motor-und-sport.de 1390 kg ; ATTENTION base differente de la MF4 367 ch', 'https://www.autohaus.de/mediathek/wiesmann-gt-mf4-cs-1230118'),
('Czinger', '21C', '21C', '1', 'Hybrid 2.9 V8 TT 1267', None, 1250, 'autoblog.com et whichcar.com.au (1250 hp) : 1250 kg, poids annonce en 2020 ; Czinger annonce moins de 1240 kg a sec en 2021', 'https://www.autoblog.com/2020/02/21/czinger-21c-hypercar-specs-released/'),
('Mercedes-AMG', 'SLK 55', 'R171', '1', 'SLK 55 Black Series 400', None, 1495, 'autoplenum.de et Wikipedia (400 PS) : 1495 kg ; fastestlaps.com : 1506 kg ; ATTENTION base differente de la SLK 55 360 ch', 'https://www.autoplenum.de/auto/mercedes-benz/slk/cabrio-2004/slk-55-amg-black-series-400-ps'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l538"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

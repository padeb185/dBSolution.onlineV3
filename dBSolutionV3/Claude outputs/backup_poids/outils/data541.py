LOT="Lot 541 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Tesla', 'Cybertruck', 'Cybertruck', '1', 'AWD 608', 6634, 3009, 'CONSTRUCTEUR: Tesla, manuel du proprietaire Cybertruck, All Wheel Drive (pneus All Season) : 6634 lb (3009 kg) sans occupant', 'https://www.tesla.cn/ownersmanual/cybertruck/en_us/GUID-12A976DD-EB60-431B-AFF1-5A37E95006DB.html'),
('Tesla', 'Cybertruck', 'Cybertruck', '1', 'Cyberbeast 857', 6863, 3113, 'CONSTRUCTEUR: Tesla, manuel du proprietaire Cybertruck, Cyberbeast (pneus All Season) : 6863 lb (3113 kg) sans occupant', 'https://www.tesla.cn/ownersmanual/cybertruck/en_us/GUID-12A976DD-EB60-431B-AFF1-5A37E95006DB.html'),
('Audi RS', 'RS7', '4K', '1', 'RS7 performance 630', None, 2065, 'CONSTRUCTEUR: Audi, fiche RS 7 Sportback performance (463 kW) : 2065 kg sans conducteur, 2140 kg avec', 'https://www.audi.com/de/rs-7-sportback-bis-2025-38/technische-daten'),
('Audi RS', 'RS Q3', '8U', '1', 'RS Q3 performance 367', None, 1730, 'auto-motor-und-sport.de (RS Q3 8U) et autoplenum.de (367 PS) : 1730 kg ; ATTENTION base differente des RS Q3 310 et 340 ch ; cars-data.com donne 1630 kg', 'https://www.autoplenum.de/auto/audi/q3/suv-2011/rs-q3-performance-367-ps'),
('Audi RS', 'RS e-tron GT', 'J1', '2', 'RS e-tron GT performance 925', None, 2320, 'CONSTRUCTEUR: Audi, fiche RS e-tron GT performance (925 PS) : 2320 kg sans conducteur, 2395 kg avec', 'https://www.audi.com/de/audi-rs-e-tron-gt-performance-16050'),
('Audi RS', 'RS5', 'B10', '1', 'RS5 639', None, 2355, 'CONSTRUCTEUR: ADAC, fiche RS5 Limousine (639 PS, Herstellerangabe) : 2430 kg EU ; ilsole24ore.com : 2355 kg annonces pour la berline, soit 75 kg d ecart', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/a5/b10/349533/'),
('Toyota GR', 'GR Yaris', 'GXPA16', '1', 'GR Yaris 261', None, 1280, 'de.motor1.com (261 PS) : 1280 kg sans conducteur ; carwow.de et autoscout24.de : 1280 kg', 'https://de.motor1.com/news/392099/toyota-yaris-gr-2020-allradantrieb-dreizylinder/'),
('Toyota GR', 'GR Yaris', 'GXPA16', '2', 'GR Yaris 280', None, 1280, 'de.motor1.com (280 PS, boite manuelle) et autoscout24.at : 1280 kg ; ADAC : 1356 kg EU', 'https://de.motor1.com/reviews/724573/toyota-gr-yaris-2024-test/'),
('NIO', 'Firefly', 'Firefly', '1', 'Électrique 42 kWh 143', None, 1467, 'ultimatespecs.com 1467 kg (143 PS) et ev-database.org 1542 kg EU, soit 75 kg d ecart ; version chinoise 1492 kg chez carnewschina.com', 'https://ev-database.org/car/3178/firefly-firefly'),
('Lamborghini', 'Essenza SCV12', 'LB834', '1', '6.5 V12 830', None, 1380, 'Wikipedia (1380 kg a sec) et pistonheads.com (1378 kg) ; poids a sec', 'https://www.pistonheads.com/news/ph-fastcars/830hp-lamborghini-essenza-scv12-revealed/42844'),
('Tesla', 'Model S', 'Model S', '1', 'S P85+ 421', None, 2100, 'CONSTRUCTEUR: Tesla, manuel Model S (batterie 85 kWh, Performance Plus cite) : 2100 kg sans occupant', 'https://www.manualslib.com/manual/1062040/Tesla-S.html?page=126'),
('Vanwall', 'Vandervell 680', 'Hypercar', '1', '4.5 V8 Gibson 680', None, 1030, 'Minimum reglementaire LMH : 1030 kg, retenu pour la Vanwall en WEC a Sebring en 2023 (motorsportweek.com) ; lemansultimate.com : 1030 kg sans carburant ni pilote', 'https://www.motorsportweek.com/2023/03/09/wec-sets-hypercar-bop-for-sebring-and-beyond'),
('Mazda Speed', 'Mazda6 MPS', 'GG', '1', 'MPS 2.3 Turbo AWD 260', None, 1665, 'autobild.de (260 PS) et ultimatespecs.com (maximum de la gamme) : 1665 kg ; zeperfs.com : 1620 kg DIN', 'https://www.autobild.de/artikel/fahrbericht-mazda6-mps-54327.html'),
('SEAT', 'Leon', '5F', '1', 'Cupra 2.0 TSI 265', None, 1395, 'encycarpedia.com et autoplenum.de (265 PS, 5 portes, boite manuelle) : 1395 kg ; ATTENTION base differente des Cupra 280 et 290 ch', 'https://www.encycarpedia.com/seat/14-leon-cupra-265-hatch'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l541"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

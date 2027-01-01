LOT="Lot 537 (1er janv. 2027) : petites marques, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ruf', 'CTR3', 'CTR3', '1', '3.8 Biturbo 710', None, 1400, 'pistonheads.com (fiche officielle Ruf, 700 hp) : 1400 kg DIN, 1475 kg CE ; supercars.net : 1400 kg ; Wikipedia : 1377 kg', 'https://www.pistonheads.com/news/general-pistonheads/ruf-ctr3-official-details-and-spec/16159'),
('Ruf', 'SCR', 'SCR', '1', '4.0 517', None, 1250, 'CONSTRUCTEUR: Ruf, page SCR (510 hp) : 1250 kg', 'https://www.ruf-automobile.de/en/modelle/ruf-scr/'),
('Karma', 'Revero', 'Revero', '2', 'GT EREV 543', 5043, 2287, 'cars.com (Revero GT 2020) : 5043 lb ; iseecars.com : 5048 lb ; insideevs.com : 5050 lb (535 hp)', 'https://www.cars.com/research/karma-revero_gt-2020/specs'),
('Mazzanti', 'Evantra', 'Evantra', '1', '7.0 V8 751', None, 1300, 'stuff.tv et supercars.net : 1300 kg, comme Wikipedia ; moins sur : more-cars.net 1350 kg', 'https://www.supercars.net/blog/2013-mazzanti-evantra/'),
('Mazzanti', 'Evantra Millecavalli', 'Millecavalli', '1', '7.2 V8 Biturbo 1014', None, 1300, 'allcarindex.com et auto-data.net (1000 hp) : 1300 kg, poids annonce', 'https://www.allcarindex.com/blog/2016-mazzanti-evantra-millecavalli-the-fastest-street-legal--hypercar-made-in-italy'),
('Mazzanti', 'Evantra Pura', 'Pura', '1', '6.2 V8 Compresseur 772', None, 1290, 'motor1.com et topgear.com (761 hp) : 1290 kg, poids annonce', 'https://www.motor1.com/news/543472/mazzanti-evantra-pura-italian-supercar/'),
('Hispano-Suiza', 'Carmen', 'Carmen', '1', 'Électrique 1019', None, 1690, 'km77.com et auto-data.net (1019 CV) : 1690 kg ; ATTENTION base differente : poids sans fluides selon km77.com', 'https://www.km77.com/coches/hispano-suiza/carmen/informacion?amp=1'),
('Hispano-Suiza', 'Carmen Boulogne', 'Carmen', 'B', 'Électrique 1114', None, 1630, 'CONSTRUCTEUR: Hispano Suiza, page Carmen Boulogne : kerb weight 1630 kg ; km77.com : 1630 kg sans conducteur', 'https://www.hispanosuizacars.com/?p=9'),
('Mia Electric', 'Mia', 'Mia', '1', 'Électrique 8 kWh 24', None, 765, 'automobile-propre.com et motor-car.net : 765 kg sans conducteur, batterie 8 kWh comprise', 'https://www.automobile-propre.com/voitures/mia-electric-mia'),
('Mia Electric', 'Mia', 'Mia', '1', 'Électrique 12 kWh 24', None, 815, 'automobile-propre.com et motor-car.net : 815 kg sans conducteur, batterie 12 kWh comprise ; moins sur : 890 kg sur une autre page d automobile-propre.com', 'https://www.automobile-propre.com/voitures/mia-electric-mia'),
('Mia Electric', 'Mia L', 'Mia', 'L', 'Électrique 12 kWh 24', None, 836, 'motor-car.net (Mia L, 12 kWh) et Wikipedia : 836 kg', 'https://www.motor-car.net/france/item/24682-mia-electric'),
('Bluecar', 'Bluecar', 'Bluecar', '1', 'Électrique 30 kWh 68', None, 1120, 'caradisiac.com et automobile-propre.com (30 kWh, 68 ch) : 1120 kg', 'https://www.caradisiac.com/fiches-techniques/modele--bollore-bluecar/2012/electrique+_+achat+integral+30+kwh/'),
('Artega', 'GT', 'GT', '1', '3.6 VR6 300', None, 1285, 'zeperfs.com (poids annonce DIN) et autoscout24.at (300 PS) : 1285 kg ; moins sur : Wikipedia et encycarpedia.com 1116 kg', 'https://zeperfs.com/en/fiche2807-artega-gt.htm'),
('Wiesmann', 'GT MF5', 'MF5', '1', '4.4 V8 Biturbo 555', None, 1395, 'encycarpedia.com 1395 kg et automoli.com 1470 kg (555 PS), soit 75 kg d ecart', 'https://www.encycarpedia.com/de/wiesmann/11-gt-mf5-coupe'),
('Spania GTA', 'GTA Spano', 'Spano II', '1', '8.0 V10 Biturbo 925', None, 1400, 'motorauthority.com (3086 lb, version 2015) et Wikipedia (2e generation) : 1400 kg ; auto-data.net : 1400 a 1450 kg', 'https://www.motorauthority.com/news/1033578_spains-gta-reveals-new-version-of-spano-v-10-supercar-at-2015-geneva-motor-show'),
('Mercedes-AMG', 'SLS', 'C197', '1', 'SLS Electric Drive 751', None, 2095, 'fastestlaps.com 2095 kg et autoplenum.de 2170 kg (751 PS), soit 75 kg d ecart', 'https://www.autoplenum.de/auto/mercedes-benz/sls/coupe-2009/sls-amg-electric-drive-751-ps'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l537"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

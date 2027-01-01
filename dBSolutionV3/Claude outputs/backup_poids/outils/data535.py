LOT="Lot 535 (1er janv. 2027) : sous-marques sportives, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('BMW M', 'M3', 'E92', '1', 'M3 GTS 450', None, 1530, 'CONSTRUCTEUR: BMW Group, fiche M3 GTS (450 PS) : 1530 kg DIN, 1605 kg UE', 'https://www.press.bmwgroup.com/deutschland/article/attachment/T0080988DE/129223'),
('BMW M', 'M3', 'F80', '1', 'M3 CS 460', None, 1585, 'CONSTRUCTEUR: BMW Group, fiche M3 CS (460 PS) : 1585 kg sans conducteur, 1660 kg avec', 'https://press.bmwgroup.com/italy/article/attachment/T0275962IT/397184'),
('BMW M', 'M4', 'G82', '2', 'M4 Competition 530', None, 1850, 'CONSTRUCTEUR: ADAC (Herstellerangabe), M4 Competition Coupe M xDrive 530 PS : 1850 kg ; ATTENTION base differente : poids UE, conducteur de 75 kg compris', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/4er-reihe/g22-g23-g26-g82-g83-facelift/332346'),
('BMW M', 'M5', 'F10', '1', 'M5 30 Jahre 600', None, 1870, 'zeperfs.com (poids annonce DIN) et topgear.com (30 Jahre Edition) : 1870 kg', 'https://zeperfs.com/en/fiche5548-bmw-m5-30-jahre.htm'),
('BMW M', 'X3 M', 'F97', '1', 'X3 M 480', None, 1970, 'CONSTRUCTEUR: BMW Group, fiche X3 M (480 PS) : 1970 kg DIN, 2045 kg UE', 'https://press.bmwgroup.com/deutschland/article/attachment/T0291184DE/436265'),
('BMW M', 'Z4 M', 'E85 / E86', '1', 'Z4 M 343', None, 1410, 'roadster : autoplenum.de 1410 kg, BMW Group 1485 kg UE, soit 75 kg d ecart ; coupe : 1495 kg UE', 'https://press.bmwgroup.com/deutschland/article/attachment/T0011880DE/16352'),
('Nissan Nismo', 'GT-R Nismo', 'R35', '1', 'GT-R Nismo 600', None, 1720, 'cararac.com (Nismo 2014, 600 Hp) : 1720 kg ; encycarpedia.com (Nismo 2020) : 1725 kg ; moins sur : mobile.de donne 1725 kg en 2020 apres un allegement de 29,7 kg', 'https://cararac.com/spec/nissan/gt-r/coupe-2014/'),
('Lexus F', 'LFA', 'LFA', '1', '4.8 V10 560', None, 1480, 'CONSTRUCTEUR: Toyota, communique LFA (560 PS) : 1480 kg', 'https://global.toyota/detail/308263'),
('Lexus F', 'IS 500 F Sport Performance', 'XE30', '2', '5.0 V8 479', 3891, 1765, 'CONSTRUCTEUR: Lexus, communique IS 500 (472 hp) : 3891 lb', 'https://pressroom.lexus.com/?p=62490'),
('Chevrolet Camaro ZL1', 'Camaro ZL1', '5e gén.', '1', 'ZL1 6.2 V8 Compresseur 588', 4120, 1869, 'autoblog.com, encycarpedia.com et motormatchup.com (ZL1 2012, 580 hp) : 4120 lb ; cars.com : 4120 lb pour 2013', 'https://www.encycarpedia.com/us/chevrolet/12-camaro-6-2-v8-zl1-coupe'),
('Audi S', 'S1', '8X', '2', 'S1 231', None, 1315, 'CONSTRUCTEUR: Audi, fiche S1 2.0 TFSI quattro (231 PS) : 1315 kg sans conducteur, 1390 kg avec', 'https://audi-mediacenter.com/en/audi-s1-9'),
('Audi S', 'S6 e-tron', 'PPE', '1', 'S6 e-tron 551', None, 2400, 'CONSTRUCTEUR: Audi, fiche S6 Sportback e-tron : 2400 kg avec conducteur, comme les A6 e-tron voisines ; 2325 kg sans conducteur', 'https://www.audi-mediacenter.com/de/audi-s6-sportback-e-tron-16111'),
('Renault RS', 'Twingo RS', 'Twingo II', '1', '1.6 133', None, 1049, 'zeperfs.com (poids annonce DIN 1049 kg, 2008 a 2013) et topgear.com (1050 kg), 133 ch', 'https://zeperfs.com/fiche1889-renault-twingo-ii-rs.htm'),
('Renault RS', 'Twingo RS', 'Twingo II', '2', '1.6 133', None, 1049, 'zeperfs.com (poids annonce DIN 1049 kg, 2008 a 2013) et topgear.com (1050 kg), 133 ch ; largus.fr : 1124 kg pour la Red Bull Racing 2013, soit 75 kg d ecart', 'https://zeperfs.com/fiche1889-renault-twingo-ii-rs.htm'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l535"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

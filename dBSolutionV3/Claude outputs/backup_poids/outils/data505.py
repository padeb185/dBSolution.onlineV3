LOT="Lot 505 (1er janv. 2027) : Lada et Mini, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mini', 'Cooper', 'F55', '1', 'Cooper S 2.0 178', None, 1255, 'CONSTRUCTEUR: ADAC (Herstellerangabe), MINI 5-Tuerer Cooper S 178 PS 11/2020, boite manuelle : Leergewicht (EU) 1330 kg, soit 1255 kg en DIN (EU = DIN + 75 chez BMW) ; fiche BMW 09/2018 de la Cooper S 5 portes (192 ch) : 1255 DIN ; valeur DIN comme les voisines', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mini/mini/f55-f56-f57-facelift/316101'),
('Lada', '2105', '2105', '1', '1.3 69', None, 995, 'vazbook.ru (manuel) : poids total 1395 moins charge 400 = 995 kg ; cars-data.com (1.3, 65 hp) : 995 kg ; auto.ru donne 955 kg ; sans conducteur ; puissance nette 64 ch selon les sources, meme moteur', 'https://www.vazbook.ru/en/05/21051/main/intro/tehnicheskaya-harakteristika-avtomobiley'),
('Lada', '2105', '2105', '1', '1.5 72', None, 995, 'vazbook.ru (manuel), 21053 : poids total 1395 moins charge 400 = 995 kg ; auto.ru (1.5 MT, 71 ch) : 995 kg ; version 21053-20 a 976 kg ; sans conducteur ; puissance nette 71 ch selon les sources, meme moteur', 'https://www.vazbook.ru/en/05/21051/main/intro/tehnicheskaya-harakteristika-avtomobiley'),
('Lada', '2104', '2104', '1', '1.3 69', None, 1020, 'vazbook.ru (manuel) : poids total 1475 moins charge 455 = 1020 kg ; auto-data.net (1.3, 64 ch) : 1020 kg ; sans conducteur ; puissance nette 64 ch selon les sources, meme moteur', 'https://www.vazbook.ru/en/05/21051/main/intro/tehnicheskaya-harakteristika-avtomobiley'),
('Lada', '2104', '2104', '1', '1.5 72', None, 1020, 'vazbook.ru (manuel), 21043 : poids total 1475 moins charge 455 = 1020 kg ; avtotachki.com (21043) : 1020 kg ; sans conducteur ; puissance nette 71 ch selon les sources, meme moteur', 'https://www.vazbook.ru/en/05/21051/main/intro/tehnicheskaya-harakteristika-avtomobiley'),
('Lada', 'Granta', 'Granta', '1', '1.6 87', None, 1080, 'Wikipedia d apres lada.ru, version Norma : 1080 kg ; auto.ru, 1.6 MT 87 ch, carrosserie de 4268 mm : 1075 kg ; fiche Lada 2019, toutes motorisations : 1090 a 1150 kg ; sans conducteur', 'https://www.wikipedia.org/wiki/Lada_Granta'),
('Lada', 'Vesta SW', 'Vesta', 'S', '1.6 16V 106', None, 1310, 'CONSTRUCTEUR: fiche de l essai ADAC de la Vesta SW (abendzeitung-muenchen.de) : Leergewicht 1310 kg ; autoscout24.de, gamme Vesta 1.6 148 Nm : 1250 a 1310 kg ; meme origine ADAC que la berline (1250)', 'https://www.abendzeitung-muenchen.de/mehr/autoundverkehr/adac-fahrbericht-lada-vesta-sw-kombi-art-451731'),
('Lada', 'Vesta Cross', 'Vesta', 'C', '1.6 16V 106', None, 1280, 'CONSTRUCTEUR: fiche LADA Vesta SW Cross 05/2018 (ladarymco.com) : Unladen weight 1280 a 1350 kg selon version ; auto.ru, SW Cross 1.6 MT 106 ch : 1280 kg ; c est le break, pas la berline Cross ; sans conducteur', 'https://www.ladarymco.com/cars/vesta/sw-cross/print_tth.pdf'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l505"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

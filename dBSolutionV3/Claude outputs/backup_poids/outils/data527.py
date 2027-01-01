LOT="Lot 527 (1er janv. 2027) : UAZ, Ligier, Iran Khodro, Mini, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('UAZ', 'UAZ Hunter', 'Hunter', '1', '2.7 128', None, 1845, 'CONSTRUCTEUR: uaz.ru, manuel Hunter 2016, 315195 (128 hp) : Curb weight 1845 kg ; auto-data.net donne 1770 kg, soit 75 kg de moins ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/Manual_UAZ_Hunter_en.pdf'),
('UAZ', 'UAZ Hunter', 'Hunter', '1', 'Diesel 2.2 114', None, 1890, 'CONSTRUCTEUR: uaz.ru, manuel Hunter 2016, 315148 (113.5 hp) : Curb weight 1890 kg ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/Manual_UAZ_Hunter_en.pdf'),
('UAZ', 'UAZ Patriot', 'Patriot', '1', '2.7 128', None, 2070, 'zr.ru (Za Roulem, aout 2005) et auto.ru (128 ch) : 2070 kg', 'https://www.zr.ru/archive/zr/2005/08/na-skatie-kamiennykh-striemnin'),
('Ligier', 'Myli', 'Myli', '1', 'Électrique Standard 8', None, 371, 'CONSTRUCTEUR: ligier.fr, fiche Myli 11/2023 : en ordre de marche 371 kg (375 en finition haute) ; batterie probablement non comptee', 'https://www.ligier.fr/wp-content/uploads/2023/11/FICHE-ÉQUIP.LIGIER-MYLI-2023.11.01.pdf'),
('Ligier', 'Myli', 'Myli', '1', 'Électrique Étendue 8', None, 371, 'CONSTRUCTEUR: ligier.fr, fiche Myli 11/2023 : en ordre de marche 371 kg, sans distinction de batterie ; auto-data.net 8.28 kWh 371-375 kg', 'https://www.ligier.fr/wp-content/uploads/2023/11/FICHE-ÉQUIP.LIGIER-MYLI-2023.11.01.pdf'),
('Ligier', 'Myli', 'Myli', '1', 'Diesel 0.5 8', None, 425, 'CONSTRUCTEUR: ligier.fr, fiche Myli 11/2023 : Diesel, en ordre de marche 425 kg', 'https://www.ligier.fr/wp-content/uploads/2023/11/FICHE-ÉQUIP.LIGIER-MYLI-2023.11.01.pdf'),
('Ligier', 'JS P4', 'JS P4', '1', '3.7 V6 340', None, 920, 'CONSTRUCTEUR: ligierautomotive.com : Weight 920 kg (version 385 hp) ; 51gt3.com donne aussi 920 kg pour la version 330 hp', 'https://ligierautomotive.com/en/vehicles/sports-prototypes/ligier-js-p4'),
('Mini', 'Convertible', 'F67', '1', 'Cooper C 1.5 163', None, 1375, 'autotijd.be (163 PS) : DIN 1375 kg, EU 1450 kg, soit 75 kg d ecart ; une seule source, coherente avec la Cooper S 1380 de MINI', 'https://autotijd.be/en/weight/mini/cabrio/cooper-c-4923'),
('Iran Khodro', 'Samand', 'Samand', '1', '1.8 99', None, 1220, 'CONSTRUCTEUR: manuel IKCO Samand, page Weights, lu sur manualslib.com : XU7JPL3 1220 kg, plein fait, sans passager', 'https://www.manualslib.com/manual/1214994/Ikco-Samand.html?page=165'),
('Iran Khodro', 'Samand', 'Samand', '1', '1.7 113', None, 1240, 'CONSTRUCTEUR: manuel IKCO Samand, page Weights, lu sur manualslib.com : EF7 essence 1240 kg (GNC 1344)', 'https://www.manualslib.com/manual/1214994/Ikco-Samand.html?page=165'),
('Iran Khodro', 'Dena', 'Dena', '1', '1.7 113', None, 1258, 'Wikipedia (Dena) 1258 kg ; khabarfoori.com : Dena Plus 1258 kg, technique identique a la Dena', 'https://en.wikipedia.org/wiki/IKCO_Dena'),
('Iran Khodro', 'Dena+', 'Dena', '2', '1.7 113', None, 1258, 'khabarfoori.com (Dena Plus) et Wikipedia (page Dena et Dena Plus) : 1258 kg', 'https://en.wikipedia.org/wiki/IKCO_Dena'),
('Iran Khodro', 'Dena+ Turbo', 'Dena', 'T', 'Turbo 1.7 150', None, 1262, 'bama.ir (turbo 5 vitesses) et asriran.com (turbo automatique) : 1262 kg ; zoomit.ir donne 1334 kg', 'https://bama.ir/car-reviews/dena/plus-specs-1207-turbo'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l527"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

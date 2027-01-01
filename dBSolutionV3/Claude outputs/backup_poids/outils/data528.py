LOT="Lot 528 (1er janv. 2027) : UAZ, Lada, Mitsubishi Evo, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('UAZ', 'UAZ Patriot', 'Patriot', '1', '2.7 135', None, 2125, 'CONSTRUCTEUR: uaz.ru, manuel Patriot 2016, UAZ-3163 (134.6 h.p.) : 2125 kg en ordre de marche ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/OM_Patriot_6_(2015)_EN.pdf'),
('UAZ', 'UAZ Patriot', 'Patriot', '1', 'Diesel 2.2 114', None, 2165, 'CONSTRUCTEUR: uaz.ru, manuel Patriot 2016, UAZ-31638 (113.5 h.p.) : 2165 kg en ordre de marche ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/OM_Patriot_6_(2015)_EN.pdf'),
('UAZ', 'UAZ Pickup', 'Pickup', '1', '2.7 135', None, 2135, 'CONSTRUCTEUR: uaz.ru, manuel Patriot 2016, UAZ-23632 (134.6 h.p.) : 2135 kg en ordre de marche ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/OM_Patriot_6_(2015)_EN.pdf'),
('UAZ', 'UAZ Pickup', 'Pickup', '1', 'Diesel 2.2 114', None, 2215, 'CONSTRUCTEUR: uaz.ru, manuel Patriot 2016, UAZ-23638 (113.5 h.p.) : 2215 kg en ordre de marche ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/OM_Patriot_6_(2015)_EN.pdf'),
('UAZ', 'UAZ 452', '452', '1', '2.7 112', None, 2015, 'CONSTRUCTEUR: uaz.ru, manuel SGR 2023, minibus UAZ-220695 (112.2 h.p.) : 2015 kg ; fourgon 374195 1805 kg ; ATTENTION base differente : conducteur compris', 'https://uaz.ru/data/uploads/uaz/originals/manual-sgr-v14.pdf'),
('UAZ', 'UAZ Profi', 'Profi', '1', '2.7 150', None, 1990, 'CONSTRUCTEUR: uaz.ru, manuel Profi 2017, UAZ-236021 4x2 3 places (110 kW) : 1990 kg en ordre de marche ; 4x4 2065 kg ; ATTENTION base differente : conducteur compris', 'https://www.uaz.ru/uploads/docs/en/Manual-UAZ-Profi-en.pdf'),
('Lada', '2107', '2107', '1', '1.5 72', None, 1060, 'vazbook.ru (2107 et 21074) et auto.ru : 1060 kg ; fb.ru ecrit conducteur compris', 'https://vazbook.ru/en/07/2107/main/service/tehnicheskie-harakteristiki-vaz-2107'),
('Lada', '2107', '2107', '1', '1.6 75', None, 1060, 'vazbook.ru (2107 et 21074) et auto.ru : 1060 kg ; fb.ru ecrit conducteur compris', 'https://vazbook.ru/en/07/2107/main/service/tehnicheskie-harakteristiki-vaz-2107'),
('Lada', 'Vesta', 'Vesta', '1', '1.8 16V 122', None, 1230, 'auto-data.net (122 Hp) 1230 kg et Wikipedia 1230-1270 kg ; la 1.6 deja remplie vient d une autre source (1250)', 'https://www.auto-data.net/en/lada-vesta-1.8-122hp-30235'),
('Lada', 'Vesta Cross', 'Vesta', 'C', '1.8 16V 122', None, 1280, 'ladarymco.com, fiche LADA Vesta SW Cross (1.6, 1.8 MT et AMT) : 1280-1350 kg, bas de la fourchette retenu ; auto.ru 1.8 : 1280 kg', 'https://www.ladarymco.com/cars/vesta/sw-cross/print_tth.pdf'),
('Mitsubishi Evo', 'Lancer Evolution', 'X', '1', '2.0 Turbo 295', None, 1560, 'auto-data.net (295 Hp, boite manuelle) 1560 kg et honestjohn.co.uk 1560-1590 kg ; boite TC-SST 1590 ; autoscout24 donne 1600', 'https://www.auto-data.net/de/mitsubishi-lancer-evolution-x-2.0-mivec-295hp-s-awc-44881'),
('Mitsubishi Evo', 'Lancer Evolution', 'X', '1', 'FQ-400 2.0 Turbo 411', None, 1560, 'encycarpedia.com (Evolution X FQ400) 1560 kg et honestjohn.co.uk 1560-1590 kg pour la gamme', 'https://www.encycarpedia.com/top/highest-power-weight-mitsubishis'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l528"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

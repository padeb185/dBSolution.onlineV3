LOT="Lot 521 (1er janv. 2027) : Ferrari, Ford, Chevrolet et Mini, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Chevrolet', 'Silverado', 'T1XX', 'P', '3.0 Duramax 309', 5050, 2291, 'CONSTRUCTEUR: poids officiels Chevrolet 2026 repris par gmauthority.com, Silverado 1500 3.0 LZ0 Crew Cab benne courte 2RM, version la plus legere avec ce moteur', 'https://gmauthority.com/blog/2026/11/all-2027-chevy-silverado-1500-configurations-are-heavier-than-before/'),
('Ferrari', '849 Testarossa', 'F173M', '1', 'Spider 1050', None, 1660, 'concessionnaire Ferrari Beverly Hills (poids a sec) et auto-data.net (1050 Hp) : 1660 kg ; meme base a sec que la berlinette', 'https://ferraribeverlyhills.com/new-vehicles/849-testarossa-spider'),
('Ferrari', 'Luce', 'F244', '1', 'Luce 1050', None, 2260, 'CONSTRUCTEUR: fiche Ferrari reproduite par carscoops.com et par le concessionnaire Ferrari Westlake, 1050 cv : kerb weight 2260 kg, avec options', 'https://www.carscoops.com/2026/05/ferrari-luce-electric-launch/'),
('Ferrari', 'FXX', 'F140', 'C', '6.3 V12 800', None, 1155, 'ultimatespecs.com (800 PS, poids a sec) et Top Gear : 1155 kg a sec', 'https://www.ultimatespecs.com/car-specs/Ferrari/138036/Ferrari-FXX-63-V12.html'),
('Ferrari', '599XX', 'F141', 'C', '6.0 V12 730', None, 1345, 'CONSTRUCTEUR: ferrari.com, 599XX 730 CV : 1345 kg a sec ; Top Gear : 1345 kg a sec', 'https://www.ferrari.com/corse-clienti/599xx'),
('Ferrari', '296 GT3', 'F171', 'C', '3.0 V6 Biturbo 600', None, 1250, 'Goodwood et carsales.com.au, chiffre annonce par Ferrari : 1250 kg sans carburant ni pilote ; la FIA homologue 1275 kg', 'https://api.goodwood.com/grr/race/modern/ferrari-unveils-aggressive-new-296-gt3-racer/'),
('Ferrari', '488 GT3 / GTE', 'F142M', 'C', 'GT3 3.9 V8 Biturbo 600', None, 1260, 'Minimum reglementaire, lu le 01/01/2027 : FIA, Balance of Performance GT World Cup 2023, poids d homologation de la 488 GT3 (EVO 2020) : 1260 kg, hors lest', 'https://www.fia.com/sites/default/files/2023_fia_gt_world_cup_bop_27.10.23.pdf'),
('Ford', 'Focus', 'C346', '2', 'RS 2.3 EcoBoost 350', None, 1524, 'zeperfs.com (350 PS) 1524 kg DIN et 1599 kg EU ; ADAC : 1529 kg', 'https://zeperfs.com/en/fiche5869-ford-focus-iii-rs.htm'),
('Ford', 'Tourneo Custom', 'V710', '1', 'E-Tourneo Custom 218', None, 2525, 'CONSTRUCTEUR: ADAC Herstellerangabe, E-Tourneo Custom 340 L1 BEV Titanium 218 PS (12/2025) : Leergewicht (EU) 2525 kg, PTAC 3290 ; L2 : 2707 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/tourneo-custom/2generation/348699/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l521"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

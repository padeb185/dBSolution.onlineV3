LOT="Lot 530 (1er janv. 2027) : marques americaines, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford USA', 'Explorer', 'U152', '1', '4.6 V8 243', 4099, 1859, 'CONSTRUCTEUR: tableau Base Curb Weight Ford reproduit par ford-trucks.com, Explorer 2002 4.6L automatique 2 roues motrices', 'https://www.ford-trucks.com/?p=2346'),
('Ford USA', 'Escape', 'ZC / ZD', '1', '2.5 173', 3299, 1496, 'CONSTRUCTEUR: fiche technique Ford Escape 2010 reproduite par ford-trucks.com, 2.5 manuelle traction (automatique 3355)', 'https://www.ford-trucks.com/specs/2010-2/2010-escape-specifications/'),
('Ford USA', 'Escape', 'ZC / ZD', '1', '3.0 V6 243', 3421, 1552, 'CONSTRUCTEUR: fiche technique Ford Escape 2010 reproduite par ford-trucks.com, 3.0 V6 traction (4WD 3578)', 'https://www.ford-trucks.com/specs/2010-2/2010-escape-specifications/'),
('Ford USA', 'Ranger', 'NA', '2', '2.5 121', 3085, 1399, 'CONSTRUCTEUR: fiche technique Ford Ranger 2001 reproduite par ford-trucks.com, Regular Cab 2.5L manuelle 4x2', 'https://www.ford-trucks.com/?p=2313'),
('Ford USA', 'Ranger', 'NA', '2', '2.3 145', 3030, 1374, 'CONSTRUCTEUR: guide Ford Ranger 2008 (mai 2007), Regular Cab 4x2 112 in, 2.3L manuelle ; meme valeur sur cars.com', 'https://www.therangerstation.com/forums/attachments/ranger_08bb-pdf.5613/'),
('Ford USA', 'Ranger', 'NA', '2', '4.0 V6 210', 3205, 1454, 'CONSTRUCTEUR: fiche technique Ford Ranger 2001 reproduite par ford-trucks.com, Regular Cab 4.0L SOHC manuelle 4x2', 'https://www.ford-trucks.com/?p=2313'),
('GMC', 'Hummer EV', 'BT1', 'H', 'SUV EV2X 578', 8660, 3928, 'iseecars.com (SUV 2X 2026) et truedelta.com (SUV 2024, toutes versions) : 8660 lb ; moins sur, poids peut-etre commun aux 2X et 3X', 'https://www.iseecars.com/car/2026-gmc-hummer_ev-specs'),
('Buick', 'LaCrosse', 'P2XX', '1', '3.6 V6 314', 3598, 1632, 'truecar.com (Sport Touring FWD 2019, 310 hp) et truedelta.com (2017) : 3598 lb', 'https://www.truecar.com/buick/lacrosse/2019/sport-touring-fwd/specs/'),
('Buick', 'Regal', 'Epsilon II', '1', '2.4 eAssist 185', 3600, 1633, 'kbb.com et cars.com (2013, eAssist 182 hp) 3600 lb, auto123.com 1633 kg', 'https://www.kbb.com/buick/regal/2013/specs/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l530"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

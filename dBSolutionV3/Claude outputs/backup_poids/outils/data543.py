LOT="Lot 543 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('MG', 'MG TF', 'MGF', '1', 'MGF 1.6 112', None, 1060, 'CONSTRUCTEUR: ADAC, fiche MG F 1.6i 09/00-02/02 (112 PS, Herstellerangabe) : 1060 kg EU ; les MGF 1.8 sont a 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mg/f/1generation/352024/'),
('Workhorse', 'W750', 'W750', '1', 'Électrique 204', 9300, 4218, 'CONSTRUCTEUR: Workhorse, fiche W750 annee-modele 2022 (150 kW max) : 9300 lb', 'https://californiahvip.org/wp-content/uploads/2023/11/AL-MY22-Workhorse-CV-W750-Specs.pdf'),
('Maybach', 'Mercedes-Maybach Classe S', 'Z223', '1', 'S 580 503', None, 2310, 'CONSTRUCTEUR: ADAC, fiche Maybach S 580 4MATIC 04/25-01/26 (503 PS, Herstellerangabe) : 2310 kg EU, meme base que la S 580 e', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/s-klasse/223/339773/'),
('BMW', 'Série 7', 'F01', '1', '730i 258', None, 1765, 'CONSTRUCTEUR: BMW, fiche technique 730i valable des 07/2012 (190 kW, 258 ch) : 1765 kg DIN, 1840 kg EU', 'https://www.press.bmwgroup.com/global/article/attachment/T0131447EN/207820'),
('Nissan', 'Armada', 'TA60 / Y62', '1', '5.6 V8 395', 5576, 2529, 'kbb.com et cars.com, Armada 2017 SV 2WD (390 hp) : 5576 lb ; 4WD jusqu a 5963 lb', 'https://www.kbb.com/nissan/armada/2017/specs/'),
('Rolls-Royce', 'Corniche', 'Corniche V', '1', '6.75 V8 Turbo 325', None, 2735, 'topgear.com (325 bhp), carsales.com.au et encycarpedia.com (325 ps) : 2735 kg', 'https://www.topgear.com/car-reviews/rolls-royce/2dr-auto/spec'),
('Abarth', '124 Spider', '348', '1', '124 GT 170', None, 1135, 'carwiki.de, 124 GT (170 PS) : 1135 kg ; auto-data.net : 1060 kg, soit 75 kg d ecart ; base de la 124 Spider voisine conservee', 'https://carwiki.de/abarth-124-spider-technische-daten/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l543"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

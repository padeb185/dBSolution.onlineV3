LOT="Lot 539 (1er janv. 2027) : petites marques, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ruf', 'RGT', '996', '1', '3.6 390', None, 1330, 'supercars.net (RGT 2000) et Wikipedia : 1330 kg', 'https://www.supercars.net/blog/?p=251671'),
('Karma', 'GS-6', 'Revero', '3', 'EREV 543', 5062, 2296, 'cars.com, iseecars.com et edmunds.com (GS-6, 536 hp) : 5062 lb ; thedrive.com : 5043 lb', 'https://www.cars.com/research/karma-gs_6-2021/specs'),
('Karma', 'Gyesera', 'Gyesera', '1', 'EREV 574', 5062, 2296, 'CONSTRUCTEUR: Karma Automotive, dossier de presse Gyesera 08/2025 (566 hp) : 5062 lb', 'https://karmaautomotive.com/wp-content/uploads/2025/08/Gyesera-Press-Kit-08.25.pdf'),
('PGO', 'Speedster II', 'Speedster II', '1', '2.0 S16 136', None, 930, 'automobile-sportive.com (donnees constructeur, 138 ch) et topgear.com : 930 kg', 'https://automobile-sportive.com/guide/pgo/speedster2.php'),
('Gordon Murray Automotive', 'S1 LM', 'S1 LM', '1', '4.3 V12 700', None, 957, 'sportscardigest.com (moins de 957 kg a sec, moins de 986 kg en ordre de marche) et tarantas.news (957 kg) ; ATTENTION base differente de la Le Mans GTR : poids a sec', 'https://sportscardigest.com/overview-gordon-murray-s1-lm/'),
('Gordon Murray Automotive', 'Le Mans GTR', 'Le Mans GTR', '1', '4.0 V12 664', None, 956, 'CONSTRUCTEUR: Gordon Murray Special Vehicles, fiche technique T.56 du 13/08/2025 : moins de 956 kg (moins de 927 kg a sec)', 'https://gordonmurray-production.s3-eu-west-2.amazonaws.com/media/documents/GMSV_Le_Mans_GTR_Technical_Specification.pdf'),
('SAIPA', 'SAIPA Tiba', 'Tiba', '1', '1.5 88', None, 1000, 'fastestlaps.com (88 PS) et hatla2ee.com : 1000 kg ; Wikipedia : 1013 kg', 'https://fastestlaps.com/models/saipa-tiba'),
('SAIPA', 'SAIPA Quick', 'Quick', '1', '1.5 88', None, 1065, 'bama.ir, khodro45.com et zoomit.ir (boite manuelle, 87 hp) : 1065 kg', 'https://www.zoomit.ir/product/saipa-quick-base/'),
('Veritas', 'RS III', 'RS III', '1', '5.0 V10 507', None, 1080, 'kfz-auskunft.de (507 PS) et bimmertoday.de : 1080 kg ; 1170 kg annonces en 2008 pour le V10 de 600 PS', 'https://www.kfz-auskunft.de/news/6932.html'),
('Mercedes-AMG', 'SLS AMG GT3', 'C197', 'C', '6.3 V8 600', None, 1310, 'Poids d homologation FIA GT3-028 : 1310 kg sans lest (Balance de Performance SRO, Blancpain GT Series Asia 2017, specification 2013/2014)', 'https://www.gt-world-challenge-asia.com/documents/team/95/BOP%20Blancpain%20GT%20Series%20Asia%20Tracks%20B%2008052017%20Final.pdf'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l539"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

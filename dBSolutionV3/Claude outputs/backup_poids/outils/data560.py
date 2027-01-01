LOT="Lot 560 (1er janv. 2027) : Volkswagen, Skoda, Saab avant 2000, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Skoda', 'Octavia', '985', '1', '1.1 40', None, 920, 'CONSTRUCTEUR: Skoda Storyboard, Octavia 1959, environ 920 kg donnes pour la gamme, 39 hp pour le 1.1 de base : 920 kg ; poids a vide', 'https://www.skoda-storyboard.com/en/press-kits/classic-days-2026-press-kit/skoda-octavia-1959-1964/'),
('Skoda', 'Felicia', '994', '1', '1.1 50', None, 930, 'CONSTRUCTEUR: Skoda Storyboard, cabriolet Felicia 1961, 50 hp : 930 kg ; poids a vide', 'https://www.skoda-storyboard.com/en/press-releases/five-vintage-skodas-start-hamburg-berlin-klassik/'),
('Skoda', '1000 MB', 'MB', '1', '1000 MB 42', None, 755, 'CONSTRUCTEUR: Skoda Storyboard, 1000 MB ; cette page donne 37 hp, une autre page Skoda donne 42 hp pour le meme moteur 988 cm3 : 755 kg ; poids a vide', 'https://www.skoda-storyboard.com/en/press-releases/skoda-1000-mb-1964-1969-the-revolutionary-change-of-concept/'),
('Skoda', '130 LR', 'Groupe B', '1', '1.3 130', None, 730, 'CONSTRUCTEUR: Skoda Storyboard, 130 LR, 130 hp : 730 kg ; poids a vide', 'https://cdn.skoda-storyboard.com/2026/05/Skoda-130-LR_8e853661.pdf'),
('Volkswagen', 'Polo', '86', '1', '0.9 40', None, 685, 'CONSTRUCTEUR: Volkswagen Newsroom, Polo I de 1975, seul moteur 900 cm3 de 40 PS : 685 kg ; poids a vide', 'https://www.volkswagen-newsroom.com/en/polo-1-1975-1981-19070'),
('Volkswagen', 'Polo', '86C', '1', '1.05 40', None, 770, 'CONSTRUCTEUR: Volkswagen Newsroom, Polo II version de base ; moteur de base 1.05 de 40 PS : 770 kg ; poids a vide', 'https://www.volkswagen-newsroom.com/de/polo-2-19811994-19143'),
('Volkswagen', 'Polo', '6N', '1', '1.0 45', None, 915, 'CONSTRUCTEUR: Volkswagen Newsroom, Polo III ; moteur non precise, valeur attribuee a la version de base : 915 kg ; poids a vide', 'https://www.volkswagen-newsroom.com/de/polo-3-19942001-19147'),
('Volkswagen', 'Jetta', 'A1', '1', '1.1 50', None, 805, 'CONSTRUCTEUR: Volkswagen Newsroom, Jetta I ; moteur non precise, valeur attribuee a la version de base : 805 kg ; poids a vide', 'https://www.volkswagen-newsroom.com/de/jetta-1-19791984-19640'),
('Volkswagen', 'Jetta', 'A2', '1', '1.3 55', None, 910, 'CONSTRUCTEUR: Volkswagen Newsroom, Jetta II ; moteur non precise, valeur attribuee a la version de base : 910 kg ; poids a vide', 'https://www.volkswagen-newsroom.com/de/jetta-2-19841992-19643'),
('Saab', '92', '92', '1', '0.76 2T 25', None, 805, 'DEUX SOURCES: saabmuseum.com (site de passionnes) et autozine.org, Saab 92, 25 hp : 805 kg ; poids a vide', 'https://www.saabmuseum.com/92/techspec.html'),
('Saab', '93', '93', '1', '0.75 2T 33', None, 810, 'DEUX SOURCES: saabmuseum.com (site de passionnes) et autozine.org, Saab 93, 33 hp ; Wikipedia donne 787 kg : 810 kg ; poids a vide', 'https://www.saabmuseum.com/93/techspec.html'),
('Saab', '96', '96', '1', '0.84 2T 38', None, 813, 'DEUX SOURCES: saabmuseum.com (site de passionnes) et autozine.org, Saab 96, 38 hp ; auto-data.net donne 803 kg : 813 kg ; poids a vide', 'https://www.saabmuseum.com/96/techspec.html'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l560"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

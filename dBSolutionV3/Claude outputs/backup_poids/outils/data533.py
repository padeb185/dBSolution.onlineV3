LOT="Lot 533 (1er janv. 2027) : Saab, Abarth, Moskvitch, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Saab', '9-2X', 'I', '1', 'Linear 2.5 167', 3070, 1393, 'kbb.com, cars.com et iseecars.com (Linear 2005, manuelle) : 3070 lb', 'https://www.kbb.com/saab/9-2x/2005/specs/'),
('Saab', '9-2X', 'I', '1', 'Aero 2.0 Turbo 230', 3179, 1442, 'kbb.com et cars.com (Aero 2005) : 3179 lb', 'https://www.kbb.com/saab/9-2x/2005/specs/'),
('Saab', '9-2X', 'I', '1', '2.5i 175', 3091, 1402, 'kbb.com, cars.com et iseecars.com (2.5i 2006) : 3091 lb', 'https://www.kbb.com/saab/9-2x/2006'),
('Saab', '9-2X', 'I', '1', 'Aero 2.5 Turbo 233', 3208, 1455, 'kbb.com, edmunds.com et iseecars.com (Aero 2006, 230 hp) : 3208 lb', 'https://www.kbb.com/saab/9-2x/2006'),
('Saab', '9-7X', 'I', '1', '4.2i 294', 4720, 2141, 'edmunds.com et iseecars.com (4.2i 2006, 290 hp) : 4720 lb ; cars.com : 4770 lb pour 2005', 'https://www.edmunds.com/saab/9-7x/2006/trims'),
('Saab', '9-7X', 'I', '1', '5.3i V8 304', 4781, 2169, 'edmunds.com et iseecars.com (5.3i 2006, 300 hp) : 4781 lb', 'https://www.edmunds.com/saab/9-7x/2006/trims'),
('Saab', '9-7X', 'I', '2', '4.2i 289', 4720, 2141, 'edmunds.com (4.2i 2009, 285 hp), iseecars.com et truedelta.com (2008) : 4720 lb', 'https://www.edmunds.com/saab/9-7x/2009/trims'),
('Saab', '9-7X', 'I', '2', '5.3i V8 304', 4781, 2169, 'edmunds.com (5.3i 2009, 300 hp) et iseecars.com (2008) : 4781 lb', 'https://www.edmunds.com/saab/9-7x/2009/trims'),
('Abarth', '500 / 595 / 695', '312', '2', '695 75° Anniversario 180', None, 1065, 'CONSTRUCTEUR: ADAC (Herstellerangabe), 695 75th Anniversario, 180 PS : 1065 kg EU ; moins sur : ADAC donne 1145 kg pour la 595 Competizione 180', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/abarth/500-595-695/1generation-facelift/332717/'),
('Moskvitch', 'Moskvitch 5', '5', '1', '1.5 Turbo 150', None, 1440, 'auto.ru (1.5 MT 150 ch) et auto-data.net (1.5 150 Hp) : 1440 kg', 'https://www.auto-data.net/en/moskvich-5-1.5-150hp-58198'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l533"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

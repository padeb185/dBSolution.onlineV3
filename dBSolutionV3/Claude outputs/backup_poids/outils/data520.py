LOT="Lot 520 (1er janv. 2027) : Chevrolet, GMC et Renault, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Chevrolet', 'Silverado', 'T1XX', 'P', '5.3 V8 360', 4590, 2082, 'CONSTRUCTEUR: fiche Chevrolet 2025 reproduite par un concessionnaire (autonationchevroletairport.com), cabine simple benne 6 pi 6 po, 2RM ; meme tableau que la 2.7 (4410 lb)', 'https://autonationchevroletairport.com/2025-chevy-silverado-1500'),
('Chevrolet', 'Silverado', 'T1XX', 'P', '6.2 V8 426', 5250, 2381, 'CONSTRUCTEUR: fiche Chevrolet 2025 reproduite par un concessionnaire (autonationchevroletairport.com), Crew Cab benne courte 4RM, seule carrosserie indiquee pour ce moteur', 'https://autonationchevroletairport.com/2025-chevy-silverado-1500'),
('Chevrolet', 'Silverado EV', 'BT1', '1', 'WT 517', 8532, 3870, 'Wikipedia (version 4WT, grande batterie) et iseecars.com (2026) ; theautopian.com donne 8568 lb pour la 4WT', 'https://en.wikipedia.org/wiki/Chevrolet_Silverado_EV'),
('GMC', 'Sierra 1500', 'T1XX', '1', '2.7 Turbo 314', 4440, 2014, 'CONSTRUCTEUR: poids officiels GMC 2026 repris par gmauthority.com, Sierra 1500 2.7 L3B cabine simple benne standard 2RM', 'https://gmauthority.com/blog/2026/09/every-2027-gmc-sierra-1500-configuration-is-heavier-than-before/'),
('GMC', 'Sierra 1500', 'T1XX', '1', '5.3 V8 360', 4650, 2109, 'CONSTRUCTEUR: poids officiels GMC 2026 repris par gmauthority.com, Sierra 1500 5.3 L84 cabine simple benne longue 2RM', 'https://gmauthority.com/blog/2026/09/every-2027-gmc-sierra-1500-configuration-is-heavier-than-before/'),
('GMC', 'Sierra 1500', 'T1XX', '1', '6.2 V8 426', 5350, 2427, 'CONSTRUCTEUR: poids officiels GMC 2026 repris par gmauthority.com, Sierra 1500 6.2 L87 Crew Cab benne courte 4RM, version la plus legere avec ce moteur', 'https://gmauthority.com/blog/2026/09/every-2027-gmc-sierra-1500-configuration-is-heavier-than-before/'),
('GMC', 'Sierra 1500', 'T1XX', '1', '3.0 Duramax 309', 5130, 2327, 'CONSTRUCTEUR: poids officiels GMC 2026 repris par gmauthority.com, Sierra 1500 3.0 LZ0 Crew Cab benne courte 2RM, version la plus legere avec ce moteur', 'https://gmauthority.com/blog/2026/09/every-2027-gmc-sierra-1500-configuration-is-heavier-than-before/'),
('Renault', 'Mégane', 'Z', '1', '1.5 dCi 85', None, 1215, 'auto-selection.com 1215 kg (sans conducteur) et largus.fr 1290 kg (avec conducteur) : 75 kg d ecart exact, PTAC 1743', 'https://www.auto-selection.com/fiche-technique/renault/megane/2009/15-dci-85ch-business-eco2-1008014'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l520"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 507 (1er janv. 2027) : Rivian et Mahindra, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Rivian', 'R1S', 'R1S Gen 2', '1', 'Tri-Motor Max 862', 6826, 3096, 'Catalogues tiers concordants : cars.com, R1S 2026 Tri Motor Max Pack 850 hp, base curb weight 6826 lb (lu le 01/01/2027) ; iseecars.com 6812 lb (releve du lot 451, batterie non precisee)', 'https://www.cars.com/research/rivian-r1s-2026/specs/479102/'),
('Rivian', 'R1S', 'R1S Gen 2', '1', 'Quad-Motor Max 1039', 6824, 3095, 'Catalogues tiers concordants : cars.com, R1S 2026 Quad Motor Max Pack, base curb weight 6824 lb (lu le 01/01/2027) ; iseecars.com 6808 lb (releve du lot 451, batterie non precisee)', 'https://www.cars.com/research/rivian-r1s-2026/specs/479104/'),
('Mahindra', 'Bolero Classic', 'Bolero', '1', 'Diesel 2.5 63', None, 1615, 'Catalogues tiers concordants, lus le 01/01/2027 : cardekho.com, Bolero 2001-2011, 2523 cm3, 63 HP, 1615 kg ; maxabout.com, Bolero DI et SLX 2WD 63 bhp, 1615 kg ; kerb weight, conducteur non mentionne', 'https://www.cardekho.com/mahindra/mahindra-bolero-2001-2010-specifications.htm'),
('Mahindra', 'XUV500', 'XUV500', '1', '2.2 mHawk 140', None, 1786, 'Catalogues tiers concordants, lus le 01/01/2027 : carexpert.com.au, XUV500 2012 diesel manuelle 2 roues motrices, 1786 kg (tare 1735) ; 91wheels.com 1785 kg (version non precisee) ; la 4 roues motrices 2012 est a 1861 kg ; kerb weight, conducteur non mentionne', 'https://www.carexpert.com.au/mahindra/xuv500/2012-2-2l-suv-fwd-diesel-manual-jo88aaff20120614'),
('Mahindra', 'Scorpio-N', 'Scorpio-N', '1', '2.0 mStallion 203', None, 1880, 'Catalogues tiers concordants, lus le 01/01/2027 : 91wheels.com et cars24.com, Scorpio-N essence 1997 cm3 manuelle, 1880 kg ; kerb weight, conducteur non mentionne', 'https://www.91wheels.com/car/mahindra/scorpio/specifications'),
('Mahindra', 'XUV 3XO', 'XUV 3XO', '1', '1.2 TCMPFi 111', None, 1392, "Catalogues australiens, lus le 01/01/2027 : carexpert.com.au, AX5 L automatique, kerb weight 1392 kg (tare 1368) ; carsales.com.au, AX5 L, tare 1391 kg ; ATTENTION boite automatique, la manuelle d'entree de gamme n'est pas documentee ; kerb weight, conducteur non mentionne", 'https://www.carexpert.com.au/mahindra/xuv3xo/exterior-and-dimensions'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l507"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 531 (1er janv. 2027) : marques americaines, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford USA', 'Excursion', 'Excursion', '1', 'Diesel 7.3 V8 254', 7237, 3283, 'CONSTRUCTEUR: fiche technique Ford Excursion 2000 reproduite par ford-trucks.com, 7.3L V8 Diesel 4x2 (4x4 7688)', 'https://www.ford-trucks.com/specs/2000_excursion_1.html'),
('Ford USA', 'Excursion', 'Excursion', '1', 'Diesel 6.0 V8 330', 7197, 3265, 'CONSTRUCTEUR: fiche technique Ford Excursion 2004 reproduite par ford-trucks.com, 6.0L 4x2, meme valeur sur cars.com (fiche 2003 : 7234)', 'https://www.ford-trucks.com/specs/2004-2/2004-ford-excursion-specifications/'),
('Ford USA', 'Escort', 'NA', '2', '2.0 111', 2468, 1119, 'kbb.com (berline 2001, 110 hp), cars.com et edmunds.com (LX 1999) : 2468 lb', 'https://www.kbb.com/ford/escort/2001/specs/'),
('Ford USA', 'Escape', 'ZA / ZB', '1', '2.0 132', 2991, 1357, 'fiche Ford Escape 2002 reproduite par ford-trucks.com (4x2, moteur non precise) et edmunds.com (XLT 2001, 2.0, 130 hp) : 2991 lb', 'https://www.ford-trucks.com/?p=2332'),
('Mercury', 'Mystique', 'CDW27', '1', '2.0 127', 2808, 1274, 'cars.com (GS 1997) 2808 lb et kbb.com (1998) 2807 lb ; kbb.com donne 2831 lb pour 1997', 'https://www.cars.com/research/mercury-mystique-1997/specs/'),
('Mercury', 'Mariner', 'Mariner', '1', 'Hybrid 2.3 157', 3787, 1718, 'cars.com (2006) et edmunds.com (2007, 155 hp) : 3787 lb, 4 roues motrices', 'https://www.edmunds.com/mercury/mariner-hybrid/2007/features-specs/?sub=suv'),
('Buick', 'Century', 'W-body', '1', '3.1 V6 162', 3335, 1513, 'kbb.com et iseecars.com (Custom 1998, 160 hp) 3335 lb, cars.com 3340 lb', 'https://www.kbb.com/buick/century/1998/specs'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l531"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

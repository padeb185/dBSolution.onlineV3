LOT="Lot 634 (1er janv. 2027) : Porsche 914, Saab 90 et 900, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Porsche', '914', '914', '1', '914/4 1.7 80', None, 940, 'ADAC Herstellerangabe, 914/4 80 PS 1969-1972, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/914/1generation/282142/'),
('Porsche', '914', '914', '1', '914/4 1.8 85', None, 950, 'ADAC Herstellerangabe, 914 1.8 85 PS 1973-1975, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/914/1generation/282143/'),
('Porsche', '914', '914', '1', '914/4 2.0 100', None, 950, 'ADAC Herstellerangabe, 914 2.0 100 PS 1972-1975, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/914/1generation/282144/'),
('Porsche', '914', '914', '1', '914/6 2.0 110', None, 990, 'ADAC Herstellerangabe, 914/6 110 PS 1969-1972, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/914/1generation/282145/'),
('Saab', '90', '90', '1', '2.0 100', None, 1120, 'ADAC Herstellerangabe, 90 2.0 100 PS 1984-1987, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/90/1generation/268091/'),
('Saab', '900', '900 classique', '1', 'Turbo 16 2.0 160', None, 1265, 'ADAC Herstellerangabe, 900 2.0i Turbo 16 Kat. 160 PS 3 portes 1986-1991, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/900/1generation-facelift/260845/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l634"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

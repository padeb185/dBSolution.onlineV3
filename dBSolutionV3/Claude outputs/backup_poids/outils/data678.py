LOT="Lot 678 (1er janv. 2027) : Ford Taunus P2 et G93A, MG Metro et Montego Turbo, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford', 'Taunus 17M', 'P2', '1', '1.7 60', None, 1016, 'ADAC Herstellerangabe, Taunus 17M 1.7 2 portes 60 PS 1957-1960, boite manuelle, Leergewicht (EU) : 1016 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus-17m-20m-26m/p2/348445/'),
('Ford', 'Taunus', 'G93A', '1', '1.2 34', None, 900, 'ADAC Herstellerangabe, Taunus Standard 34 PS 1948-1950, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/taunus/g93a/352865/'),
('MG', 'MG Metro', 'Metro', '1', '1.3 72', None, 806, 'ADAC Herstellerangabe, Austin Metro 1300 MG 71 PS 3 portes 1982-1985, boite manuelle, Leergewicht (EU) : 806 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/austin/metro/1generation/269038/'),
('MG', 'Maestro / Montego', 'LM10 / LM11', '1', 'Montego Turbo 2.0 Turbo 150', None, 1106, 'ADAC Herstellerangabe, Austin Montego 2.0 Turbo MG 150 PS 1986-1987, boite manuelle, Leergewicht (EU) : 1106 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/austin/montego/1generation/269017/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l678"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

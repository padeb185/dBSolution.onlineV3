LOT="Lot 696 (1er janv. 2027) : Ford Probe et Explorer vendus en Allemagne, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford USA', 'Probe', 'Probe', '1', 'GT 2.2 Turbo 147', None, 1338, 'ADAC Herstellerangabe, Probe GT 147 PS, version europeenne 1990-1993, boite manuelle, Leergewicht (EU) : 1338 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/probe/i/255502/'),
('Ford USA', 'Probe', 'Probe', '2', 'GT 2.5 V6 166', None, 1280, 'ADAC Herstellerangabe, Probe 2.5 V6 24V 165 PS (ecart de puissance accepte), version europeenne 1993-1994, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/probe/ii/255500/'),
('Ford USA', 'Explorer', 'UN46', '1', '4.0 V6 208', None, 2043, 'ADAC Herstellerangabe, Explorer 4.0 Automatik 205 PS (ecart de puissance accepte), version europeenne 5 portes 1996-1998, boite automatique (seule listee), Leergewicht (EU) : 2043 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/explorer/ii/984673/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l696"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

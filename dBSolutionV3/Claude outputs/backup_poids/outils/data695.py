LOT="Lot 695 (1er janv. 2027) : Opel Kapitan P2, Toyota Starlet P6, Mercedes E 240, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Kapitän', 'Kapitän', '1', '2.6 90', None, 1340, 'ADAC Herstellerangabe, Kapitan P2 2.6 90 PS 1959-1963, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/kapitaen/p2/346431/'),
('Toyota', 'Starlet', 'P60-P90', '1', '1.0 47', None, 735, 'ADAC Herstellerangabe, Starlet 1.0 3 portes 45 PS (ecart de puissance accepte) 1979-1980, boite manuelle, Leergewicht (EU) : 735 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/toyota/starlet/p6/267978/'),
('Mercedes-Benz', 'Classe E', 'W210', '1', 'E 240 170', None, 1500, 'ADAC Herstellerangabe, E 240 Classic 170 PS 1997-1999, boite manuelle, Leergewicht (EU) : 1500 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/e-klasse/210/253381/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l695"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

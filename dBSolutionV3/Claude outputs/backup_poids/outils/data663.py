LOT="Lot 663 (1er janv. 2027) : Mitsubishi Tredia et Cordia, Porsche 911 E 2.4, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mitsubishi', 'Tredia / Cordia', 'A210', '1', 'Tredia 1.6 75', None, 930, 'ADAC Herstellerangabe, Tredia 1600 GLS 75 PS 1982-1985, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/tredia/1generation/259060/'),
('Mitsubishi', 'Tredia / Cordia', 'A210', '1', 'Cordia 1.8 90', None, 985, 'ADAC Herstellerangabe, Cordia 1800 GSL 90 PS 1986, boite manuelle, Leergewicht (EU) : 985 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/cordia/1generation/259064/'),
('Porsche', '911', '901', '3', '911 E 2.4 165', None, 1075, 'ADAC Herstellerangabe, 911 Coupe 2.4 E 165 PS 1972-1973, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/urmodell/282167/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l663"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

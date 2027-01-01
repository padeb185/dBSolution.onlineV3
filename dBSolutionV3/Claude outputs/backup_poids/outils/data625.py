LOT="Lot 625 (1er janv. 2027) : Volvo 440, 960, 340, 240, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volvo', '440 / 460', '400', '1', '440 2.0 110', None, 1066, 'ADAC Herstellerangabe, 440 2.0i 109 PS 5 portes 1993-1996, boite manuelle, Leergewicht (EU) : 1066 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/440-460-480/1generation-facelift/960284/'),
('Volvo', '940 / 960', '900', '1', '960 2.9 204', None, 1515, 'ADAC Herstellerangabe, 960 3.0 24V Automatik 2922 cm3 204 PS 1994-1996, boite automatique, Leergewicht (EU) : 1515 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/940-960/1generation-facelift/951425/'),
('Volvo', '340 / 360', '300', '1', '343 / 345 1.4 70', None, 925, 'ADAC Herstellerangabe, 340 1.4 Basis 71 PS 3 portes 1985-1986, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/340-360/1generation/261001/'),
('Volvo', '340 / 360', '300', '1', '340 1.6 D 54', None, 1010, 'ADAC Herstellerangabe, 340 1.6 Diesel DL 54 PS 5 portes 1985-1989, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/340-360/1generation/260995/'),
('Volvo', '240', '240', '1', '240 2.3 116', None, 1340, 'ADAC Herstellerangabe, 240 2.3 Kat. GL Classic 116 PS 1989-1992, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/240/1generation/261039/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l625"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

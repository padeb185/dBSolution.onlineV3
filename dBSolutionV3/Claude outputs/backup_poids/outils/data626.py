LOT="Lot 626 (1er janv. 2027) : Volvo 264, 164, 66, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Volvo', '260', '260', '1', '264 2.7 140', None, 1395, 'ADAC Herstellerangabe, 264 2.7 GL 140 PS 1974-1978, boite manuelle, Leergewicht (EU) : 1395 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/264-265-262/1generation/268627/'),
('Volvo', '260', '260', '1', '264 2.8 155', None, 1410, 'ADAC Herstellerangabe, 264 2.9 GL 2849 cm3 155 PS 1980-1982, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/264-265-262/1generation/268636/'),
('Volvo', '164', '164', '1', '164 3.0 130', None, 1380, 'ADAC Herstellerangabe, 164 130 PS 1968-1973, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/164/1generation/283609/'),
('Volvo', '164', '164', '1', '164 E 3.0 160', None, 1380, 'ADAC Herstellerangabe, 164 E 160 PS 1971-1974, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/164/1generation/283610/'),
('Volvo', '66', '66', '1', '1.3 57', None, 815, 'ADAC Herstellerangabe, 66 1.3 GL Variomatic 57 PS 2 portes 1975-1980, boite automatique a variation continue, Leergewicht (EU) : 815 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/66/1generation/268625/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l626"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

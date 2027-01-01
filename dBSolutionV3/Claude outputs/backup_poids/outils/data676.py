LOT="Lot 676 (1er janv. 2027) : Maserati Biturbo, Karif, Quattroporte III, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Maserati', 'Biturbo', 'AM331', '1', '2.8 V6 Biturbo 225', None, 1287, 'ADAC Herstellerangabe, Biturbo 430 Kat. 225 PS berline 4 portes 1988-1992, boite manuelle, Leergewicht (EU) : 1287 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/maserati/biturbo/1generation/267337/'),
('Maserati', 'Karif', 'AM337', '1', '2.8 V6 Biturbo 285', None, 1346, 'ADAC Herstellerangabe, Karif 285 PS 1988-1992, boite manuelle, Leergewicht (EU) : 1346 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/maserati/karif/1generation/266972/'),
('Maserati', 'Quattroporte III', 'AM330', '1', '4.2 V8 255', None, 1950, 'ADAC Herstellerangabe, Quattroporte 4200 256 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/maserati/quattroporte/iii/266968/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l676"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

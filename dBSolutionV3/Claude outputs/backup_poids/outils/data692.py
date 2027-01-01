LOT="Lot 692 (1er janv. 2027) : Mercedes W123 et W124, ADAC (les voisines viennent des archives du constructeur), sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mercedes-Benz', 'Classe E', 'W123', '1', '230 109', None, 1350, 'ADAC Herstellerangabe, 230 109 PS 1976-1980, boite manuelle, Leergewicht (EU) : 1350 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/123/1generation/262257/'),
('Mercedes-Benz', 'Classe E', 'W124', '2', '230 E 132', None, 1360, 'ADAC Herstellerangabe, 230 E Kat. 132 PS 1989-1992, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift/254241/'),
('Mercedes-Benz', 'Classe E', 'W124', '2', '200 D 75', None, 1340, 'ADAC Herstellerangabe, 200 D 75 PS 1989-1993, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift/254243/'),
('Mercedes-Benz', 'Classe E', 'W124', '2', '300 D 113', None, 1450, 'ADAC Herstellerangabe, 300 D 113 PS 1990-1993, boite manuelle, Leergewicht (EU) : 1450 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift/284494/'),
('Mercedes-Benz', 'Classe E', 'W124', '3', 'E 200 136', None, 1360, 'ADAC Herstellerangabe, E 200 136 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift-2/952484/'),
('Mercedes-Benz', 'Classe E', 'W124', '3', 'E 220 150', None, 1370, 'ADAC Herstellerangabe, E 220 150 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift-2/952485/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l692"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

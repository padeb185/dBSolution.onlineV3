LOT="Lot 645 (1er janv. 2027) : Mitsubishi Eclipse, Sigma, Honda Civic, Accord, Prelude, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mitsubishi', 'Eclipse', 'D2', '1', '2.0 146', None, 1320, 'ADAC Herstellerangabe, Eclipse 2000-16V GS 146 PS 1995-1996, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/eclipse/2generation/259049/'),
('Mitsubishi', 'Sigma', 'F10', '1', '3.0 V6 205', None, 1579, 'ADAC Herstellerangabe, Sigma 3.0 V6-24 205 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1579 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mitsubishi/sigma/1generation/259072/'),
('Honda', 'Civic', 'EG', '1', '1.3 75', None, 925, 'ADAC Herstellerangabe, Civic 1.3i Basic 75 PS 3 portes 1994-1995, boite manuelle, Leergewicht (EU) : 925 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/5generation/281578/'),
('Honda', 'Civic', 'EG', '1', '1.5 90', None, 948, 'ADAC Herstellerangabe, Civic 1.5i 90 PS 3 portes 1991-1995, boite manuelle, Leergewicht (EU) : 948 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/5generation/258563/'),
('Honda', 'Civic', 'EG', '1', '1.6 VTEC 125', None, 985, 'ADAC Herstellerangabe, Civic 1.6 ESi 125 PS 3 portes 1991-1995, boite manuelle, Leergewicht (EU) : 985 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/5generation/258565/'),
('Honda', 'Civic', 'EG', '1', 'VTi 1.6 160', None, 1080, 'ADAC Herstellerangabe, Civic 1.6 VTi 160 PS 3 portes 1991-1995, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/civic/5generation/258566/'),
('Honda', 'Accord', 'CE', '1', '2.0 131', None, 1295, 'ADAC Herstellerangabe, Accord 2.0i S 131 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1295 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/accord/5generation/258621/'),
('Honda', 'Prelude', 'BB1', '1', '2.0 133', None, 1295, 'ADAC Herstellerangabe, Prelude 2.0i-16 133 PS 1992-1997, boite manuelle, Leergewicht (EU) : 1295 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/prelude/4generation/258634/'),
('Honda', 'Prelude', 'BB1', '1', '2.2 VTEC 185', None, 1305, 'ADAC Herstellerangabe, Prelude 2.2i VTEC 185 PS 1993-1997, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/honda/prelude/4generation/258637/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l645"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

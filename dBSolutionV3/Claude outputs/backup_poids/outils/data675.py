LOT="Lot 675 (1er janv. 2027) : Lamborghini Countach, 350 GT, 400 GT, Ferrari 250 GT et 400 GT, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Lamborghini', 'Countach', 'Countach', '1', 'LP400 3.9 V12 375', None, 1275, 'ADAC Herstellerangabe, Countach LP400 375 PS 1974-1978, boite manuelle, Leergewicht (EU) : 1275 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/countach/1generation/260911/'),
('Lamborghini', 'Countach', 'Countach', '1', 'LP500 S 4.8 V12 375', None, 1365, 'ADAC Herstellerangabe, Countach LP500S 375 PS 1982-1985, boite manuelle, Leergewicht (EU) : 1365 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/countach/1generation-facelift/260907/'),
('Lamborghini', 'Countach', 'Countach', '1', '5000 Quattrovalvole 5.2 V12 455', None, 1490, 'ADAC Herstellerangabe, Countach LP5000S QV 455 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1490 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/countach/1generation-facelift-2/260908/'),
('Lamborghini', '350 GT', '350 GT', '1', '3.5 V12 280', None, 1210, 'ADAC Herstellerangabe, 350 GT 280 PS 1964-1967, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/350-gt/1generation/284045/'),
('Lamborghini', '400 GT', '400 GT', '1', '3.9 V12 320', None, 1380, 'ADAC Herstellerangabe, 400 GT 320 PS 1965-1968, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/400-gt/1generation/284044/'),
('Ferrari', '400', '400', '1', '400 GT 340', None, 1880, 'ADAC Herstellerangabe, 400 GT Automatik 340 PS 1976-1979, boite automatique, Leergewicht (EU) : 1880 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ferrari/400-gt/1generation/266657/'),
('Ferrari', '250 GT', '250', '1', 'GT 2+2 240', None, 1280, 'ADAC Herstellerangabe, 250 GT 2+2 240 PS 1960-1963, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ferrari/250-gt-2plus2/1generation/350467/'),
('Ferrari', '250 GT', '250', '1', 'Coupé Pinin Farina 240', None, 1050, 'ADAC Herstellerangabe, 250 GT Coupe 240 PS 1958-1960, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ferrari/250-gt-coupe/1generation/350472/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l675"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

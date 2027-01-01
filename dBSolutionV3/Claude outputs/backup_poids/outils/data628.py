LOT="Lot 628 (1er janv. 2027) : Lancia Y10, Delta, Prisma, Beta, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Lancia', 'Y10', '156', '1', 'Fire 1.0 45', None, 780, 'ADAC Herstellerangabe, Y10 1.0 fire 44 PS 1985-1986, boite manuelle, Leergewicht (EU) : 780 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/y10/156/258334/'),
('Lancia', 'Y10', '156', '1', 'Turbo 1.05 85', None, 790, 'ADAC Herstellerangabe, Y10 1.1 turbo 1049 cm3 85 PS 1985-1986, boite manuelle, Leergewicht (EU) : 790 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/y10/156/258327/'),
('Lancia', 'Delta', '831', '1', '1.9 TD 80', None, 1060, 'ADAC Herstellerangabe, Delta 1900 tds 80 PS 1986-1989, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/delta/831-facelift/258382/'),
('Lancia', 'Prisma', '831 AB', '1', '1.5 85', None, 940, 'ADAC Herstellerangabe, Prisma 1500 85 PS 1983-1986, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/prisma/831/258413/'),
('Lancia', 'Prisma', '831 AB', '1', '1.6 105', None, 975, 'ADAC Herstellerangabe, Prisma 1600 105 PS 1983-1986, boite manuelle, Leergewicht (EU) : 975 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/prisma/831/258415/'),
('Lancia', 'Prisma', '831 AB', '1', '1.9 TD 80', None, 1045, 'ADAC Herstellerangabe, Prisma 1900 Turbo DS 80 PS 1985-1986, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/prisma/831/258416/'),
('Lancia', 'Beta', '828', '1', '1.3 82', None, 1075, 'ADAC Herstellerangabe, Beta Berlina 1300 82 PS 1974-1975, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/beta/828/264149/'),
('Lancia', 'Beta', '828', '1', '1.4 90', None, 1075, 'ADAC Herstellerangabe, Beta Berlina 1400 90 PS 1973-1974, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/beta/828/264150/'),
('Lancia', 'Beta', '828', '1', '1.6 100', None, 1085, 'ADAC Herstellerangabe, Beta Berlina 1600 100 PS 1972-1975, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/beta/828/264151/'),
('Lancia', 'Beta', '828', '1', '1.8 110', None, 1095, 'ADAC Herstellerangabe, Beta Berlina 1800 110 PS 1972-1975, boite manuelle, Leergewicht (EU) : 1095 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/beta/828/264152/'),
('Lancia', 'Beta', '828', '1', '2.0 119', None, 1100, 'ADAC Herstellerangabe, Beta Berlina 2000 120 PS 1976-1978, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lancia/beta/828-facelift/264147/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l628"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

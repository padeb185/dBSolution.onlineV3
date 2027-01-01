LOT="Lot 673 (1er janv. 2027) : Hansa 1100, Alpine V6 et A610, Lamborghini Miura SV et Jalpa, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Hansa', '1100', '1100 (1958)', '1', '1.1 40', None, 900, 'ADAC Herstellerangabe, Hansa 1100 40 PS 1958-1959, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hansa/1100/1generation/349496/'),
('Hansa', '1100', '1100 (1958)', '1', 'TS 1.1 55', None, 940, 'ADAC Herstellerangabe, Hansa 1100 55 PS 1958-1959, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/hansa/1100/1generation/349498/'),
('Alpine', 'A610', 'D502', '1', 'A610 Turbo 250', None, 1420, 'ADAC Herstellerangabe, A610 Turbo 250 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1420 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpine/a610/1generation/961598/'),
('Alpine', 'V6 GT / V6 Turbo', 'D501', '1', 'V6 GT 160', None, 1110, 'ADAC Herstellerangabe, V6 GT 160 PS 1985-1991, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpine/renault-alpine-v6-gt-turbo/1generation/267602/'),
('Alpine', 'V6 GT / V6 Turbo', 'D501', '1', 'V6 Turbo 200', None, 1180, 'ADAC Herstellerangabe, V6 Turbo 200 PS 1985-1991, boite manuelle, Leergewicht (EU) : 1180 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpine/renault-alpine-v6-gt-turbo/1generation/267601/'),
('Alpine', 'V6 GT / V6 Turbo', 'D501', '1', 'V6 Turbo catalysé 185', None, 1205, 'ADAC Herstellerangabe, V6 Turbo Kat. 185 PS 1987-1991, boite manuelle, Leergewicht (EU) : 1205 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpine/renault-alpine-v6-gt-turbo/1generation/286165/'),
('Lamborghini', 'Miura', 'Miura', '1', 'P400 SV 3.9 V12 385', None, 1305, 'ADAC Herstellerangabe, Miura P400 SV 385 PS 1971-1974, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/miura/1generation/266478/'),
('Lamborghini', 'Jalpa', 'Jalpa', '1', '3.5 V8 255', None, 1499, 'ADAC Herstellerangabe, Jalpa P350 255 PS 1982-1988, boite manuelle, Leergewicht (EU) : 1499 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lamborghini/jalpa/1generation/284037/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l673"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

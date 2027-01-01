LOT="Lot 611 (1er janv. 2027) : Citroen GSA, Visa, 2CV, Dyane, SM, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Citroën', 'GS', 'G', '2', '1.1 57', None, 955, 'ADAC Herstellerangabe, GSA Special 1130 cm3 57 PS 1980-1981, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/gs-gsa/1generation-facelift/266933/'),
('Citroën', 'Visa', 'VD', '2', '652 34', None, 735, 'ADAC Herstellerangabe, Visa 652 cm3 34 PS 1985-1988, boite manuelle, Leergewicht (EU) : 735 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/visa/1generation-facelift/262556/'),
('Citroën', 'Visa', 'VD', '2', '1.1 50', None, 800, 'ADAC Herstellerangabe, Visa L 1124 cm3 50 PS 1981-1983, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/visa/1generation-facelift/262545/'),
('Citroën', 'Visa', 'VD', '2', 'GT 1.4 80', None, 830, 'ADAC Herstellerangabe, Visa GT 80 PS 1981-1985, boite manuelle, Leergewicht (EU) : 830 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/visa/1generation-facelift/262547/'),
('Citroën', 'Visa', 'VD', '2', '1.7 D 60', None, 890, 'ADAC Herstellerangabe, Visa 17D Crystal 60 PS 1987, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/visa/1generation-facelift/262560/'),
('Citroën', '2CV', '2CV', '3', '2CV4 435 24', None, 560, 'ADAC Herstellerangabe, 2CV 4 Special 23 PS 1976-1978, boite manuelle, Leergewicht (EU) : 560 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/2cv/1generation/262569/'),
('Citroën', '2CV', '2CV', '3', '2CV6 602 29', None, 560, 'ADAC Herstellerangabe, 2CV 6 28 PS 1971-1975, boite manuelle, Leergewicht (EU) : 560 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/2cv/1generation/262567/'),
('Citroën', 'Dyane', 'AY', '1', 'Dyane 6 602 32', None, 610, 'ADAC Herstellerangabe, Dyane 6 32 PS 1970-1983, boite manuelle, Leergewicht (EU) : 610 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/dyane/1generation/262574/'),
('Citroën', 'SM', 'S', '1', '2.7 V6 178', None, 1460, 'ADAC Herstellerangabe, SM 2.7 V6 Inj. 178 PS 1972-1975, boite manuelle, Leergewicht (EU) : 1460 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/citroen/sm/1generation/267469/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l611"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

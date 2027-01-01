LOT="Lot 697 (1er janv. 2027) : Ford Explorer I, Mercedes 500 E, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford USA', 'Explorer', 'UN46', '1', '4.0 V6 162', None, 1899, 'ADAC Herstellerangabe, Explorer 4.0 Automatik 165 PS (ecart de puissance accepte), version europeenne 5 portes 1994-1995, boite automatique (seule listee), Leergewicht (EU) : 1899 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/explorer/i/348779/'),
('Mercedes-Benz', 'Classe E', 'W124', '2', '500 E 326', None, 1700, 'ADAC Herstellerangabe, 500 E Kat. Automatik 326 PS 1990-1992, boite automatique (seule listee), Leergewicht (EU) : 1700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/124/1generation-facelift/284486/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l697"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

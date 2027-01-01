LOT="Lot 522 (1er janv. 2027) : Mahindra, Dacia, Peugeot et SsangYong, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Mahindra', 'Scorpio-N', 'Scorpio-N', '1', 'Diesel 2.2 mHawk 175', None, 2085, 'carsales.com.au et carexpert.com.au, Scorpio Z8 4x4 automatique 129 kW : 2085 kg, kerb weight australien ; Z8L : 2100 kg ; version 4x4 alors que l essence en place est une 4x2', 'https://www.carsales.com.au/research/mahindra/scorpio/2025/z8'),
('Dacia', 'Logan', 'L90', '1', '1.5 dCi 85', None, 1075, 'fiches-auto.fr 1075 kg (sans conducteur) et largus.fr 1150 kg (avec conducteur) : 75 kg d ecart exact ; fiche L argus du modele 2008', 'https://www.fiches-auto.fr/fiche-technique-dacia/specs-115-technique-dacia-logan.php'),
('Dacia', 'Logan', 'L90', '2', '1.5 dCi 75', None, 1065, 'auto-selection.com (dCi 75 Ambiance Euro 5) et fiches-auto.fr : 1065 kg sans conducteur ; ATTENTION base differente : les voisines de phase 2 sont avec conducteur (75 kg de plus)', 'https://www.auto-selection.com/fiche-technique/dacia/logan/2010/15-dci-75ch-eco2-ambiance-euro5-1042410'),
('Peugeot', 'Traveller', 'K0', '1', 'e-Traveller 136', None, 1982, 'CONSTRUCTEUR: ADAC Herstellerangaben, e-Traveller L2 50 kWh Active 136 PS : Leergewicht (EU) 1982 kg ; meme tableau que la 75 kWh (2131 kg)', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/peugeot-e-traveller/'),
('SsangYong', 'Actyon', 'J120', '1', 'Hybrid 1.5 T-GDI 204', None, 1725, 'CONSTRUCTEUR: ADAC Herstellerangabe, KGM Actyon 1.5 Hybrid Lux 2WD 204 PS : Leergewicht (EU) 1725 kg, PTAC 2290', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/kgm/actyon/1generation/350029/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l522"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

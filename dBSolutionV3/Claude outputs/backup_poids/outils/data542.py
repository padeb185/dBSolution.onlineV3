LOT="Lot 542 (1er janv. 2027) : marques diverses, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi RS', 'RS e-tron GT', 'J1', '2', 'RS e-tron GT 856', None, 2320, 'CONSTRUCTEUR: Audi, fiche RS e-tron GT 500 kW (630 kW en Launch Control) : 2320 kg sans conducteur, 2395 kg avec', 'https://www.audi.com/de/audi-rs-e-tron-gt-13660'),
('Workhorse', 'W4 CC', 'W4 CC', '1', 'Électrique 204', 7300, 3311, 'CONSTRUCTEUR: Workhorse, fiche W4 CC (201 hp) : 7300 lb, chassis-cabine sans carrosserie', 'https://workhorse.com/wp-content/uploads/2024/02/0116_WRK_W4CC_Stat_Sheet_v17-WEB.pdf'),
('Lola', 'B12/80', 'B12/80', '1', 'Judd-BMW HK 3.6 V8 548', None, 900, 'Minimum reglementaire LM P2 : 900 kg (24h-lemans.com, liste citant la Lola B12/80 Judd) ; fastestlaps.com : 900 kg, avec 517 PS', 'https://www.24h-lemans.com/en/news/undestanding-lm-p2-6856'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l542"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

LOT="Lot 496 (1er janv. 2027) : Citroen, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Citro\u00ebn"
_d=" ; base sans conducteur"
_a=" ; ATTENTION base differente : les voisines de source ADAC incluent le conducteur"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"C8","EA","1","2.0 HDi 120",None,1736,"auto-data.net : 1736 kg ; largus.fr (HDi120 Exclusive 5pl) : 1811 kg, soit 75 kg d ecart"+_d,"https://auto-data.net/en/citroen-c8-phase-i-2.0-hdi-16v-120hp-28089"),
(M,"C-Elys\u00e9e","DD","1","1.6 HDi 92",None,1090,"auto-data.net et caroom.fr : 1090 kg ; base non precisee par les sources"+_a,"https://www.auto-data.net/en/citroen-c-elysee-ii-phase-i-2012-1.6-hdi-92hp-18209"),
(M,"C-Elys\u00e9e","DD","1","1.6 BlueHDi 100",None,1090,"auto-data.net (phase I, 99 hp) : 1090 kg ; encycarpedia (2016-2019) : 1165 kg, soit 75 kg d ecart"+_d+_a,"https://auto-data.net/en/compare&carId1=23811&carId2=&carId3="),
(M,"C-Elys\u00e9e","DD","2","1.6 BlueHDi 100",None,1090,"auto-selection.com (2017) et auto-data.net : 1090 kg ; encycarpedia (2016-2019) : 1165 kg, soit 75 kg d ecart"+_d+_a,"https://www.auto-selection.com/fiche-technique/citroen/c-elysee/2017/bluehdi-100ch-live-1661405"),
(M,"Ami","AMI","1","\u00c9lectrique 8",None,471,"Version 5,5 kWh 2020-2024 : 471 kg (autotijd.be, automobile-propre) ; version 2025 : 483 kg"+_d,"https://autotijd.be/fr/poids/citroen/ami/55-kwh-8-hp-3575"),
(M,"C1","PM","2","1.4 HDi 54",None,890,"auto-selection.com (2008-2010) : 890 kg ; largus.fr : 965 kg, soit 75 kg d ecart ; meme valeur que la phase 1"+_d,"https://www.auto-selection.com/fiche-technique/citroen/c1/2008/1-4-hdi55-exclusive-5p-977706"),
(M,"C4","C41","2","1.5 BlueHDi 130 EAT8",None,1324,"autotijd.be (modele 2025) : 1324 kg DIN ; larevueautomobile (2024) : 1324 kg ; meme valeur que la phase 1","https://autotijd.be/en/weight/citroen/c4/15-bluehdi-130-hp-2456"),
(M,"Berlingo","B9","2","1.6 BlueHDi 75",None,1374,"auto-data.net : 1374 kg ; ultimatespecs (Multispace Live) : 1449 kg, soit 75 kg d ecart"+_d,"https://auto-data.net/en/citroen-berlingo-ii-phase-iii-2015-1.6-bluehdi-75hp-27326"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l496"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

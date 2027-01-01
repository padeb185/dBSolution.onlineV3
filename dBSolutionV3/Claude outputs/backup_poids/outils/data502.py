LOT="Lot 502 (1er janv. 2027) : Peugeot, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Peugeot"
_d=" ; base sans conducteur"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Partner","B9","2","1.6 HDi 90",None,1289,"fourgon court 120 L1, boite manuelle ; auto-selection.com (2015) : 1289 kg (PTAC 1960, charge 671) ; autoscout24.fr (HDi 90 FAP) : poids maximum 1960 moins charge 666 = 1294 kg"+_d,"https://www.auto-selection.com/fiche-technique/peugeot/partner/2015/120-l1-16-hdi-90-pack-clim-nav-1423286"),
(M,"Expert","K0","2","e-Expert 136 75 kWh",None,2010,"CONSTRUCTEUR: fourgon taille M, 75 kWh ; caracteristiques techniques Peugeot avril 2025 : masse a vide mini CEE sans conducteur 2010 kg en 2 places ; tarif Peugeot Nouvelle-Zelande octobre 2024 : 2010 kg ; la ligne e-Expert 136 (1845) est en 3 places","https://peugeot.co.nz/content/dam/peugeot/new_zealand/documents/2024/peugeot-e-expert-van-prices-and-specifications-11-2024.pdf"),
(M,"Boxer","250","1","2.2 HDi 120",None,1925,"ATTENTION fourgon 330 L2H2, pas le plus court ; auto-selection.com : 1925 kg (PTAC 3000, charge 1075) ; autoscout24.fr : 3000 moins 1075 = 1925 kg ; le L1H1 est a 1860 kg chez largus.fr seul (3000 moins 1140)"+_d,"https://www.auto-selection.com/fiche-technique/peugeot/boxer-fg/2006/330-l2h2-hdi120-cft-896212"),
(M,"Boxer","250","1","3.0 HDi 157",None,1975,"ATTENTION fourgon 335 L2H2, pas le plus court ; auto-selection.com (HDi160) : 1975 kg (PTAC 3500, charge 1525) ; autoscout24.fr (157 ch) : 3500 moins 1525 = 1975 kg"+_d,"https://www.auto-selection.com/fiche-technique/peugeot/boxer-fg/2006/335-l2h2-hdi160-cft-896232"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l502"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

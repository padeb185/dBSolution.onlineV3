LOT="Lot 495 (1er janv. 2027) : Renault, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Renault"
_u="https://cdn.group.renault.com/ren/ch/renault-new-cars/pricelists/Renault_New_Master_Kastenwagen_f.pdf"
_n="CONSTRUCTEUR: liste de prix Renault Suisse, fourgon L2H2, boite manuelle : poids a vide en ordre de marche 2117 a 2404 kg, meme fourchette pour les 105, 130, 150 et 170 ch ; valeur = bas de la fourchette ; le document lu ne precise pas si le conducteur est compris"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Master","X90","1","2.0 Blue dCi 105",None,2117,_n,_u),
(M,"Master","X90","1","2.0 Blue dCi 130",None,2117,_n,_u),
(M,"Master","X90","1","2.0 Blue dCi 150",None,2117,_n,_u),
(M,"Master","X90","1","2.0 Blue dCi 170",None,2117,_n,_u),
(M,"R25","V10","1","3.0 V10 900",None,605,"R25 (2005) : 605 kg pilote, camera et lest compris (autosport, f1-fansite, wikipedia)","https://www.autosport.com/f1/news/why-alonsos-first-title-winner-should-be-an-all-time-great-5110570/5110570/"),
(M,"R26","V8","1","2.4 V8 750",None,600,"R26 (2006) : 600 kg pilote et camera compris (f1-fansite, supercars.net) ; wikipedia 605 kg","https://www.supercars.net/blog/renault-r26/"),
(M,"R.S.18","V6 hybride","1","1.6 V6 Turbo Hybride 950",None,733,"R.S.18 (2018) : 733 kg (wikipedia, conceptcarz) ; meme masse que la McLaren MCL33 de 2018, minimum FIA pilote compris, sans carburant","https://en.wikipedia.org/wiki/Renault_R.S.18"),
(M,"M\u00e9gane Trophy","M\u00e9gane Trophy","1","3.5 V6 360",None,955,"Version 2009-2013, 360 ch : masse 955 kg (planeterenault) ; seriouswheels 2105 lb, soit 955 kg ; sans pilote","https://www.planeterenault.com/2-sport-automobile/1714-modeles-competition/5480-megane-trophy-v6-2009-2013/"),
(M,"Clio S1600","Clio II","R","1.6 215",None,980,"Poids minimal du reglement Super 1600 (moteur a plus de deux soupapes par cylindre) : 980 kg ; poids propre a la Clio non trouve","https://reference.org/facts/Super_1600/epmcUrtd"),
(M,"Clio Rally4","Clio V","R","1.3 Turbo 210",None,1080,"CONSTRUCTEUR: brochure Alpine Racing Clio Rally4 2022 : poids a vide 1080 kg ; la brochure annonce 215 ch","https://www.cliorally.com/IMG/pdf/brochure_clio_rally4_2022_fr.pdf"),
(M,"Clio Rally4","Clio V","R","Rally3 1.3 Turbo 260",None,1210,"CONSTRUCTEUR: communique Renault, Clio Rally3 260 ch : masse a vide 1210 kg (minimum FIA)","https://media.renault.com/?p=177020"),
(M,"Formule E","e.dams","1","\u00c9lectrique 270",None,888,"Z.E.15, 200 kW : 888 kg, minimum reglementaire pilote compris (motorsport.com, e-formula.news) ; Z.E.16 : 880 kg","https://www.motorsport.com/formula-e/news/going-deeper-into-the-efficiency-of-the-renault-z-e-15/663273/"),
(M,"Formule Renault","2000 (Tatuus)","1","2.0 16V 185",None,490,"Chassis Tatuus 2000-2009 : minimum 490 kg sans pilote, 565 kg avec (wikipedia) ; fiche technique scribd 490 kg (196 ch annonces)","https://wikiwand.com/en/articles/Formula_Renault_2.0"),
(M,"Formule Renault","2.0 (Barazi-Epsilon / Tatuus)","1","2.0 16V 210",None,505,"largus.fr : 2.0 210 ch, 505 kg ; Jenzer Motorsport (Tatuus 2013) : 505 kg sans pilote","https://www.jenzermotorsport.ch/en/component/content/article/concept-fr-2-0?catid=27"),
(M,"Formule Renault 1.6","Campus / F4 Eurocup","1","1.6 16V 140",None,487,"CONSTRUCTEUR: bulletin technique FR1.6 du 07/05/2014 : poids minimal 487 kg sans pilote ni carburant ; largus.fr donnait 470 kg pour la F4 Eurocup 1.6 avant l echappement 2014","https://www.formulanordic.se/wp-content/uploads/2019/01/140507BT_2014_FR16_2_UK.pdf"),
(M,"Formula Renault 3.5","V6 (Tatuus / Dallara)","1","3.5 V6 485",None,628,"Dallara T08 : 628 kg sans pilote, 703 kg avec (wikipedia) ; largus.fr 628 kg (480 ch)","https://en.wikipedia.org/wiki/Dallara_T08"),
(M,"Formula Renault 3.5","V8 (Dallara T12)","1","3.4 V8 530",None,613,"planeterenault : 613 kg a vide ; auto123 : 610 kg ; wikipedia : 616 kg sans pilote","https://www.planeterenault.com/2-sport-automobile/1714-modeles-competition/5467-formula-renault-35-2003-2015/amp/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l495"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

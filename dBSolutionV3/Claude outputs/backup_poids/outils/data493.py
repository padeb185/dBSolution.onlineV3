LOT="Lot 493 (1er janv. 2027) : Renault, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Renault"
_d=" ; base sans conducteur"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
("Audi","A2 e-tron","MEB+","1","A2 e-tron 170",None,1840,"CONSTRUCTEUR: fiche technique Audi A2 e-tron 125 kW : 1840 kg sans conducteur, 1915 kg avec ; base DIN (sans conducteur)","https://uploads.audi.com/system/production/car_motorizations/1748/file_en/e7eace8ad1924fd6ca98026d6d4e77da08e408d2/eTD-Audi-A2-e-tron-125kW_261001.pdf"),
(M,"Twingo","CN0","2","RS 1.6 133",None,1049,"auto-data.net (facelift 2011, 133 hp) : 1049 kg ; largus.fr (RS Red Bull Racing 133 ch, 2013) : 1124 kg, soit 75 kg d ecart"+_d,"https://auto-data.net/en/renault-twingo-ii-facelift-2011-rs-1.6-16v-133hp-35197"),
(M,"Clio","BF","2","1.5 Blue dCi 100",None,1173,"largus.fr (essai Clio restylee Blue dCi 100, 2024) : 1173 kg ; autotijd.be (2023-2025) : 1248 kg, soit 75 kg d ecart"+_d,"https://www.largus.fr/actualite-automobile/essai-renault-clio-diesel-2024-valeureuse-rescapee-30031953.html"),
(M,"Captur","HJB","1","1.5 Blue dCi 95",None,1295,"caradisiac.com (II 1.5 Blue dCi 95 Business) : 1295 kg ; motoreu.com : 1295 kg"+_d,"https://www.caradisiac.com/fiches-techniques/modele--renault-captur-2/2019/ii+1.5+blue+dci+95+business/"),
(M,"M\u00e9gane","Z","2","RS 2.0 T 275",None,1376,"zeperfs.com (RS / Trophy 275 ch) : 1376 kg DIN, 1451 kg UE ; carsales.com.au (RS 275 Trophy 2015) : 1376 kg"+_d,"https://zeperfs.com/fiche5366-renault-megane-iii-rs-trophy.htm"),
(M,"Talisman","L2M","2","1.7 Blue dCi 150",None,1533,"auto-selection.com (1.7 Blue dCi 150 Business, 06/2020) : 1533 kg ; auto-data.net (facelift 2020) : 1533 kg"+_d,"https://www.auto-selection.com/fiche-technique/renault/talisman/2020/17-blue-dci-150ch-business-2262403"),
(M,"Latitude","L70","1","2.0 dCi 150",None,1535,"auto-selection.com (2.0 dCi 150 FAP Business) : 1535 kg ; auto-data.net : 1535 kg"+_d+" ; ATTENTION base differente : la 2.0 dCi 175 deja en place (ADAC, 1695 kg) compte le conducteur","https://www.auto-selection.com/fiche-technique/renault/latitude/2010/20-dci-150ch-fap-business-eco2-1026604"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l493"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

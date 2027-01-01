LOT="Lot 458 (1er janv. 2027) : Cadillac V-Series, Corvette, Oldsmobile, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
VS="Cadillac V-Series"; CO="Chevrolet Corvette"; OL="Oldsmobile"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(VS,"ATS-V","Alpha","A","ATS-V 3.6 V6 Twin Turbo 470",3812,1729,_i+", ATS-V berline 2016 (coupe a 3803 lb)",I+"2016-cadillac-ats__v-specs"),
(VS,"CTS-V","Alpha","1","CTS-V 6.2 V8 Compresseur 649",4134,1875,_i+", CTS-V 2016",I+"2016-cadillac-cts__v-specs"),
(VS,"XLR-V","Y-body","1","XLR-V 4.4 V8 Compresseur 449",3810,1728,"iseecars.com et edmunds.com, XLR-V 2006 (GM annoncait 1726 kg estimes)",I+"2006-cadillac-xlr__v-specs"),
(VS,"STS-V","Sigma","S","STS-V 4.4 V8 Compresseur 476",4294.6,1948,"CONSTRUCTEUR:STS-V 2006, fiche GM Media reproduite par cadillacvnet.com","https://www.cadillacvnet.com/tech-center/sts-v/2006/2006_cadillac_sts-v_specifications.html"),
(VS,"CT5-V","Alpha","5","CT5-V 3.0 V6 Twin Turbo 365",3974,1803,"autopadre.com (millesime 2020) et iseecars.com (millesime 2025), CT5-V, propulsion",I+"2025-cadillac-ct5__v-specs"),
(VS,"CT5-V","Alpha","5","Blackwing 6.2 V8 Compresseur 677",4123,1870,"edmunds.com et cars.com, CT5-V Blackwing 2022, propulsion","https://edmunds.com/cadillac/ct5-v-blackwing/2022/features-specs"),
(CO,"Corvette","C5","1","Z06 5.7 V8 411",3116,1413,_i+", Corvette Z06 2002",I+"2002-chevrolet-corvette-specs"),
(CO,"Corvette","C7","1","Z06 6.2 V8 Compresseur 659",3524,1598,_i+", Corvette Z06 coupe 2015",I+"2015-chevrolet-corvette-specs"),
(CO,"Corvette","C7","1","ZR1 6.2 V8 Compresseur 766",3560,1615,_i+", Corvette ZR1 coupe 2019",I+"2019-chevrolet-corvette-specs"),
(OL,"Alero","N-body 1999","1","2.2 Ecotec 142",3016,1368,_i+" (coupe a 2946 lb), Alero berline 2002 GL",I+"2002-oldsmobile-alero-specs"),
(OL,"Alero","N-body 1999","1","3.4 V6 172",3147,1427,_i+" (GL V6 a 3103 lb chez autopadre.com seul), Alero berline 2002 GLS",I+"2002-oldsmobile-alero-specs"),
(OL,"Aurora","G-body 2001","1","3.5 V6 218",3686,1672,_i+", Aurora 2002 3.5",I+"2002-oldsmobile-aurora-specs"),
(OL,"Aurora","G-body 2001","1","4.0 V8 254",3803,1725,_i+", Aurora 2002 4.0",I+"2002-oldsmobile-aurora-specs"),
(OL,"Intrigue","W-body 1998","1","3.5 V6 218",3434,1558,_i+" (GX a 3393 lb chez autopadre.com seul), Intrigue 2002 GLS",I+"2002-oldsmobile-intrigue-specs"),
(OL,"Bravada","GMT360","1","4.2 I6 274",4442,2015,_i+", Bravada 2002, propulsion",I+"2002-oldsmobile-bravada-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l458"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %g lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))

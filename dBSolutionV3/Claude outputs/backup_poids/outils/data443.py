LOT="Lot 443 (1er janv. 2027) : Saturn, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Vue","Vue","1","2.2 145",3207,1455,_i+", Vue 2004 4 cylindres, traction",I+"2004-saturn-vue-specs"),
("Vue","Vue","1","3.5 V6 253",3478,1578,_i+", Vue 2004 V6, traction",I+"2004-saturn-vue-specs"),
("Vue","Vue","1","Green Line 2.4 172",3474,1576,_i+", Vue 2007 Green Line (hybride), traction",I+"2007-saturn-vue-specs"),
("Vue","Vue","2","2.4 171",3825,1735,_i+", Vue 2008 XE, traction",I+"2008-saturn-vue-specs"),
("Vue","Vue","2","3.5 V6 225",4325,1962,_i+", Vue 2008 XE V6, 4 roues motrices (seule version listee)",I+"2008-saturn-vue-specs"),
("Vue","Vue","2","3.6 V6 260",4076,1849,_i+", Vue 2008 XR, traction",I+"2008-saturn-vue-specs"),
("Aura","Aura","1","Green Line 2.4 166",3529,1601,_i+", Aura 2007 Green Line (hybride)",I+"2007-saturn-aura-specs"),
("Ion","Ion","1","2.2 142",2752,1248,_i+", Ion 2006 berline 2, boite manuelle",I+"2006-saturn-ion-specs"),
("Outlook","Outlook","1","3.6 V6 274",4722,2142,_i+", Outlook 2007 XE, traction",I+"2007-saturn-outlook-specs"),
("Outlook","Outlook","1","3.6 V6 285",4700,2132,_i+" (4702 lb chez autopadre.com), Outlook 2009 XE, traction",I+"2009-saturn-outlook-specs"),
("Relay","Relay","1","3.5 V6 203",4272,1938,_i+", Relay 2006, traction",I+"2006-saturn-relay-specs"),
]
S=[];V={"Saturn":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="saturn_%02d_l443"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Saturn"].append((m,g,p,v,kg,k))

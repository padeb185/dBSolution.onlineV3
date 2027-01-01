LOT="Lot 444 (1er janv. 2027) : Dodge, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Magnum","LX","1","2.7 V6 192",3847,1745,_i+", Magnum 2005 SE, propulsion",I+"2005-dodge-magnum-specs"),
("Magnum","LX","1","R/T 5.7 Hemi 345",4179,1896,_i+", Magnum 2005 R/T, propulsion",I+"2005-dodge-magnum-specs"),
("Magnum","LX","1","SRT8 6.1 Hemi 431",4253,1929,_i+" (4260 lb chez iseecars.com), Magnum 2006 SRT8",I+"2006-dodge-magnum-specs"),
("Neon","PL","2","2.0 134",2581,1171,_i+" (2587 lb chez autopadre.com), Neon 2003 SE",I+"2003-dodge-neon-specs"),
("Intrepid","LH","1","2.7 V6 203",3469,1574,_i+", Intrepid 2002 SE",I+"2002-dodge-intrepid-specs"),
]
S=[];V={"Dodge":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="dodge_%02d_l444"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Dodge"].append((m,g,p,v,kg,k))

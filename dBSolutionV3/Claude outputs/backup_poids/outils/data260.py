LOT="Lot 260 (31 déc. 2026) : Ford USA (F-150, Super Duty, Escape, Explorer, Fusion...), Ram HD 2016"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
l=", lu le 31/12/2026 ; "
m="https://madocumentupload.marketingassociates.com/api/Document/GetFile?"
c="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/"
w="« Base curb weight »"
k=lambda lb: round(lb*0.45359237)
S=[("ford_na_f150_2015","Ford, F-150 2015 Body Builders Layout Book"+l+w+" cabine simple 4x2 : 3.5 V6 4050 lb ; 5.0 4223 lb (empattement 141 pouces)"+d,m+"v1=4311623&v2=060118093935&v3=60&v4=8da4d30079565894cd9639249192957e04b1fbcdd3ccb69733897eb6&v5=False"),
("ford_na_f150_2020","Ford, F-150 2020 Body Builders Layout Book"+l+w+" 4x2 : cabine simple 3.3 4069 lb ; 2.7 4166 lb ; 5.0 4200 lb ; 3.5 EcoBoost 4365 lb ; SuperCab 3.0 diesel 4975 lb"+d,m+"v1=5229306&v2=010620101239&v3=60&v4=4b082e80d7ac2eb673ceaa8da0220006ddaacf8145ae76afdb8e29d3&v5=False"),
("ford_na_f150_2014","Ford, F-150 2014 Body Builders Layout Book"+l+w+" 4x2 : cabine simple 3.7 4685 lb ; 5.0 4791 lb ; 3.5 EcoBoost 4935 lb ; SuperCab 6.2 5434 lb ; Raptor non retenu (tableau ambigu)"+d,m+"v1=4311601&v2=060118093459&v3=60&v4=eab1f2a2dcfb1fba377bcab9e5163ed7dcc2a1a1c10393dbd557b6fd&v5=False"),
("ford_na_superduty_2020","Ford, Super Duty 2020 Tech Specs (copie chez un concessionnaire)"+l+w+" cabine simple 4x2, roues arriere simples : F-250 6.2 5677 lb, 7.3 5782 lb, 6.7 6483 lb ; F-350 6.2 5877 lb, 7.3 5911 lb, 6.7 6596 lb ; F-450 (jumelees) 6.7 7712 lb"+d,"https://pictures.dealer.com/kellehermotorfordfd/803113cc0a0e09a722688c6670dbeeab.pdf"),
("ford_na_guide_2019","Ford, 2019 Vehicle Guide (copie xr793.com)"+l+w+" version la plus legere : Fusion 2.5 3472 lb, Hybrid 3668 lb, Energi 3994 lb ; Taurus 3.5 3917 lb ; Escape 2.5 3542 lb, 1.5 3576 lb, 2.0 3603 lb ; Flex 3.5 4439 lb, EcoBoost 4x4 4828 lb ; Explorer 3.5 4443 lb, 2.3 4385 lb, 3.5 EcoBoost 4x4 4901 lb ; Expedition 4x2 5368 lb"+d,"https://xr793.com/wp-content/uploads/2025/01/2019-Ford-Vehicle-Guide.pdf"),
("ford_na_escape_2020","Ford, 2020 Escape Technical Specifications (copie bizj.us)"+", lu le 31/12/2026 dans l extrait de recherche ; « Curb Weight (FWD/AWD) », colonnes attribuees par ordre : traction 1.5 3299 lb ; 2.0 3399 lb ; hybride 3554 lb ; hybride rechargeable 3884 lb"+d,"https://media.bizj.us/view/img/11268931/all-new-2020-ford-escape-tech-specs.pdf"),
("ram_na_2500_towing_2016","Ram, tableau de remorquage 2500 2016"+l+"« Base Weight », cabine simple 4x2 avec benne : 5.7 5940 lb ; 6.4 6012 lb ; 6.7 6842 lb"+d,c+"2016_Ram_2500_HD_Towing_Chart8218vd6lo9rbe4qpoj6g7ok9pv.pdf"),
("ram_na_3500_towing_2016","Ram, tableau de remorquage 3500 2016"+l+"« Base Weight », cabine simple 4x2 avec benne : 5.7 6022 lb ; 6.4 6064 lb ; 6.7 HO boite Aisin 7061 lb"+d,c+"2016_Ram_3500_HD_Towing_Chart754lg0r8uuak2lm6flegmk5jb9.pdf")]
def r(mo,g,p,key,*vs): return [(mo,g,p,v,k(lb),key) for v,lb in vs]
G="ford_na_guide_2019"; D="ford_na_superduty_2020"
V={"Ford USA":r("F-150","P552","1","ford_na_f150_2015",("3.5 V6 286",4050),("5.0 V8 390",4223))
+r("F-150","P552","1","ford_na_f150_2020",("3.3 V6 294",4069),("2.7 EcoBoost 330",4166),("5.0 V8 401",4200),("3.5 EcoBoost 380",4365),("Diesel 3.0 V6 254",4975))
+r("F-150","P415","1","ford_na_f150_2014",("3.7 V6 306",4685),("5.0 V8 365",4791),("3.5 EcoBoost 370",4935),("6.2 V8 417",5434))
+r("F-250","2017","1",D,("6.2 V8 390",5677),("7.3 V8 Godzilla 436",5782),("Diesel 6.7 V8 Power Stroke 482",6483))
+r("F-350","2017","1",D,("6.2 V8 390",5877),("7.3 V8 Godzilla 436",5911),("Diesel 6.7 V8 Power Stroke 482",6596))
+r("F-450","2017","1",D,("Diesel 6.7 V8 Power Stroke 482",7712))
+r("Fusion","CD4","1",G,("2.5 177",3472),("Hybrid 2.0 191",3668),("Energi 2.0 PHEV 191",3994))
+r("Taurus","D3","2",G,("3.5 V6 291",3917))
+r("Escape","C520","2",G,("2.5 170",3542),("1.5 EcoBoost 181",3576),("2.0 EcoBoost 248",3603))
+r("Flex","D4","1",G,("3.5 V6 291",4439),("3.5 EcoBoost 370",4828))
+r("Explorer","U502","1",G,("3.5 V6 294",4443),("2.3 EcoBoost 284",4385),("Sport 3.5 EcoBoost 370",4901))
+r("Expedition","U553","1",G,("3.5 EcoBoost 380",5368))
+r("Escape","C482","1","ford_na_escape_2020",("1.5 EcoBoost 184",3299),("2.0 EcoBoost 253",3399),("Hybrid 2.5 203",3554),("Plug-in Hybrid 2.5 213",3884)),
"Ram":r("2500","DJ","1","ram_na_2500_towing_2016",("5.7 Hemi V8 388",5940),("6.4 Hemi V8 416",6012),("6.7 Cummins 375",6842))
+r("3500","D2","1","ram_na_3500_towing_2016",("5.7 Hemi V8 388",6022),("6.4 Hemi V8 416",6064),("6.7 Cummins HO 390",7061))}

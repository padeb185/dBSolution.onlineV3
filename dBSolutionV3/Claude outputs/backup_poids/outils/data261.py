LOT="Lot 261 (31 déc. 2026) : Ford USA (Super Duty 2023, Escape, Taurus, Raptor), Toyota USA"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
l=", lu le 31/12/2026 ; "; x=", lu le 31/12/2026 dans l extrait de recherche ; "
w="« Curb weight »"
f="https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/"
e="https://engage.toyota.com/static/sourcebooks/"
k=lambda lb: round(lb*0.45359237)
S=[("ford_na_superduty_2025","Ford, Super Duty 2025 Technical Specs"+l+"« Base curb weights » cabine simple 4x2 : F-250 6.8 5697 lb, 7.3 5801 lb, 6.7 6455 lb, HO 6598 lb ; F-350 roues simples 6.8 5854 lb, 6.7 6553 lb, HO 6568 lb (7.3 non retenu, valeur douteuse) ; F-450 6.7 7657 lb, HO 7673 lb"+d,f+"2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf"),
("ford_na_taurus_2016","Ford, Taurus 2016 Technical Specifications"+l+"poids a vide 2.0 EcoBoost 3964 lb, colonne attribuee par ordre"+d,"https://media.ford.com/content/dam/fordmedia/North%20America/US/product/2016/2016-Ford-Taurus-Tech-Specs%20FINAL.pdf"),
("ford_na_escape_2016","Ford, Escape 2016 Technical Specifications"+x+"« Base curb weight » traction, colonnes attribuees par ordre : 2.5 3515 lb ; 1.6 3502 lb ; 2.0 3592 lb"+d,"https://media.ford.com/content/dam/fordmedia/North%20America/US/product/2016/2016-escape-tech-specs.pdf"),
("edmunds_raptor_2024","Edmunds, F-150 Raptor 2024"+x+w+" 3.5 5710 lb ; source secondaire"+d,"https://www.edmunds.com/ford/f-150/2024/raptor/features-specs"),
("toyota_na_tacoma_2025","Toyota, Tacoma 2025 Product Information (copie tacoma4g.com)"+x+w+" : i-FORCE 4x2 XtraCab 4145 lb (SR 228 ch, confirme par toyota.com) ; i-FORCE MAX 5030 lb"+d,"https://www.tacoma4g.com/forum/attachments/specs-2025-tacoma-specifications-pdf.52728/"),
("toyota_na_tacoma_2020","Toyota, Tacoma 2020 SourceBook"+l+w+" SR Access Cab 4x2 : 2.7 3915 lb ; 3.5 4075 lb"+d,e+"2020_tacoma_en_SourceBook.pdf"),
("toyota_na_sequoia_2023","Toyota, Sequoia 2023 SourceBook"+l+w+" SR5 4x2 5620 lb"+d,e+"2023_sequoia_en_SourceBook.pdf"),
("toyota_na_sienna_2021","Toyota, Sienna 2021 SourceBook"+l+w+" LE 4610 lb"+d,e+"2021_sienna_en_SourceBook.pdf"),
("toyota_na_4runner_2020","Toyota, 4Runner 2020 SourceBook"+l+w+" SR5 4x2 4400 lb"+d,e+"2020_4runner_en_SourceBook.pdf"),
("toyota_na_ghighlander_2024","toyota.com, comparateur Grand Highlander"+x+w+" 2.4 turbo 4300 lb"+d,"https://toyota.com/grandhighlander/2024/compare"),
("toyota_na_ghighlander_hyb","toyota.com, comparateur Grand Highlander Hybrid XLE FWD"+x+w+" 2.5 hybride 4455 lb"+d,"https://www.toyota.com/grandhighlander/compare/summary/83727502024/83727472024/80711812024"),
("kbb_ghighlander_hyb_2024","Kelley Blue Book, Grand Highlander Hybrid 2024"+x+w+" Hybrid MAX 4920 lb ; source secondaire"+d,"https://www.kbb.com/toyota/grand-highlander-hybrid/2024/specs")]
def r(mo,g,p,key,*vs): return [(mo,g,p,v,k(lb),key) for v,lb in vs]
D="ford_na_superduty_2025"; P="Diesel 6.7 V8 Power Stroke "; GH="Grand Highlander"
V={"Ford USA":r("F-250","2023","1",D,("6.8 V8 411",5697),("7.3 V8 Godzilla 436",5801),(P+"482",6455),(P+"High Output 507",6598))
+r("F-350","2023","1",D,("6.8 V8 411",5854),(P+"482",6553),(P+"High Output 507",6568))
+r("F-450","2023","1",D,(P+"482",7657),(P+"High Output 507",7673))
+r("Taurus","D3","2","ford_na_taurus_2016",("2.0 EcoBoost 243",3964))
+r("Escape","C520","1","ford_na_escape_2016",("2.5 170",3515),("1.6 EcoBoost 180",3502),("2.0 EcoBoost 243",3592))
+r("F-150","P702","1","edmunds_raptor_2024",("Raptor 3.5 EcoBoost 456",5710)),
"Toyota USA":r("Tacoma","Tacoma IV","1","toyota_na_tacoma_2025",("2.4 Turbo 231",4145),("i-FORCE MAX 2.4 Turbo Hybride 331",5030))
+r("Tacoma","Tacoma III","1","toyota_na_tacoma_2020",("2.7 161",3915),("3.5 V6 282",4075))
+r("Sequoia","Sequoia III","1","toyota_na_sequoia_2023",("i-FORCE MAX 3.4 V6 Biturbo Hybride 443",5620))
+r("Sienna","XL40","1","toyota_na_sienna_2021",("Hybride 2.5 248",4610))
+r("4Runner","N280","1","toyota_na_4runner_2020",("4.0 V6 274",4400))
+r(GH,GH,"1","toyota_na_ghighlander_2024",("2.4 Turbo 269",4300))+r(GH,GH,"1","toyota_na_ghighlander_hyb",("Hybride 2.5 248",4455))+r(GH,GH,"1","kbb_ghighlander_hyb_2024",("Hybrid MAX 2.4 Turbo 367",4920))}

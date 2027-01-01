LOT="Lot 263 (31 déc. 2026) : Toyota USA et Chevrolet"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
k=lambda lb: round(lb*0.45359237)
l=", lu le 31/12/2026 ; "; x=", lu le 31/12/2026 dans l extrait de recherche ; "; z=" ; source secondaire"+d
cd="https://cars-data.com/en/chevrolet/%s/spec/kerb-weight"
def c(mo,t): return ("carsdata_chevrolet_"+mo,"cars-data.com, classement Chevrolet "+mo.capitalize()+l+"« Kerb weight » (kg) le plus bas par moteur : "+t+z,cd%mo)
S=[c("cruze","1.6 1260 ; 1.8 1265 ; 1.4T 1310 ; 2.0D 1402 ; 1.7D 130 ch 1425"),c("orlando","1.8 1503 ; 1.4T 1539"),
c("aveo","1.2 16V 2008 1005 ; 1.4 16V 2006 et 100 ch 2009 1022 ; 1.4 2011 1058"),
c("captiva","2.4 2006 1685 ; 3.2 1805 ; 2.0 VCDI 127 ch 1720 ; 2.0 VCDI 150 ch 1820 ; 2.4 2011 1768 ; 2.2D 184 ch 1928"),
c("trax","1.6 1287 ; 1.4T 1319 ; 1.7D 1384"),
("smm_camaro_2016","Street Muscle, Camaro 2016"+x+"2.0 Turbo 3339 lb ; 3.6 V6 3435 lb ; SS 3685 lb"+z,"https://www.streetmusclemag.com/?p=7948"),
("iseecars_malibu_2019","iSeeCars, Malibu 2019 L"+x+"« Curb weight » 3126 lb"+z,"https://www.iseecars.com/car/2019-chevrolet-malibu-specs"),
("anl_blazer_2019","Argonne National Laboratory, Blazer 2019 RS 3.6"+x+"« Curb Weight » 3810 lb (1728 kg)"+z,"https://www.anl.gov/node/442651/"),
("truecar_traverse","TrueCar, Traverse LS FWD 3.6 310 ch"+x+"« Curb Weight » 4310 lb"+z,"https://Truecar.Com/chevrolet/traverse/specs/"),
("truecar_traverse_rs_2018","TrueCar, Traverse RS FWD 2.0 Turbo 2018"+x+"« Curb Weight » 4677 lb"+z,"https://www.truecar.com/chevrolet/traverse/2018/rs-with-2lt-fwd/specs/"),
("jdpower_tahoe_2021","J.D. Power, Tahoe LT 2WD 5.3 2021"+x+"« Curb Weight » 5356 lb"+z,"https://www.jdpower.com/cars/2021/chevrolet/tahoe/utility-4d-lt-2wd/specs"),
("carscom_suburban_2021","cars.com, Suburban Premier 2WD 2021"+x+"« Curb Weight » 5475 lb"+z,"https://www.cars.com/research/chevrolet-suburban-2021/specs/412290"),
("gmauth_silverado_2026","GM Authority, Silverado 1500 2026, cabine simple 2WD 2.7"+x+"4410 lb (2000 kg)"+z,"https://gmauthority.com/blog/2026/11/all-2027-chevy-silverado-1500-configurations-are-heavier-than-before/"),
("iseecars_boltev_2022","iSeeCars, Bolt EV 2022"+x+"« Curb Weight » 3589 lb"+z,"https://www.iseecars.com/car/2022-chevrolet-bolt_ev-specs"),
("evspec_chevrolet","evspecifications.com, Chevrolet Bolt EUV LT"+x+"« Curb weight » 1669 kg"+z,"https://www.evspecifications.com/en/brand/ad359"),
("evspec_bolt_2027","evspecifications.com, Chevrolet Bolt RS 2027"+x+"« Curb weight » 1713 kg"+z,"https://www.evspecifications.com/en/comparison/b6128746"),
("carscom_crown_2023","cars.com, Crown XLE 2023"+x+"« Base Curb Weight » 3980 lb"+z,"https://www.cars.com/research/toyota-crown-2023/specs/431412/"),
("carscom_crown_max_2023","cars.com, Crown Platinum 2023"+x+"« Base Curb Weight » 4343 lb"+z,"https://www.cars.com/research/toyota-crown-2023/specs/431419/"),
("aol_grcorolla_2023","AOL (Road & Track), GR Corolla Core 2023, chiffre Toyota"+x+"3252 lb"+z,"https://aol.com/2023-toyota-gr-corolla-specs-113000201.html"),
("carscom_camry_2012","cars.com, Camry L 2012 2.5"+x+"« Base Curb Weight » 3190 lb"+z,"https://www.cars.com/research/toyota-camry-2012/specs/332530/"),
("carscom_camry_hyb_2012","cars.com, Camry Hybrid LE 2012"+x+"« Base Curb Weight » 3417 lb"+z,"https://www.cars.com/research/toyota-camry_hybrid-2012/specs/"),
("carscom_highlander_2014","cars.com, Highlander LE 2.7 FWD 2014"+x+"« Base Curb Weight » 4134 lb"+z,"https://www.cars.com/research/toyota-highlander-2014/specs"),
("carscom_highlander_hyb_2014","cars.com, Highlander Hybrid Limited 2014"+x+"« Base Curb Weight » 4861 lb"+z,"https://www.cars.com/research/toyota-highlander_hybrid-2014/specs/364644"),
("toyota_ca_highlander_2009","Toyota Canada, Highlander 2009 Specifications"+l+"poids a vide, lignes attribuees par ordre : 2.7 FWD 1840 kg ; 3.5 V6 4WD 1930 kg ; hybride 2045 kg"+d,"https://media.toyota.ca/content/dam/media-toyota/general/specifications/09highlanderSpecsEN.pdf"),
("toyota_ca_corolla_2010","Toyota Canada, Corolla 2010 Specifications"+l+"« Curb weight » manuelle : 1.8 CE 1235 kg ; XRS 2.4 1305 kg"+d,"https://media.toyota.ca/en/specifications/2009/2010-corolla-specifications.html"),
("carscom_corolla_2014","cars.com, Corolla LE 2014"+x+"« Base Curb Weight » 2855 lb"+z,"https://www.cars.com/research/toyota-corolla-2014/specs/360773"),
("edmunds_corolla_eco_2014","Edmunds, Corolla LE Eco 2014"+x+"« Curb weight » 2855 lb"+z,"https://www.edmunds.com/toyota/corolla/2014/st-200487338/features-specs"),
("kbb_avalon_2013","Kelley Blue Book, Avalon 2013"+x+"« Curb Weight » V6 3461 lb ; hybride 3585 lb"+z,"https://www.kbb.com/toyota/avalon/2013/specs"),
("carbuzz_venza_2010","CarBuzz, Venza 2.7 FWD 2010"+x+"« Curb Weight » 3760 lb"+z,"https://carbuzz.com/cars/toyota/venza/2010/specs-and-trims/"),
("tcc_sienna_2010","The Car Connection, Sienna CE FWD 2010"+x+"« Base Curb Weight » 4177 lb"+z,"https://www.thecarconnection.com/specifications/toyota_sienna_2010"),
("edmunds_tacoma_2010","Edmunds, Tacoma 2.7 cabine simple 2010"+x+"« Curb Weight » 3430 lb"+z,"https://www.edmunds.com/toyota/tacoma/2010/features-specs/"),
("auto123_matrix_2010","Auto123, Matrix 1.8 2010"+x+"« Curb Weight » 1290 kg"+z,"https://www.auto123.com/en/new-cars/technical-specs/toyota/matrix/2010/base/base/")]
def g(mo,ge,p,key,*vs): return [(mo,ge,p,v,w,key) for v,w in vs]
C="carsdata_chevrolet_"
V={"Chevrolet":g("Cruze","J300","1",C+"cruze",("1.6 113",1260),("1.6 124",1260),("1.8 141",1265),("1.4 Turbo 140",1310),("2.0 VCDi 150",1402),("2.0 VCDi 163",1402),("1.7 VCDi 130",1425))
+g("Orlando","J309","1",C+"orlando",("1.8 141",1503),("1.4 Turbo 140",1539))
+g("Aveo","T250","1",C+"aveo",("1.2 84",1005),("1.4 94",1022),("1.4 101",1022))+g("Aveo","T300","1",C+"aveo",("1.4 100",1058))
+g("Captiva","C100","1",C+"captiva",("2.4 136",1685),("3.2 V6 230",1805),("2.0 VCDi 127",1720),("2.0 VCDi 150",1820))+g("Captiva","C140","1",C+"captiva",("2.4 167",1768),("2.2 VCDi 184",1928))
+g("Trax","Gamma II","1",C+"trax",("1.6 115",1287),("1.4 Turbo 140",1319),("1.7 VCDi 130",1384))
+g("Camaro","6e gén.","1","smm_camaro_2016",("2.0 Turbo 279",k(3339)),("3.6 V6 340",k(3435)),("SS 6.2 V8 461",k(3685)))
+g("Malibu","9e gén.","1","iseecars_malibu_2019",("1.5 Turbo 165",k(3126)))+g("Blazer","C1XX","B","anl_blazer_2019",("3.6 V6 312",1728))
+g("Traverse","C1XX","T","truecar_traverse",("3.6 V6 314",k(4310)))+g("Traverse","C1XX","T","truecar_traverse_rs_2018",("2.0 Turbo 260",k(4677)))
+g("Tahoe","T1XX","1","jdpower_tahoe_2021",("5.3 V8 360",k(5356)))+g("Suburban","T1XX","S","carscom_suburban_2021",("5.3 V8 360",k(5475)))
+g("Silverado","T1XX","P","gmauth_silverado_2026",("2.7 Turbo 314",2000))
+g("Bolt EV","BEV2","1","iseecars_boltev_2022",("Bolt EV 65 kWh 203",k(3589)))+g("Bolt EV","BEV2","1","evspec_chevrolet",("Bolt EUV 203",1669))+g("Bolt","BEV2","2","evspec_bolt_2027",("Bolt 213",1713)),
"Toyota USA":g("Crown","Crown (S235)","1","carscom_crown_2023",("Hybride 2.5 239",k(3980)))+g("Crown","Crown (S235)","1","carscom_crown_max_2023",("Hybrid MAX 2.4 Turbo 345",k(4343)))
+g("GR Corolla","GR Corolla","1","aol_grcorolla_2023",("GR Corolla 304",k(3252)))
+g("Camry","XV50","1","carscom_camry_2012",("2.5 180",k(3190)))+g("Camry","XV50","1","carscom_camry_hyb_2012",("Hybride 2.5 203",k(3417)))
+g("Highlander","XU50","1","carscom_highlander_2014",("2.7 188",k(4134)))+g("Highlander","XU50","1","carscom_highlander_hyb_2014",("Hybride 3.5 284",k(4861)))
+g("Highlander","XU40","1","toyota_ca_highlander_2009",("2.7 190",1840),("3.5 V6 274",1930),("Hybride 3.3 272",2045))
+g("Corolla","E140","1","toyota_ca_corolla_2010",("1.8 134",1235),("XRS 2.4 160",1305))+g("Corolla","E170","1","carscom_corolla_2014",("1.8 134",k(2855)))+g("Corolla","E170","1","edmunds_corolla_eco_2014",("LE Eco 1.8 142",k(2855)))
+g("Avalon","XX40","1","kbb_avalon_2013",("3.5 V6 272",k(3461)),("Hybride 2.5 197",k(3585)))+g("Venza","AV10","1","carbuzz_venza_2010",("2.7 185",k(3760)))
+g("Sienna","XL20","1","tcc_sienna_2010",("3.5 V6 270",k(4177)))+g("Tacoma","Tacoma II","1","edmunds_tacoma_2010",("2.7 161",k(3430)))+g("Matrix","E140","1","auto123_matrix_2010",("1.8 133",1290))}
print({b:len(v) for b,v in V.items()})

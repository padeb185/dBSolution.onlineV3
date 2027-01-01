LOT="Lot 262 (31 déc. 2026) : Toyota USA, documents SourceBook"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
k=lambda lb: round(lb*0.45359237)
def s(an,mo,t): return ("toyota_na_%s_%s"%(mo,an),"Toyota, %s %s SourceBook, lu le 31/12/2026 ; « Curb weight » %s"%(mo.capitalize(),an,t)+d,"https://engage.toyota.com/static/sourcebooks/%s_%s_en_SourceBook.pdf"%(an,mo))
S=[s(2023,"tundra","Double Cab 4x2 : SR et SR5 5095 lb ; i-FORCE MAX Limited CrewMax 4x2 5785 lb"),
s(2020,"tundra","5.7 V8 4x2 5170 lb"),
s(2023,"highlander","traction : 2.4 turbo L 4145 lb"),
s(2020,"highlander","traction : 3.5 V6 L 4145 lb ; hybride LE 4330 lb"),
s(2021,"venza","LE 3847 lb"),
s(2020,"sequoia","SR5 4x2 5730 lb"),
s(2021,"camry","LE 2.5 3310 lb ; LE AWD 3475 lb ; TRD 3.5 V6 3575 lb ; LE hybride 3480 lb"),
s(2025,"4runner","i-FORCE SR5 4x2 4455 lb ; i-FORCE MAX TRD Off-Road 5225 lb (lecture partielle)"),
s(2020,"avalon","XLE 3.5 V6 3560 lb ; hybride XLE 3638 lb"),
s(2020,"sienna","L traction 3.5 V6 4430 lb")]
def r(mo,g,key,*vs): return [(mo,g,"1",v,k(lb),"toyota_na_"+key) for v,lb in vs]
V={"Toyota USA":r("Tundra","Tundra III","tundra_2023",("3.4 V6 Biturbo 353",5095),("3.4 V6 Biturbo 394",5095),("i-FORCE MAX 3.4 V6 Biturbo Hybride 443",5785))
+r("Tundra","Tundra II","tundra_2020",("5.7 V8 386",5170))
+r("Highlander","XU70","highlander_2023",("2.4 Turbo 269",4145))+r("Highlander","XU70","highlander_2020",("3.5 V6 299",4145),("Hybride 2.5 248",4330))
+r("Venza","AXUH80","venza_2021",("Hybride 2.5 222",3847))+r("Sequoia","Sequoia II","sequoia_2020",("5.7 V8 386",5730))
+r("Camry","XV70","camry_2021",("2.5 206",3310),("2.5 AWD 205",3475),("3.5 V6 304",3575),("Hybride 2.5 211",3480))
+r("4Runner","N300","4runner_2025",("2.4 Turbo 282",4455),("i-FORCE MAX 2.4 Turbo Hybride 331",5225))
+r("Avalon","XX50","avalon_2020",("3.5 V6 305",3560),("Hybride 2.5 218",3638))+r("Sienna","XL30","sienna_2020",("3.5 V6 300",4430))}

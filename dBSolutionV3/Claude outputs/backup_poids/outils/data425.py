LOT="Lot 425 (1er janv. 2027) : Zeekr 7GT, Lucid, XPeng P7+"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_zeekr_7gt_core_l425",_a+"7GT Core 421, 75 kWh brut 2265"+_f,_u+"zeekr/7gt/1generation/348260/"),
("adac_zeekr_7gt_lr_l425",_a+"7GT Long Range Lounge Edition 421, 100 kWh brut 2285"+_f,_u+"zeekr/7gt/1generation/348261/"),
("adac_zeekr_7gt_awd_l425",_a+"7GT Privilege AWD 646, 100 kWh brut 2405"+_f,_u+"zeekr/7gt/1generation/351976/"),
("adac_lucid_gravity_568_l425",_a+"Gravity Dual Motor Touring AWD 568, 89 kWh brut 2522"+_f,_u+"lucid/gravity/1generation/343932/"),
("adac_lucid_gravity_839_l425",_a+"Gravity Dual Motor Grand Touring AWD 839 (840 dans la reference), 123 kWh brut 2684"+_f,_u+"lucid/gravity/1generation/340257/"),
("adac_lucid_air_487_l425",_a+"Air Dual Motor Pure AWD 487, 88 kWh brut 2325"+_f,_u+"lucid/air/1generation/324783/"),
("adac_xpeng_p7p_245_l425",_a+"P7+ Standard Range 245, 61,7 kWh brut 1999"+_f,_u+"xpeng/p7plus/1generation/343955/"),
("adac_xpeng_p7p_313_l425",_a+"P7+ Long Range 313, 74,9 kWh brut 2100"+_f,_u+"xpeng/p7plus/1generation/343953/"),
("adac_xpeng_p7p_503_l425",_a+"P7+ Performance AWD 503, 74,9 kWh brut 2200"+_f,_u+"xpeng/p7plus/1generation/343954/"),
]
K=[x[0] for x in S]
V={"Zeekr":[("7GT","7GT","1","Core RWD 421",2265,K[0]),("7GT","7GT","1","Long Range RWD 421",2285,K[1]),("7GT","7GT","1","Privilege AWD 646",2405,K[2])],
"Lucid":[("Gravity","Gravity","1","Touring AWD 568",2522,K[3]),("Gravity","Gravity","1","Grand Touring AWD 840",2684,K[4]),("Air","Air","1","Pure AWD 487",2325,K[5])],
"XPeng":[("P7+","P7+","1","RWD SR Électrique 245",1999,K[6]),("P7+","P7+","1","RWD LR Électrique 313",2100,K[7]),("P7+","P7+","1","AWD Performance Électrique 503",2200,K[8])]}

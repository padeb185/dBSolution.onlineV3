LOT="Lot 367 (1er janv. 2027) : Nissan Navara Terrano, Aston Martin DB12 DBS"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_nissan_navarad40_174_l367",_a+"Navara King Cab 2.5 dCi 174 Business 4x4, boite manuelle 6 2025"+_f,_u+"nissan/navara/d40/203395/"),
("adac_nissan_d22_133_l367",_a+"Pickup Single Cab 2.5 Di 133 Profi 4x4 (nomme Navara D22 au referentiel), boite manuelle 5 1830"+_f,_u+"nissan/pickup/d22-facelift/110047/"),
("adac_nissan_terrano_30_l367",_a+"Terrano II 3.0 Di 154 Fun 3 portes, boite manuelle 5 1835"+_f,_u+"nissan/terrano/r20-facelift-2/110765/"),
("adac_aston_db12_l367",_a+"DB12 Coupe V8 680 1788 (peut-etre sans conducteur)"+_f,_u+"aston-martin/db12/1generation/328723/"),
("adac_aston_dbs725_l367",_a+"DBS Coupe 725 1845 (peut-etre sans conducteur)"+_f,_u+"aston-martin/dbs/3generation/292126/"),
]
K=[x[0] for x in S]
V={"Nissan":[("Navara","D40","1","2.5 dCi 174",2025,K[0]),("Navara","D22","1","2.5 Di 133",1830,K[1]),("Terrano II","R20","1","3.0 Di 154",1835,K[2])],
"Aston Martin":[("DB12","DB12","1","DB12 680",1788,K[3]),("DBS Superleggera","DBS","1","DBS Superleggera 725",1845,K[4])]}

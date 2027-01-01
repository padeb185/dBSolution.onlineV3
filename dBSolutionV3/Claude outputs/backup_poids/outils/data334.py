LOT="Lot 334 (1er janv. 2027) : Audi A3, Q5, Skoda Fabia, VW Tiguan, Renault Talisman"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_audi_a38p2_20tfsi_l334",_a+"A3 2.0 TFSI 200 Attraction 3 portes, boite manuelle 6 1370"+_f,_u+"audi/a3/8p-facelift-2/214124/"),
("adac_audi_a38p2_32_l334",_a+"A3 3.2 quattro 250 Ambition S tronic 3 portes 1585"+_f,_u+"audi/a3/8p-facelift-2/214131/"),
("adac_skoda_fabia6y_20_l334",_a+"Fabia 2.0 115 Extra 1185"+_f,_u+"skoda/fabia/1generation-facelift/999823/"),
("adac_skoda_fabia6y_12_l334",_a+"Fabia 1.2 HTP 40 kW Classic 1130"+_f,_u+"skoda/fabia/1generation-facelift/110999/"),
("adac_audi_q5fy_20tdi150_l334",_a+"Q5 2.0 TDI 150 traction, boite manuelle 1735"+_f,_u+"audi/q5/fy/266517/"),
("adac_vw_tiguan2_16tdi_l334",_a+"Tiguan 1.6 TDI SCR 115 Comfortline, boite manuelle 1590 (idem angurten.de)"+_f,_u+"vw/tiguan/ii/302599/"),
("adac_renault_talisman2_225_l334",_a+"Talisman berline TCe 225 Intens EDC 1572"+_f,_u+"renault/talisman/1generation-facelift/313341/"),
("adac_renault_talisman2_200_l334",_a+"Talisman berline BLUE dCi 200 Intens EDC 1688"+_f,_u+"renault/talisman/1generation-facelift/313344/"),
]
K=[x[0] for x in S]
V={"Audi":[("A3","8P","2","2.0 TFSI 200",1370,K[0]),("A3","8P","2","3.2 V6 250",1585,K[1]),("Q5","FY","1","2.0 TDI 150",1735,K[4])],
"Skoda":[("Fabia","6Y","2","2.0 115",1185,K[2]),("Fabia","6Y","2","1.2 HTP 54",1130,K[3])],
"Volkswagen":[("Tiguan","AD1","1","1.6 TDI 115",1590,K[5])],
"Renault":[("Talisman","L2M","2","1.8 TCe 225",1572,K[6]),("Talisman","L2M","2","2.0 Blue dCi 200",1688,K[7])]}

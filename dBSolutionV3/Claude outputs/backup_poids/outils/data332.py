LOT="Lot 332 (31 déc. 2026) : VW Polo, Golf, T-Cross, Skoda Octavia, Fabia"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog (colonne Herstellerangabe), lu le 31/12/2026 ; Leergewicht (EU) : "
S=[
("vw_de_polo_2017_l332","Volkswagen, Technik und Preise Der neue Polo 08/2017 (copie auto-motor-und-sport.de), lu le 31/12/2026 ; conducteur 68 kg, bagages 7 kg et reservoir a 90 % compris : 1.0 48 kW 1105"+_f,"https://professional.auto-motor-und-sport.de/static-download/news/4268620/VW_Polo_-_2017_08_03.pdf"),
("adac_vw_tcross16tdi_l332",_a+"T-Cross 1.6 TDI SCR 95 1365"+_f,"https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/t-cross/1generation/298772"),
("adac_vw_golf6_16tdi_l332",_a+"Golf VI 1.6 TDI 105 Comfortline 5 portes, boite 5 1314"+_f,"https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/vw/golf/vi/219045"),
("adac_skoda_fabiars_l332",_a+"Fabia 1.9 TDI RS 130 1320 (auto-data.net 1245, soit 75 kg de moins)"+_f,"https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/skoda/fabia/1generation-facelift/995589"),
("skoda_octaviatour_2010_l332","Skoda, catalogue Octavia Tour 2010 (copie allcarcentral.com), lu le 31/12/2026 ; conducteur 75 kg compris : berline 1.9 TDI PD 74 kW 1325"+_f,"https://allcarcentral.com/Skoda_pdf/Skoda_OctaviaTour_Catalogue_2010.pdf"),
]
K=[x[0] for x in S]
V={"Volkswagen":[("Polo","AW","1","1.0 MPI 65",1105,K[0]),("T-Cross","C1","1","1.6 TDI 95",1365,K[1]),("Golf","Mk6","1","1.6 TDI 105",1314,K[2])],
"Skoda":[("Fabia","6Y","2","RS 1.9 TDI 130",1320,K[3]),("Octavia","1U","2","1.9 TDI 100",1325,K[4])]}

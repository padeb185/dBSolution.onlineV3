LOT="Lot 363 (1er janv. 2027) : Peugeot Traveller, Renault Espace, Ford Tourneo Courier, Citroen Berlingo"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_citroen_berlingok9p2_130_l363",_a+"Berlingo M BlueHDi 130 Max, boite manuelle 6 1516"+_f,_u+"citroen/berlingo/3generation-facelift/333113/"),
("adac_peugeot_traveller_115_l363",_a+"Traveller L1 BlueHDi 115 Business (2017-2018), boite manuelle 6 1611"+_f,_u+"peugeot/traveller/1generation/277594/"),
("adac_peugeot_traveller_150_l363",_a+"Traveller L1 BlueHDi 150 Business (2019-2020), boite manuelle 6 1735"+_f,_u+"peugeot/traveller/1generation/304730/"),
("adac_peugeot_traveller_180_l363",_a+"Traveller L1 BlueHDi 180 Business EAT6 (2019-2020) (130 kW, 177 ch chez ADAC, 180 au referentiel) 1802"+_f,_u+"peugeot/traveller/1generation/304731/"),
("adac_peugeot_travellerp2_180_l363",_a+"Traveller L2 BlueHDi 180 Active EAT8 (130 kW, 177 ch chez ADAC, 180 au referentiel) 1953"+_f,_u+"peugeot/traveller/1generation-facelift/334846/"),
("adac_renault_espace5p2_160_l363",_a+"Espace BLUE dCi 160 Life EDC 1845"+_f,_u+"renault/espace/v-facelift/310536/"),
("adac_renault_espace5p2_200_l363",_a+"Espace BLUE dCi 200 Limited EDC 1845"+_f,_u+"renault/espace/v-facelift/310539/"),
("adac_ford_courier_15tdci75_l363",_a+"Tourneo Courier 1.5 TDCi 75 Ambiente, boite manuelle 5 1260"+_f,_u+"ford/tourneo-courier/1generation/241588/"),
("adac_ford_courier2_10eb_l363",_a+"Tourneo Courier 1.0 EcoBoost 125 Trend, boite manuelle 6 1517"+_f,_u+"ford/tourneo-courier/2generation/328909/"),
]
K=[x[0] for x in S]
V={"Citroën":[("Berlingo","K9","2","1.5 BlueHDi 130",1516,K[0])],
"Peugeot":[("Traveller","K0","1","1.6 BlueHDi 115",1611,K[1]),("Traveller","K0","1","2.0 BlueHDi 150",1735,K[2]),("Traveller","K0","1","2.0 BlueHDi 180",1802,K[3]),("Traveller","K0","2","2.0 BlueHDi 180",1953,K[4])],
"Renault":[("Espace","RFC","2","2.0 Blue dCi 160",1845,K[5]),("Espace","RFC","2","2.0 Blue dCi 200",1845,K[6])],
"Ford":[("Tourneo Courier","B460","1","1.5 TDCi 75",1260,K[7]),("Tourneo Courier","B795","1","1.0 EcoBoost 125",1517,K[8])]}

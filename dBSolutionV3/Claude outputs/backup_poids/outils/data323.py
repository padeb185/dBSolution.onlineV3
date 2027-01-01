LOT="Lot 323 (31 déc. 2026) : documents constructeurs Opel, Ford et Renault"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_o=", lu le 31/12/2026 ; Leergewicht inkl. Fahrer (70/156/EWG), conducteur compris"
_g=", lu le 31/12/2026 ; EG-Leergewicht avec conducteur 75 kg et reservoir a 90 %"
_e=" (lu dans l extrait de recherche)"
_t="https://www.opel-team-niedersachsen.de/media/files/"
_a="https://www.asf-autoservice.de/dateien/"
S=[
("opel_de_insignia_2014_l323","Opel, Preise und technische Daten Insignia, 02/07/2014"+_o+", berline : 2.0 CDTI 140 manuelle 1613"+_f,_t+"Insignia-A-2014-07-02.pdf"),
("opel_de_insignia_2015_l323","Opel, Preise und technische Daten Insignia, 16/11/2015"+_o+", berline : 2.0 CDTI 170 traction manuelle 1664"+_f,_t+"Insignia-A-2015-11-16a.pdf"),
("opel_de_zafira_2014_l323","Opel, Preise und technische Daten Zafira Tourer, 23/06/2014"+_o+", 5 places : 2.0 CDTI 110 1716"+_f,_t+"Zafira-Tourer-2014-06-23.pdf"),
("opel_de_cascada_2014_l323","Opel, Preise und technische Daten Cascada, 23/06/2014"+_o+" : 1.4 Turbo 120 1701"+_f,_t+"Cascada-2014-06-23.pdf"),
("opel_de_corsa_d_2013_l323","Opel, Preise und technische Daten Corsa, 24/06/2013"+_o+", 3 portes : 1.4 Turbo 120 1214"+_f,_t+"Corsa-D-2013-06-24.pdf"),
("opel_de_astra_gtc_2013_l323","Opel, Preise und technische Daten Astra GTC, 18/12/2013, lu le 31/12/2026, carrosserie GTC 3 portes, valeur du tableau des poids : 1.6 SIDI Turbo 200 1503"+_f,_t+"Astra-J-GTC-2013-12-18.pdf"),
("ford_de_galaxy_2021_l323","Ford Allemagne, liste de prix Galaxy, 21/06/2021 (copie concessionnaire)"+_g+" : 2.0 EcoBlue 150 manuelle 1924 ; 2.0 EcoBlue 190 automatique traction 1935 ; 2.5 Hybrid 190 1928 (1978 en 7 places)"+_f,_a+"2021.06.21_KPL_Galaxy_DE22108103DE_Cs.pdf"),
("ford_de_kuga_2021_l323","Ford Allemagne, liste de prix Kuga, 15/11/2021 (copie concessionnaire)"+_g+" : 2.5 Hybrid 190 traction 1701"+_f,_a+"2021.11.15_KPL_Kuga_DE22109106DE_E_s.pdf"),
("renault_pf_koleos_l323","Renault, brochure Koleos (Polynesie francaise), lu le 31/12/2026 ; MVODM SANS conducteur, donc environ 75 kg sous la masse UE : Blue dCi 150 X-Tronic 1683 ; Blue dCi 190 X-Tronic 4x4 1770"+_e+_f,"https://www.renault.pf/CountriesData/Tahiti/images/Brochures/RENAULT_Koleos_brochure_FR.pdf"),
("renault_spm_koleos_l323","Renault, brochure Koleos (site renaultcanada.com), lu le 31/12/2026 ; MVODM mini, conducteur non precise : TCe 160 EDC 1515"+_e+_f,"https://www.renaultcanada.com/gpc/_media/Document/brochure-renault-koleos.pdf"),
]
K=[x[0] for x in S]
G=("Galaxy","CD539","1");H=("Koleos","HZG","2");I=("Insignia","Insignia A","2")
V={"Opel":[I+("2.0 CDTI 140",1613,K[0]),I+("2.0 CDTI 170",1664,K[1]),("Zafira","Zafira C","1","2.0 CDTI 110",1716,K[2]),
("Cascada","Cascada","1","1.4 Turbo 120",1701,K[3]),("Corsa","Corsa D","2","1.4 Turbo 120",1214,K[4]),("Astra","Astra J","1","1.6 SIDI Turbo 200",1503,K[5])],
"Ford":[G+("2.0 EcoBlue 150",1924,K[6]),G+("2.0 EcoBlue 190",1935,K[6]),G+("Hybrid 190",1928,K[6]),("Kuga","C482","1","2.5 Hybrid 190",1701,K[7])],
"Renault":[H+("1.7 Blue dCi 150",1683,K[8]),H+("2.0 Blue dCi 190",1770,K[8]),H+("1.3 TCe 160",1515,K[9])]}

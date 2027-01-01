LOT="Lot 322 (31 déc. 2026) : documents constructeurs Opel et Renault"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_o=", lu le 31/12/2026 ; Leergewicht inkl. Fahrer (70/156/EWG), conducteur compris"
_n=" ; conducteur non precise dans le document"
_e=" (lu dans l extrait de recherche)"
_a="https://autocatalogarchive.com/wp-content/uploads/"
_t="https://www.opel-team-niedersachsen.de/media/files/"
S=[
("opel_de_corsa_e_2015_l322","Opel, Preise und technische Daten Corsa, 30/03/2015"+_o+", 3 portes : 1.2 70 1120 ; 1.4 90 1141 ; 1.4 Turbo 100 1199 ; 1.4 Turbo 150 1214"+_f,_t+"Corsa-E-2015-03-30.pdf"),
("opel_de_astra_j_2012_l322","Opel, Preise und technische Daten Astra, 19/11/2012"+_o+", 5 portes : 1.6 115 1393"+_f,_t+"Astra-J-2012-11-19_alle.pdf"),
("opel_de_astra_k_2016_l322","Opel, Preise und technische Daten Astra, 01/03/2016"+_o+", 5 portes : 1.4 100 1244"+_f,"https://www.opel-niedersachsen.de/media/files/Astra-K-2016-03-01.pdf"),
("opel_de_mokka_x_2018_l322","Opel, Preise und technische Daten Mokka X, 26/02/2018"+_o+" : 1.4 Direct Injection Turbo 112 kW (152) 4x4 automatique 1481"+_f,_t+"Mokka-X-2018-02-26_07600-1801.pdf"),
("renault_fr_clio3_2011_l322","Renault France, brochure Clio, 31/03/2011 (copie autocatalogarchive.com), lu le 31/12/2026 ; MVODM"+_n+", 3 portes : dCi 75 1165 ; dCi 90 1165"+_f,_a+"2022/02/Renault-Clio-2011-FR.pdf"),
("renault_clio4_fiche_l322","Renault, fiche technique Nouvelle Clio (copie planeterenault.com), lu le 31/12/2026 ; masse a vide en ordre de marche"+_n+" : 1.2 16v 75 980 ; dCi 75 1071 (695 avant + 376 arriere)"+_e+_f,"https://www.vps5.planeterenault.com/UserFiles/files/doc/Nouvelle_Clio_Fiche_Tech_FR.pdf"),
("renault_ch_clio_2017_l322","Renault Suisse, liste de prix Clio 13.7, novembre 2017 (copie scribd.com), lu le 31/12/2026 ; poids a vide en ordre de marche : 1.2 16v 75 1134 (75 kg de plus que la brochure francaise de fevrier 2018, 1059)"+_e+_f,"https://www.scribd.com/document/653755779/nouvelle-clio-ch-fr-liste-de-prix-2"),
("renault_fr_clio4_2018_l322","Renault France, brochure Clio, fevrier 2018 (copie cliocup.fr), lu le 31/12/2026 ; MVODM sans option"+_n+", berline : dCi 75 1090"+_f,"https://www.cliocup.fr/IMG/pdf/brochure_clio_fr.pdf"),
("renault_fr_megane4_2020_l322","Renault France, brochure Megane 2020 (copie autocatalogarchive.com), lu le 31/12/2026 ; MVODM mini"+_n+", berline, colonnes lues dans l ordre du document : Blue dCi 150 EDC 1443"+_f,_a+"2020/02/Renault-Megane-2020-FR.pdf"),
("renault_scenic3_fiche_l322","Renault, caracteristiques techniques Scenic (copie planeterenault.com), lu le 31/12/2026 ; masse a vide en ordre de marche"+_n+" : dCi 150 automatique 1577"+_f,"https://www.planeterenault.com/UserFiles/files/doc/Scenic3Tech.pdf"),
]
K=[x[0] for x in S]
C=("Corsa","Corsa E","1")
V={"Opel":[C+("1.2 70",1120,K[0]),C+("1.4 90",1141,K[0]),C+("1.4 Turbo 100",1199,K[0]),C+("1.4 Turbo 150",1214,K[0]),
("Astra","Astra J","1","1.6 115",1393,K[1]),("Astra","Astra K","1","1.4 100",1244,K[2]),("Mokka","Mokka A","1","1.4 Turbo 152",1481,K[3])],
"Renault":[("Clio","R","2","1.5 dCi 75",1165,K[4]),("Clio","R","2","1.5 dCi 90",1165,K[4]),
("Clio","X98","1","1.2 16v 75",980,K[5]),("Clio","X98","1","1.5 dCi 75",1071,K[5]),
("Clio","X98","2","1.2 16v 75",1134,K[6]),("Clio","X98","2","1.5 dCi 75",1090,K[7]),
("Mégane","B9A","1","1.7 Blue dCi 150",1443,K[8]),("Scénic","JZ","1","2.0 dCi 150",1577,K[9])]}

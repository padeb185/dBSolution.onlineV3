LOT="Lot 324 (31 déc. 2026) : documents constructeurs Ford et Citroën"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_g=" (copie concessionnaire), lu le 31/12/2026 ; EG-Leergewicht avec conducteur 75 kg et reservoir a 90 %"
_e=" (lu dans l extrait de recherche)"
_n=" ; conducteur non precise dans la partie lue"
_a="https://www.asf-autoservice.de/dateien/"
_p="https://blog.le-parnass.com/catalogue_pdf/"
S=[
("ford_de_smax_2021_l324","Ford Allemagne, liste de prix S-MAX, 15/01/2021"+_g+" : 2.0 EcoBlue 150 manuelle 1901 ; 2.0 EcoBlue 190 automatique traction 1905 ; 2.5 Hybrid 190 5 places 1902"+_f,_a+"Preisliste-SMAX-15.01-2021.pdf.pdf"),
("ford_de_puma_2020_l324","Ford Allemagne, liste de prix Puma, 25/11/2020"+_g+" : 1.5 EcoBlue 120 1348"+_f,_a+"Preisliste-Puma-25.11.2020.pdf.pdf"),
("ford_de_focus_st_2020_l324","Ford Allemagne, liste de prix Focus ST, 24/11/2020"+_g+", 5 portes : 2.0 EcoBlue 190 manuelle 1548"+_f,_a+"Preisliste-FocusST-24.11-2020.pdf.pdf"),
("ford_de_connect_2022_l324","Ford Allemagne, liste de prix Tourneo Connect, 21/02/2022"+_g+", empattement court, manuelle : 1.5 EcoBoost 114 1542 ; 2.0 EcoBlue 102 1610 ; 2.0 EcoBlue 122 1610"+_f,_a+"Preisliste-Ford-Tourneo-Connect-gueltig-ab-21.02.2022-Bestellnummer-DE22197157DE-21.02.2022.pdf"),
("citroen_ct_c5_2011_l324","Citroen, caracteristiques techniques C5 berline, octobre 2011 (copie), lu le 31/12/2026 ; masse a vide mini CEE"+_n+" : V6 HDi 240 1766"+_f,_p+"citroen_c5_speck.pdf"),
("citroen_ct_cactus_2014_l324","Citroen, caracteristiques techniques C4 Cactus, octobre 2014 (copie), lu le 31/12/2026 ; masse a vide mini CEE"+_n+" : PureTech 75 965"+_e+_f,_p+"citroen_c4_cactus_equipment.pdf"),
("citroen_ct_c4_1026_l324","Citroen, caracteristiques techniques C4, octobre 2026, lu le 31/12/2026 ; masse a vide mini CEE"+_n+" : hybride avec moteur thermique 100 kW (136) 1328"+_e+_f,"https://www.citroen.fr/content/dam/citroen/france/showroom/b2c/technical-file/10-26/ct-c4-01102026.pdf"),
]
K=[x[0] for x in S]
M=("S-Max","CD539","1");T=("Tourneo Connect","SK8","1")
V={"Ford":[M+("2.0 EcoBlue 150",1901,K[0]),M+("2.0 EcoBlue 190",1905,K[0]),M+("Hybrid 190",1902,K[0]),
("Puma","J2K","1","1.5 EcoBlue 120",1348,K[1]),("Focus","C519","1","ST 2.0 EcoBlue 190",1548,K[2]),
T+("1.5 EcoBoost 114",1542,K[3]),T+("2.0 EcoBlue 102",1610,K[3]),T+("2.0 EcoBlue 122",1610,K[3])],
"Citroën":[("C5","RD","2","3.0 HDi V6 240",1766,K[4]),("C4 Cactus","E3","1","1.2 PureTech 75",965,K[5]),("C4","C41","2","1.2 Hybrid 136 e-DCS6",1328,K[6])]}

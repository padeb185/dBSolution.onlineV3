LOT="Lot 435 bis (1er janv. 2027) : Acura TLX, communiques du constructeur"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur), converti de livres en kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="Acura News (site de presse du constructeur), extrait lu le 01/01/2027 : "
S=[
("acura_news_tlx_2015_l435",_a+"2015 TLX Specifications and Features, Curb Weight TLX (2.4) 3483 lb = 1580 kg, TLX V-6 (3.5, traction) 3585 lb = 1626 kg"+_f,"https://www.hondanews.com/en-US/releases/release-f80159b6590d4549ad9bd60d00f0e44c-2015-acura-tlx-specifications-and-features"),
("acura_news_tlx_2021_l435",_a+"2021 TLX Specifications & Features, Curb Weight TLX FWD 3709 lb = 1682 kg, TLX Type S SH-AWD 4221 lb = 1915 kg"+_f,"https://acuranews.com/en-US/releases/release-53541be6030b25a47a2899aba1119170-2021-tlx-specifications-features-5202021"),
]
K=[x[0] for x in S]
V={"Acura":[("TLX","UB1","1","2.4 210",1580,K[0]),("TLX","UB1","1","3.5 V6 294",1626,K[0]),("TLX","UB5","1","2.0 Turbo 276",1682,K[1]),("TLX","UB5","1","Type S 3.0 V6 Turbo 360",1915,K[1])]}

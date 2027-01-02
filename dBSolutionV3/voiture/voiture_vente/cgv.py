"""
Conditions générales de vente (modèles standard) pour la vente d'un véhicule.

- articles_professionnel(pays) : vente par un professionnel (dBSolution : garage, négociant), imprimées
  en dernière page de la facture de vente. Modifiables par la Direction (facture.ConditionsGenerales,
  type VENTE) ; tant qu'elles ne sont pas personnalisées, le modèle standard du pays de la société
  s'applique.
- articles_particulier(pays) : vente entre particuliers (CarsCosts, particulier.VenteParticulier),
  jointes au certificat de cession.

Variantes : Belgique (BE), France (FR) et un texte général pour les autres pays.
Sources (vérifiées en décembre 2026) :
  BE : garantie légale (anc. C. civ. art. 1649bis à 1649nonies, loi du 20 mars 2022) : 2 ans, réductible à
       1 an minimum pour un bien d'occasion si convenu ; défaut présumé exister pendant le délai de garantie.
       AR du 5 avril 2019 (contrats de vente de véhicules automoteurs) : acompte limité à 15 %, check-list
       pour l'occasion vendue à un consommateur. Loi du 11 juin 2004 : Car-Pass.
  FR : C. consom. L217-3 (2 ans), L217-7 (présomption 12 mois pour un bien d'occasion), L217-21 (garantie
       commerciale) ; C. civ. 1641 à 1649 (vices cachés, action dans les 2 ans de la découverte).
  UE : droit de rétractation de 14 jours pour les contrats à distance ou hors établissement (dir. 2011/83).
⚠ Modèles généraux : ce ne sont pas des avis juridiques. Les passages entre crochets sont à compléter.
"""
from django.utils.translation import gettext as _


def _plafond_especes(pays):
    """Maximum légal en espèces pour un achat à un professionnel (ou vendu à un professionnel), ou None."""
    if not pays:
        return None
    from facture.paiements import plafond_especes
    return plafond_especes(pays, vehicule=True)


def _pays(pays):
    pays = (pays or "").upper()
    return pays if pays in ("BE", "FR") else "AUTRE"


# ---------------------------------------------------------------------------------------------------
# Vente par un professionnel
# ---------------------------------------------------------------------------------------------------
def articles_professionnel(pays=None):
    p = _pays(pays)
    articles = [
        (_("Champ d'application"),
         _("Les présentes conditions générales s'appliquent à toute vente de véhicule neuf ou d'occasion par le "
           "vendeur. Elles complètent le bon de commande et la facture ; les conditions particulières qui y "
           "figurent prévalent. Les conditions de l'acheteur ne s'appliquent qu'avec l'accord écrit du vendeur.")),
    ]

    commande = _("La vente est conclue par la signature du bon de commande (ou de la facture) par les deux "
                 "parties. L'acompte éventuel est déduit du prix.")
    if p == "BE":
        commande += " " + _("Sauf accord de l'acheteur, l'acompte ne peut dépasser 15 % du prix total du véhicule.")
    articles.append((_("Commande et acompte"), commande))

    articles.append((_("Prix"),
        _("Le prix indiqué sur le bon de commande est ferme et non révisable. Pour un acheteur consommateur, il "
          "s'entend toutes taxes comprises. Les frais d'immatriculation, de plaque, de livraison et les options "
          "ne sont dus que s'ils sont mentionnés sur le bon de commande ou la facture.")))

    paiement = _("Le solde est payé au plus tard à la livraison, sauf autre échéance convenue par écrit. En cas "
                 "de retard, les sommes dues peuvent produire des intérêts de retard dans les limites prévues par "
                 "la loi.")
    plafond = _plafond_especes(pays)
    if plafond:
        paiement += " " + _("Les paiements en espèces sont limités au plafond légal (%(plafond)s).") % {
            "plafond": plafond["texte"]}
    articles.append((_("Paiement"), paiement))

    articles.append((_("Réserve de propriété et transfert des risques"),
        _("Le véhicule reste la propriété du vendeur jusqu'au paiement complet du prix. Les risques passent à "
          "l'acheteur à la livraison. À partir de la livraison, l'acheteur est seul responsable de l'assurance, "
          "de l'immatriculation à son nom et des infractions commises avec le véhicule.")))

    articles.append((_("Livraison"),
        _("Le véhicule est livré ou enlevé à la date et au lieu convenus. Si cette date est dépassée, l'acheteur "
          "peut mettre le vendeur en demeure de livrer dans un délai supplémentaire raisonnable ; à défaut de "
          "livraison dans ce délai, il peut résoudre la vente et obtenir le remboursement immédiat des sommes "
          "versées. L'acheteur vérifie le véhicule à la livraison et signale aussitôt par écrit tout défaut "
          "apparent.")))

    if p == "BE":
        documents = _("Le vendeur remet les documents mentionnés sur la facture, notamment le certificat "
                      "d'immatriculation, le certificat de conformité et, pour un véhicule d'occasion, le Car-Pass "
                      "et le certificat de contrôle technique requis pour la vente. Pour un véhicule d'occasion "
                      "vendu à un consommateur, la check-list prévue par l'arrêté royal du 5 avril 2019 est jointe "
                      "au bon de commande. L'acheteur fait immatriculer le véhicule à son nom ; la plaque "
                      "d'immatriculation reste la propriété de son titulaire.")
    elif p == "FR":
        documents = _("Le vendeur remet les documents mentionnés sur la facture, notamment le certificat "
                      "d'immatriculation barré et signé, le certificat de cession, un certificat de situation "
                      "administrative de moins de 15 jours et, pour un véhicule de plus de 4 ans, le procès-verbal "
                      "de contrôle technique de moins de 6 mois. Le vendeur déclare la cession ; l'acheteur fait "
                      "immatriculer le véhicule à son nom dans le mois. Le kilométrage est indiqué « garanti » ou "
                      "« non garanti ».")
    else:
        documents = _("Le vendeur remet les documents mentionnés sur la facture (certificat d'immatriculation, "
                      "certificat de conformité, historique d'entretien, contrôle technique selon la législation "
                      "du pays). L'acheteur fait immatriculer le véhicule à son nom dans le délai légal.")
    articles.append((_("Documents et immatriculation"), documents))

    if p == "BE":
        legale = _("L'acheteur consommateur bénéficie de la garantie légale de conformité (articles 1649bis et "
                   "suivants de l'ancien Code civil) : le vendeur répond de tout défaut de conformité existant à la "
                   "livraison et qui apparaît dans un délai de deux ans. Pour un véhicule d'occasion, ce délai est "
                   "ramené à un an lorsque cette réduction est expressément mentionnée sur le bon de commande ou la "
                   "facture. Un défaut qui apparaît pendant le délai de garantie est présumé exister à la "
                   "livraison, sauf preuve contraire. L'acheteur informe le vendeur du défaut dans les deux mois "
                   "de sa constatation ; l'action se prescrit par un an à compter de cette constatation, sans "
                   "pouvoir expirer avant la fin du délai de garantie. L'acheteur a droit à la réparation ou au "
                   "remplacement, et à défaut à une réduction du prix ou à la résolution de la vente. L'usure "
                   "normale d'un véhicule d'occasion, compte tenu de son âge et de son kilométrage, n'est pas un "
                   "défaut de conformité.")
    elif p == "FR":
        legale = _("L'acheteur consommateur bénéficie de la garantie légale de conformité (articles L217-3 et "
                   "suivants du Code de la consommation) pendant deux ans à compter de la délivrance. Tout défaut "
                   "qui apparaît dans les vingt-quatre mois (douze mois pour un véhicule d'occasion) est présumé "
                   "exister à la délivrance, sauf preuve contraire. L'acheteur a droit à la réparation ou au "
                   "remplacement, et à défaut à une réduction du prix ou à la résolution de la vente. Il bénéficie "
                   "aussi de la garantie des vices cachés (articles 1641 à 1649 du Code civil), à exercer dans les "
                   "deux ans de la découverte du vice. L'usure normale d'un véhicule d'occasion, compte tenu de son "
                   "âge et de son kilométrage, n'est pas un défaut de conformité.")
    else:
        legale = _("L'acheteur consommateur bénéficie de toutes les garanties légales prévues par la loi qui lui "
                   "est applicable ; les présentes conditions ne les limitent pas. L'usure normale d'un véhicule "
                   "d'occasion, compte tenu de son âge et de son kilométrage, n'est pas un défaut.")
    legale += " " + _("Entre professionnels, la garantie légale de conformité des consommateurs ne s'applique "
                      "pas ; la garantie des vices cachés s'applique dans les limites permises par la loi.")
    articles.append((_("Garantie légale"), legale))

    articles.append((_("Garantie commerciale"),
        _("La garantie commerciale éventuelle et sa durée sont indiquées sur la facture. Elle s'ajoute à la "
          "garantie légale sans la réduire. Sauf mention contraire, elle ne couvre pas les pièces d'usure "
          "(pneus, freins, embrayage, balais, ampoules…), les dommages dus à un accident, à un mauvais usage, à "
          "un entretien non conforme aux prescriptions du constructeur, à une modification du véhicule ou à "
          "une utilisation en compétition. Pour la faire jouer, l'acheteur s'adresse d'abord au vendeur.")))

    articles.append((_("Droit de rétractation"),
        _("Une vente conclue dans l'établissement du vendeur ne donne pas droit à rétractation. Si la vente est "
          "conclue à distance ou hors établissement avec un consommateur, celui-ci peut se rétracter sans motif "
          "dans les quatorze jours de la réception du véhicule, en le notifiant au vendeur. Le vendeur rembourse "
          "les sommes reçues dans les quatorze jours de cette notification ; il peut attendre le retour du "
          "véhicule. Les frais de retour et la dépréciation due à une utilisation au-delà de ce qui est "
          "nécessaire pour l'essayer sont à la charge de l'acheteur.")))

    articles.append((_("Reprise d'un véhicule"),
        _("La valeur de reprise d'un véhicule de l'acheteur est fixée d'après l'état, le kilométrage et les "
          "documents déclarés lors de la commande. Si le véhicule repris diffère de cette description au moment "
          "de sa remise, la valeur de reprise peut être revue ; à défaut d'accord, l'acheteur peut renoncer à la "
          "reprise. Le véhicule repris doit être libre de tout gage et de tout financement non soldé.")))

    articles.append((_("Données personnelles"),
        _("Les données de l'acheteur sont traitées par le vendeur pour exécuter la vente, respecter ses obligations "
          "légales (comptabilité, immatriculation) et gérer la garantie, conformément au RGPD. Elles ne sont "
          "communiquées qu'aux tiers nécessaires (administration, assureurs, financeurs) et sont conservées "
          "pendant la durée légale. L'acheteur peut exercer ses droits d'accès, de rectification et "
          "d'opposition auprès du vendeur.")))

    if p == "BE":
        litiges = _("En cas de litige, les parties cherchent d'abord une solution à l'amiable. L'acheteur "
                    "consommateur peut s'adresser gratuitement au Service de médiation pour le consommateur "
                    "(mediationconsommateur.be) ou à la Commission de conciliation Automobile. À défaut d'accord, "
                    "le litige relève des tribunaux compétents ; le droit belge s'applique, sans priver le "
                    "consommateur de la protection que lui accorde la loi de son pays de résidence.")
    elif p == "FR":
        litiges = _("En cas de litige, les parties cherchent d'abord une solution à l'amiable. L'acheteur "
                    "consommateur peut recourir gratuitement au médiateur de la consommation du vendeur : "
                    "[nom, adresse et site web du médiateur]. À défaut d'accord, le litige relève des tribunaux "
                    "compétents ; le droit français s'applique, sans priver le consommateur de la protection que lui "
                    "accorde la loi de son pays de résidence.")
    else:
        litiges = _("En cas de litige, les parties cherchent d'abord une solution à l'amiable, le cas échéant par "
                    "une médiation. À défaut d'accord, le litige relève des tribunaux compétents ; la loi du pays du "
                    "vendeur s'applique, sans priver le consommateur de la protection que lui accorde la loi de son "
                    "pays de résidence.")
    articles.append((_("Litiges et droit applicable"), litiges))
    return articles


# ---------------------------------------------------------------------------------------------------
# Vente entre particuliers
# ---------------------------------------------------------------------------------------------------
def articles_particulier(pays=None):
    p = _pays(pays)
    articles = [
        (_("Objet"),
         _("Le vendeur, agissant comme particulier, vend à l'acheteur le véhicule décrit dans le certificat de "
           "cession, au prix et aux conditions qui y figurent. La vente est conclue directement entre les "
           "parties, sans intermédiaire professionnel.")),
    ]

    paiement = _("Le prix est payé au plus tard à la livraison. Le véhicule reste la propriété du vendeur "
                 "jusqu'au paiement complet ; les clés et les documents sont remis à ce moment.")
    plafond = _plafond_especes(pays)
    if plafond:
        paiement += " " + _("Si l'acheteur est un professionnel, les paiements en espèces sont limités au plafond "
                            "légal (%(plafond)s).") % {"plafond": plafond["texte"]}
    articles.append((_("Prix et paiement"), paiement))

    articles.append((_("Livraison et responsabilité"),
        _("À compter de la date et de l'heure de livraison indiquées sur le certificat de cession, l'acheteur "
          "est seul responsable du véhicule : assurance, infractions, frais de stationnement et immatriculation à "
          "son nom. Le vendeur résilie son assurance à partir de ce moment.")))

    if p == "BE":
        documents = _("Le vendeur remet le certificat d'immatriculation, le certificat de conformité, le Car-Pass "
                      "et le certificat de contrôle technique pour la vente, ainsi que les documents cochés sur le "
                      "certificat de cession. La plaque d'immatriculation reste la propriété du vendeur, qui la "
                      "fait radier ; l'acheteur fait immatriculer le véhicule à son nom.")
    elif p == "FR":
        documents = _("Le vendeur remet le certificat d'immatriculation barré et signé, un certificat de situation "
                      "administrative de moins de 15 jours et, pour un véhicule de plus de 4 ans, le procès-verbal "
                      "de contrôle technique de moins de 6 mois, ainsi que les documents cochés sur le certificat de "
                      "cession. Le vendeur déclare la cession ; l'acheteur fait immatriculer le véhicule à son nom "
                      "dans le mois.")
    else:
        documents = _("Le vendeur remet le certificat d'immatriculation et les documents cochés sur le certificat "
                      "de cession. L'acheteur fait immatriculer le véhicule à son nom dans le délai légal.")
    articles.append((_("Documents et immatriculation"), documents))

    articles.append((_("État du véhicule et kilométrage"),
        _("L'acheteur a pu examiner et essayer le véhicule avant la vente. Il l'achète dans l'état où il se "
          "trouve, avec les défauts connus mentionnés sur le certificat de cession. Le vendeur déclare que le "
          "kilométrage affiché correspond, à sa connaissance, au kilométrage réel, et que le véhicule est libre de "
          "tout gage, de toute opposition et n'a pas été déclaré volé.")))

    articles.append((_("Garanties"),
        _("La garantie légale de conformité des consommateurs ne s'applique pas à une vente entre particuliers. "
          "Le vendeur reste tenu des vices cachés qu'il connaissait et n'a pas signalés ; il n'est pas tenu des "
          "vices cachés qu'il ignorait, cette exclusion étant acceptée par l'acheteur dans la mesure permise par "
          "la loi. Une garantie commerciale n'existe que si elle figure sur le certificat de cession.")))

    articles.append((_("Données personnelles"),
        _("Les coordonnées échangées servent uniquement à la vente et aux démarches administratives qui en "
          "découlent ; elles ne sont pas transmises à des tiers, sauf aux autorités et aux assureurs si "
          "nécessaire.")))

    articles.append((_("Litiges"),
        _("Les parties cherchent d'abord une solution à l'amiable. À défaut, le litige est porté devant le "
          "tribunal compétent ; la loi du pays de résidence du vendeur s'applique.")))
    return articles


def texte(articles):
    """Texte éditable : « n. Titre », retour à la ligne, texte ; une ligne vide entre deux articles."""
    return "\n\n".join(f"{i}. {titre}\n{contenu}" for i, (titre, contenu) in enumerate(articles, 1))


def texte_professionnel(pays=None):
    return texte(articles_professionnel(pays))


def texte_particulier(pays=None):
    return texte(articles_particulier(pays))


def blocs(texte_cgv):
    """Découpe un texte de conditions en blocs {titre, texte} (comme le contrat de location)."""
    resultat = []
    for bloc in (texte_cgv or "").replace("\r\n", "\n").split("\n\n"):
        bloc = bloc.strip()
        if bloc:
            titre, _sep, contenu = bloc.partition("\n")
            resultat.append({"titre": titre, "texte": contenu} if contenu else {"titre": "", "texte": titre})
    return resultat


def conditions_vente_pdf(societe):
    """
    Conditions à imprimer sur la facture de vente : [] si la Direction les a désactivées, ses conditions si
    elle les a rédigées, sinon le modèle standard du pays de la société.
    """
    from facture.models import ConditionsGenerales
    from core.pays import pays_societe
    if societe is None:
        return []
    cg = ConditionsGenerales.objects.filter(societe=societe, type_conditions=ConditionsGenerales.Type.VENTE).first()
    if cg is not None and not cg.actif:
        return []
    if cg is not None and cg.texte.strip():
        return [{"titre": cg.titre, "texte": cg.texte}]
    return [{"titre": _("Conditions générales de vente de véhicules"), "texte": texte_professionnel(pays_societe(societe))}]

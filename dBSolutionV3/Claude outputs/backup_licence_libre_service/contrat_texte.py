"""
Contrat type de fourniture de la solution logicielle (SaaS) et conditions générales de vente – entre entreprises (B2B).

Le texte est un modèle : il est modifiable par version dans le tableau de bord admin. Les variables entre
doubles accolades sont remplacées à l'affichage (voir VARIABLES). Mise en forme simple :
« # » titre, « ## » article, « - » liste, ligne vide = nouveau paragraphe, **gras**.

Points d'attention (droit belge, à faire valider par un avocat) :
- Livre VI, titre 3/1 du Code de droit économique (clauses abusives entre entreprises, depuis le 01/12/2020) :
  pas de modification unilatérale du prix ou des conditions sans raison valable → préavis et droit de résiliation ;
  clauses claires et compréhensibles (art. VI.91/2).
- Pas d'exonération pour dol, faute grave ou intentionnelle, ni pour les atteintes à la vie ou à l'intégrité physique.
- Loi du 2 août 2002 (retard de paiement entre entreprises) : intérêts de plein droit et indemnité forfaitaire.
- RGPD : le fournisseur agit comme sous-traitant (art. 28) pour les données traitées pour le compte du client.
- Réservé aux professionnels : un consommateur bénéficie de règles impératives (droit de rétractation, etc.).
"""

VARIABLES = {
    "fournisseur_nom": "Dénomination du fournisseur",
    "fournisseur_forme": "Forme juridique du fournisseur",
    "fournisseur_bce": "Numéro d'entreprise (BCE) du fournisseur",
    "fournisseur_tva": "Numéro de TVA du fournisseur",
    "fournisseur_adresse": "Siège du fournisseur",
    "fournisseur_email": "Adresse e-mail du fournisseur",
    "fournisseur_site": "Site internet du fournisseur",
    "tribunal": "Tribunal compétent",
    "client_nom": "Dénomination du client",
    "client_tva": "Numéro de TVA du client",
    "client_adresse": "Siège du client",
    "client_representant": "Représentant du client",
    "delai_paiement": "Délai de paiement (jours)",
    "jours_grace": "Délai de grâce après l'échéance (jours)",
    "preavis_modification": "Préavis de modification (jours)",
    "restitution_donnees": "Délai de restitution des données (jours)",
    "version": "Version du contrat",
    "date_vigueur": "Date d'entrée en vigueur",
    "date": "Date du document",
}

TEXTE_DEFAUT = """# Contrat de fourniture de la solution logicielle et conditions générales de vente

Version {{version}} – en vigueur depuis le {{date_vigueur}}

**Entre** {{fournisseur_nom}} {{fournisseur_forme}}, dont le siège est établi {{fournisseur_adresse}}, inscrite à la BCE sous le numéro {{fournisseur_bce}} (TVA {{fournisseur_tva}}), ci-après « le Fournisseur »,

**et** {{client_nom}}, dont le siège est établi {{client_adresse}}, TVA {{client_tva}}, représentée par {{client_representant}}, ci-après « le Client ».

## Article 1 – Objet et champ d'application

Le présent contrat et ses conditions générales de vente (ci-après « le Contrat ») règlent la mise à disposition, sous forme de service en ligne (SaaS), de la solution logicielle {{fournisseur_nom}} (ci-après « la Solution ») et des services associés.

La Solution est réservée aux entreprises au sens du Code de droit économique. Le Client déclare agir dans le cadre de son activité professionnelle.

Le Contrat prévaut sur les conditions générales d'achat du Client, sauf accord écrit et exprès du Fournisseur. Il est complété par la page « Licence » de la Solution (tarif, période, modules), qui en fait partie intégrante.

## Article 2 – Conclusion du Contrat et preuve

Le Contrat est conclu par l'acceptation électronique du Client dans la Solution (case à cocher et confirmation) ou par sa signature. Le Fournisseur conserve la date, l'heure, l'utilisateur, l'adresse IP et l'empreinte du texte accepté.

Les parties conviennent que ces enregistrements, ainsi que les journaux techniques de la Solution, constituent une preuve valable de l'acceptation, des opérations effectuées et des communications échangées, sauf preuve contraire.

## Article 3 – Droit d'utilisation

Le Fournisseur concède au Client, pour la durée du Contrat et moyennant le paiement du prix, un droit d'utilisation non exclusif, non cessible et non transférable de la Solution, limité aux besoins internes du Client et au nombre d'utilisateurs et de modules souscrits.

Il est interdit au Client notamment :
- de copier, modifier, décompiler ou désassembler la Solution, sauf dans les limites autorisées par la loi ;
- de la revendre, la louer, la mettre à disposition de tiers ou l'exploiter au profit de tiers ;
- de partager ses identifiants ou de contourner les mesures de sécurité ou de limitation d'accès ;
- d'utiliser la Solution de manière illicite, contraire au Contrat ou susceptible de nuire à son fonctionnement ou à d'autres clients.

## Article 4 – Propriété intellectuelle

La Solution, son code, ses bases de données, sa documentation, ses marques et logos restent la propriété exclusive du Fournisseur ou de ses concédants. Le Contrat ne transfère aucun droit de propriété au Client.

Les données encodées par le Client restent sa propriété (article 9). Les suggestions d'amélioration communiquées par le Client peuvent être librement utilisées par le Fournisseur.

## Article 5 – Prix, facturation et paiement

Le prix est celui du tarif en vigueur affiché sur la page « Licence » au moment de la souscription ou du renouvellement, selon le nombre d'utilisateurs, les modules et la période choisie (mensuelle ou annuelle). Les prix s'entendent hors TVA.

La licence est payable d'avance, par prélèvement automatique, carte ou virement, au plus tard {{delai_paiement}} jours après la date de la facture, sauf paiement en ligne immédiat.

Le Fournisseur peut adapter son tarif pour une raison valable (indexation, évolution des coûts, nouvelles fonctionnalités) moyennant un préavis d'au moins {{preavis_modification}} jours. La modification s'applique à partir de l'échéance suivante. Le Client qui ne l'accepte pas peut résilier le Contrat avant son entrée en vigueur, sans frais.

## Article 6 – Retard de paiement et suspension

Toute somme impayée à l'échéance produit de plein droit et sans mise en demeure des intérêts au taux prévu par la loi du 2 août 2002 concernant la lutte contre le retard de paiement dans les transactions commerciales, ainsi qu'une indemnité forfaitaire pour frais de recouvrement conforme à cette loi, sans préjudice d'une indemnisation des frais de recouvrement supérieurs dûment justifiés.

À défaut de paiement à l'échéance, la Solution reste accessible normalement pendant {{jours_grace}} jours. Passé ce délai, et après un rappel resté sans effet, le Fournisseur peut limiter l'accès à la consultation (lecture seule) jusqu'au paiement complet. Les données du Client ne sont pas supprimées pendant la suspension.

## Article 7 – Durée, renouvellement et résiliation

Le Contrat prend effet à son acceptation pour la période souscrite (un mois ou un an) et se renouvelle tacitement pour une période identique, sauf résiliation par l'une des parties avant l'échéance, depuis la Solution ou par écrit.

Chaque partie peut résilier le Contrat avec effet immédiat, par écrit, en cas de manquement grave de l'autre partie auquel il n'a pas été remédié dans les 15 jours d'une mise en demeure, ou en cas de faillite ou de réorganisation judiciaire de l'autre partie, dans les limites prévues par la loi.

Les montants payés pour une période commencée restent acquis, sauf résiliation due à un manquement grave du Fournisseur.

## Article 8 – Disponibilité, maintenance et assistance

Le Fournisseur met en œuvre les moyens raisonnables pour assurer l'accès à la Solution 24 heures sur 24 et 7 jours sur 7, sans garantir une disponibilité ininterrompue ni l'absence totale d'erreurs. Il s'agit d'une obligation de moyens.

Des interruptions peuvent avoir lieu pour la maintenance, les mises à jour, la sécurité ou en cas de défaillance d'un prestataire (hébergement, réseau, paiement). Le Fournisseur s'efforce de les planifier en dehors des heures de bureau et de prévenir le Client des interruptions programmées.

Le Fournisseur peut faire évoluer la Solution (ajout, modification ou retrait de fonctionnalités) pour l'améliorer, l'adapter à la législation ou à la sécurité, sans réduire de manière substantielle les fonctionnalités essentielles souscrites. Dans ce dernier cas, le Client peut résilier sans frais et obtenir le remboursement de la partie du prix payée d'avance non utilisée.

L'assistance est fournie par e-mail ({{fournisseur_email}}) et via la Solution, pendant les jours ouvrables.

## Article 9 – Données du Client, sauvegarde et réversibilité

Le Client reste propriétaire des données qu'il encode. Il est seul responsable de leur exactitude, de leur licéité et du respect des obligations qui s'appliquent à son activité (conservation des documents comptables et sociaux, déclarations, etc.).

Le Fournisseur effectue des sauvegardes régulières. Il est recommandé au Client d'exporter régulièrement ses données importantes.

À la fin du Contrat, le Client peut exporter ses données pendant {{restitution_donnees}} jours. Passé ce délai, le Fournisseur peut les supprimer, sauf obligation légale de conservation.

## Article 10 – Protection des données à caractère personnel

Pour les données personnelles traitées pour le compte du Client (travailleurs, clients, fournisseurs du Client), le Client est responsable du traitement et le Fournisseur agit comme sous-traitant au sens de l'article 28 du RGPD. Le Fournisseur :
- ne traite les données que sur instruction documentée du Client, pour l'exécution du Contrat ;
- garantit la confidentialité des personnes autorisées à les traiter ;
- met en œuvre des mesures techniques et organisationnelles appropriées de sécurité ;
- ne fait appel à d'autres sous-traitants (hébergement, paiement, envoi d'e-mails, intelligence artificielle) qu'en respectant des obligations équivalentes, et en informe le Client, qui peut s'y opposer pour un motif légitime ;
- aide le Client à répondre aux demandes des personnes concernées et à respecter ses obligations de sécurité et de notification ;
- notifie au Client toute violation de données dans les meilleurs délais après en avoir pris connaissance ;
- supprime ou restitue les données à la fin du Contrat (article 9) ;
- met à disposition les informations nécessaires pour démontrer le respect de ces obligations.

Les données du Client ne sont pas vendues et ne sont pas utilisées à d'autres fins que la fourniture et l'amélioration de la Solution, le cas échéant sous forme agrégée et anonymisée.

## Article 11 – Calculs, données techniques et décisions du Client

La Solution propose des calculs et des informations d'aide à la gestion (notamment paie, cotisations, précompte, aides à l'emploi, TVA, comptabilité, données techniques des véhicules, tolérances, prix, statistiques et suggestions produites par intelligence artificielle). Ces résultats sont des estimations établies sur la base des paramètres connus du Fournisseur et des données encodées par le Client.

Ils ne remplacent ni un secrétariat social agréé, ni un comptable, ni un conseiller juridique ou fiscal, ni les données et procédures officielles des constructeurs. Le Client vérifie les résultats avant de les utiliser et reste seul responsable de ses décisions, déclarations, paiements et interventions.

## Article 12 – Responsabilité

Chaque partie est responsable des dommages directs et prévisibles résultant de ses manquements au Contrat.

Le Fournisseur n'est pas responsable des dommages indirects, tels que perte de chiffre d'affaires, de bénéfice, de clientèle ou d'économies escomptées, atteinte à l'image, ni des dommages résultant d'une mauvaise utilisation de la Solution, de données inexactes encodées par le Client, d'un défaut de vérification des résultats (article 11), d'un équipement ou d'une connexion du Client, ou d'un service de tiers non choisi par le Fournisseur.

Sauf en cas de dol, de faute intentionnelle ou de faute grave du Fournisseur, ou d'atteinte à la vie ou à l'intégrité physique, la responsabilité totale du Fournisseur, toutes causes confondues, est limitée au montant payé par le Client pour la Solution au cours des douze mois qui précèdent le fait générateur du dommage.

Toute réclamation doit être notifiée par écrit dans un délai raisonnable, au plus tard dans l'année qui suit la connaissance du fait qui la justifie.

## Article 13 – Obligations du Client et sécurité des accès

Le Client désigne ses utilisateurs, gère leurs droits d'accès et veille à la confidentialité de leurs identifiants. Il active la double authentification lorsqu'elle est proposée pour les comptes ayant des droits étendus. Toute action réalisée avec les identifiants d'un utilisateur est réputée faite par le Client.

Le Client informe sans délai le Fournisseur de toute utilisation non autorisée ou faille de sécurité dont il a connaissance.

## Article 14 – Confidentialité

Chaque partie garde confidentielles les informations non publiques de l'autre partie dont elle a connaissance à l'occasion du Contrat, pendant sa durée et cinq ans après sa fin, sauf obligation légale ou décision d'une autorité.

## Article 15 – Force majeure

Aucune partie n'est responsable d'un manquement causé par un événement de force majeure (notamment catastrophe naturelle, incendie, pandémie, guerre, cyberattaque d'ampleur, panne générale des réseaux ou de l'énergie, décision des autorités). Si l'empêchement dure plus de 30 jours, chaque partie peut résilier le Contrat sans indemnité.

## Article 16 – Modification des conditions générales

Le Fournisseur peut modifier le Contrat pour une raison valable (évolution de la législation, de la Solution ou de la sécurité) en informant le Client au moins {{preavis_modification}} jours à l'avance. La nouvelle version est soumise à l'acceptation du Client dans la Solution. Le Client qui la refuse peut résilier le Contrat sans frais avant son entrée en vigueur ; l'ancienne version reste alors applicable jusqu'à la fin du Contrat.

## Article 17 – Références commerciales

Sauf refus écrit du Client, le Fournisseur peut mentionner le nom et le logo du Client comme référence commerciale.

## Article 18 – Dispositions générales

Si une clause est déclarée nulle ou inopposable, les autres clauses restent applicables et la clause concernée est remplacée par une clause valable d'effet aussi proche que possible.

Le fait de ne pas se prévaloir d'un droit ne vaut pas renonciation à ce droit. Le Client ne peut céder le Contrat sans l'accord écrit du Fournisseur. Le Fournisseur peut le céder dans le cadre d'une cession ou d'une restructuration de son activité, en informant le Client.

Les communications se font par e-mail aux adresses indiquées dans la Solution ou dans le Contrat.

## Article 19 – Droit applicable et litiges

Le Contrat est soumis au droit belge. Les parties s'efforcent de régler leurs différends à l'amiable. À défaut, les tribunaux de l'entreprise de {{tribunal}} sont seuls compétents.

Fait le {{date}}.
"""

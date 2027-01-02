"""
Calcul de la TVA d'une période : TVA à payer (factures émises) et TVA à récupérer
(achats, outillage, carburant, AdBlue, électricité), avec le solde et les grilles indicatives
de la déclaration TVA du pays de la société (Societe.pays ; Belgique par défaut).
"""
from calendar import monthrange
from datetime import date
from decimal import Decimal

from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from maintenance.choices import TVAConfig

from .models import Facture, arrondi

ZERO = Decimal("0.00")


class CalculTVA:
    """
    Usage :
        calcul = CalculTVA.pour_periode(societe, "trimestre", 2026, 4)
        calcul.tva_a_payer      -> dict (par taux)
        calcul.tva_a_recuperer  -> dict (par source)
        calcul.solde            -> Decimal (> 0 : à payer à l'État, < 0 : crédit d'impôt)
    """

    # Sources de TVA déductible. « deductible » = pourcentage de TVA récupérable par défaut
    # (ex. carburant d'une voiture de société : souvent 50 % en Belgique — à adapter).
    SOURCES = {
        "achats": {"label": _("Achats (factures fournisseurs)"), "deductible": 100},
        "transport_achats": {"label": _("Frais de transport sur achats"), "deductible": 100},
        "outillage": {"label": _("Outillage"), "deductible": 100},
        "carburant": {"label": _("Carburant"), "deductible": 100},
        "adblue": {"label": _("AdBlue"), "deductible": 100},
        "electricite": {"label": _("Recharges électriques"), "deductible": 100},
        # Maintenances externes (garages officiels, B2B) dans le pays de la société :
        # TVA déductible via la déclaration périodique.
        "maintenances_externes": {"label": _("Maintenances externes (garages officiels, B2B)"), "deductible": 100},
        # TVA étrangère : non déductible dans la déclaration nationale, à récupérer via la
        # procédure de remboursement UE (directive 2008/9/CE) — affichée pour information.
        "maintenances_externes_etranger": {
            "label": _("Maintenances externes à l'étranger – remboursement UE (hors déclaration)"),
            "deductible": 100,
            "informatif": True,
        },
        # Factures adressées à notre propre société : TVA payée sur les pièces (prix d'achat × taux).
        # Ces pièces sont achetées via les achats fournisseurs (achat_mds), déjà comptés ci-dessus :
        # ligne affichée pour information, jamais ajoutée au total (pas de double comptage).
        "maintenances_internes": {
            "label": _("Maintenances internes (pièces) – incluses dans les achats"),
            "deductible": 100,
            "informatif": True,
        },
    }

    TYPES_PERIODE = ("mois", "trimestre", "annee")

    def __init__(self, societe, debut, fin, deductibilite=None):
        self.societe = societe
        self.debut = debut
        self.fin = fin
        self.deductibilite = {cle: Decimal(str(src["deductible"])) for cle, src in self.SOURCES.items()}
        for cle, valeur in (deductibilite or {}).items():
            if cle in self.deductibilite and valeur is not None:
                self.deductibilite[cle] = max(ZERO, min(Decimal("100"), Decimal(str(valeur))))
        self._a_payer = None
        self._a_recuperer = None
        # Journaux des mouvements (alimentés pendant les calculs)
        self._mvts_payer = []
        self._mvts_recuperer = []

    # ------------------------------------------------------------
    # Périodes
    # ------------------------------------------------------------
    @staticmethod
    def bornes(type_periode, annee, numero=1):
        if type_periode == "mois":
            numero = min(max(int(numero), 1), 12)
            return date(annee, numero, 1), date(annee, numero, monthrange(annee, numero)[1])
        if type_periode == "trimestre":
            numero = min(max(int(numero), 1), 4)
            mois_debut = (numero - 1) * 3 + 1
            mois_fin = mois_debut + 2
            return date(annee, mois_debut, 1), date(annee, mois_fin, monthrange(annee, mois_fin)[1])
        return date(annee, 1, 1), date(annee, 12, 31)

    @classmethod
    def pour_periode(cls, societe, type_periode, annee, numero=1, deductibilite=None):
        debut, fin = cls.bornes(type_periode, annee, numero)
        return cls(societe, debut, fin, deductibilite)

    def _filtre_societe(self):
        # Données du tenant ; on accepte aussi les anciennes lignes sans société
        return Q(societe=self.societe) | Q(societe__isnull=True)

    # ------------------------------------------------------------
    # Journal des mouvements
    # ------------------------------------------------------------
    @staticmethod
    def _jour(valeur):
        """Date (jour) d'un DateField ou d'un DateTimeField (heure locale)."""
        if valeur is None:
            return None
        if hasattr(valeur, "hour"):
            from django.utils import timezone
            if timezone.is_aware(valeur):
                valeur = timezone.localtime(valeur)
            return valeur.date()
        return valeur

    def _mvt_recuperer(self, cle, jour, piece, tiers, libelle, base, tva):
        self._mvts_recuperer.append({
            "cle": cle, "date": self._jour(jour), "piece": str(piece or ""), "tiers": str(tiers or ""),
            "libelle": str(libelle or ""), "base": arrondi(base or ZERO), "tva": arrondi(tva or ZERO),
        })

    @property
    def journal_a_payer(self):
        """
        Mouvements de TVA à payer, par ordre chronologique, avec cumul :
        [{"date", "piece", "tiers", "libelle", "nature", "taux", "base", "tva", "autoliquidation", "cumul"}]
        """
        self.tva_a_payer  # alimente le journal
        cumul = ZERO
        lignes = []
        for m in sorted(self._mvts_payer, key=lambda m: (m["date"] or date.min, m["piece"])):
            cumul += m["tva"]
            lignes.append({**m, "cumul": arrondi(cumul)})
        return lignes

    @property
    def journal_a_recuperer(self):
        """
        Mouvements de TVA à récupérer, par ordre chronologique, avec la part déductible et le cumul
        (les sources « informatives » sont listées mais n'entrent pas dans le cumul).
        """
        self.tva_a_recuperer  # alimente le journal
        cumul = ZERO
        lignes = []
        for m in sorted(self._mvts_recuperer, key=lambda m: (m["date"] or date.min, m["cle"], m["piece"])):
            source = self.SOURCES[m["cle"]]
            pourcentage = self.deductibilite[m["cle"]]
            informatif = source.get("informatif", False)
            tva_deductible = arrondi(m["tva"] * pourcentage / Decimal("100"))
            if not informatif:
                cumul += tva_deductible
            lignes.append({
                **m, "source": source["label"], "informatif": informatif, "deductible": pourcentage,
                "tva_deductible": tva_deductible, "cumul": arrondi(cumul),
            })
        return lignes

    # ------------------------------------------------------------
    # TVA à payer (ventes)
    # ------------------------------------------------------------
    def factures_periode(self):
        return (
            Facture.objects.filter(
                self._filtre_societe(),
                statut=Facture.Statut.EMISE,
                issue_date__range=(self.debut, self.fin),
            )
            .prefetch_related("lines")
            .order_by("issue_date", "numero")
        )

    def locations_periode(self):
        """Locations dont un acompte ou la prestation (fin de location) tombe dans la période."""
        from voiture.voiture_location.models import Location
        periode = (self.debut, self.fin)
        return (
            Location.objects.filter(societe=self.societe)
            .filter(
                Q(date_acompte__range=periode)
                | Q(date_fin__range=periode)
                | Q(date_fin__isnull=True, date_debut__range=periode)
            )
            .select_related("societe__adresse", "voiture_exemplaire", "client", "societe_cliente", "client_pilotage")
            .prefetch_related("factures")
            .order_by("date_debut")
        )

    @property
    def tva_a_payer(self):
        if self._a_payer is not None:
            return self._a_payer

        from .models import FactureLine
        par_taux = {}
        base_autoliquidation = ZERO
        self._mvts_payer = []
        internes = []
        nb_factures = 0

        def ajouter(taux, base, tva):
            ligne = par_taux.setdefault(taux, {"taux": taux, "base": ZERO, "tva": ZERO})
            ligne["base"] += base
            ligne["tva"] += tva

        # 1) Factures émises de la période (hors lignes de location, comptées en 2)
        for facture in self.factures_periode():
            # Facture à notre propre société : pas une vente, hors déclaration
            if facture.client_est_societe:
                internes.append(facture)
                continue
            nb_factures += 1
            groupes = {}
            note = facture.type_document != Facture.TypeDocument.FACTURE
            signe = Decimal("-1") if facture.type_document == Facture.TypeDocument.NOTE_CREDIT else Decimal("1")
            for ligne in facture.lines.all():
                # Lignes « Location » d'une facture : comptées en 2) ; celles d'une note (crédit / débit) sont comptées ici
                if ligne.type_ligne == FactureLine.TypeLigne.LOCATION and not note:
                    continue
                taux = ZERO if facture.autoliquidation else arrondi(ligne.vat_rate)
                groupes[taux] = groupes.get(taux, ZERO) + ligne.total_ht * signe
            for taux, base in groupes.items():
                base = arrondi(base)
                tva_ligne = ZERO if facture.autoliquidation else arrondi(base * taux / Decimal("100"))
                self._mvts_payer.append({
                    "date": facture.issue_date, "piece": str(facture.numero or ""),
                    "tiers": str(facture.nom_client_courant() or ""), "libelle": "",
                    "nature": "note_credit" if signe < 0 else ("note_debit" if note else "facture"),
                    "taux": taux, "base": base, "tva": tva_ligne,
                    "autoliquidation": bool(facture.autoliquidation),
                })
                if facture.autoliquidation:
                    base_autoliquidation += base
                    continue
                ajouter(taux, base, tva_ligne)

        # 2) Locations (circuit / route), facturées ou non — exigibilité de la TVA
        #    (art. 22 Code TVA belge, art. 65 directive 2006/112/CE) :
        #    - acompte reçu avant la prestation : TVA due à la réception, sur le montant reçu ;
        #    - solde : TVA due à la fin de la prestation (fin de la location).
        #    Les lignes « Location » des factures ne sont pas recomptées en 1).
        vide = lambda: {"nb": 0, "base": ZERO, "tva": ZERO, "tvac": ZERO}
        locations = {"acomptes": vide(), "prestations": vide(), "liste": []}
        for location in self.locations_periode():
            emises = [f for f in location.factures.all() if f.statut == Facture.Statut.EMISE]
            facture = emises[0] if emises else None
            if facture is not None and facture.client_est_societe:
                continue
            for ev in location.evenements_tva():
                if not (self.debut <= ev["date"] <= self.fin):
                    continue
                groupe = locations["acomptes" if ev["nature"] == "acompte" else "prestations"]
                groupe["nb"] += 1
                groupe["tvac"] += ev["tvac"]
                if facture is not None and facture.autoliquidation:
                    base_autoliquidation += ev["tvac"]
                    groupe["base"] += ev["tvac"]
                    tva = ZERO
                    base_mvt, taux_mvt = ev["tvac"], ZERO
                else:
                    ajouter(arrondi(location.taux_tva), ev["base"], ev["tva"])
                    groupe["base"] += ev["base"]
                    groupe["tva"] += ev["tva"]
                    tva = ev["tva"]
                    base_mvt, taux_mvt = ev["base"], arrondi(location.taux_tva)
                exemplaire = getattr(location, "voiture_exemplaire", None)
                self._mvts_payer.append({
                    "date": ev["date"], "piece": str(facture.numero) if facture is not None and facture.numero else "",
                    "tiers": str(facture.nom_client_courant() if facture is not None else (location.locataire or "")),
                    "libelle": " – ".join(x for x in [
                        str(getattr(exemplaire, "immatriculation", "") or ""), str(getattr(location, "lieu", "") or "")
                    ] if x),
                    "nature": "acompte" if ev["nature"] == "acompte" else "location",
                    "taux": taux_mvt, "base": arrondi(base_mvt), "tva": arrondi(tva),
                    "autoliquidation": facture is not None and bool(facture.autoliquidation),
                })
                locations["liste"].append({
                    "location": location, "facture": facture, "nature": ev["nature"],
                    "date": ev["date"], "tvac": ev["tvac"], "tva": tva,
                })

        # 3) Ventes de véhicules de la flotte (module voiture_vente) : TVA exigible à la date de la facture ;
        #    note de crédit (annulation) à sa date. Régime de la marge : base = marge HTVA.
        #    Livraisons exonérées (intracommunautaire, exportation, art. 44) : listées, sans TVA.
        try:
            from voiture.voiture_vente.models import VenteVehicule
            ventes = (VenteVehicule.objects.filter(societe=self.societe)
                      .exclude(statut=VenteVehicule.Statut.BROUILLON)
                      .filter(Q(date_vente__range=(self.debut, self.fin)) | Q(date_annulation__range=(self.debut, self.fin)))
                      .select_related("exemplaire"))
            for v in ventes:
                evenements = []
                if self.debut <= v.date_vente <= self.fin:
                    evenements.append((v.date_vente, v.numero, Decimal("1")))
                if v.date_annulation and self.debut <= v.date_annulation <= self.fin:
                    evenements.append((v.date_annulation, v.numero_note_credit, Decimal("-1")))
                taux = arrondi(v.taux_tva) if v.montant_tva else ZERO
                for jour, piece, signe in evenements:
                    base, tva_v = arrondi(v.base_tva * signe), arrondi(v.montant_tva * signe)
                    if v.montant_tva:
                        ajouter(taux, base, tva_v)
                    self._mvts_payer.append({
                        "date": jour, "piece": str(piece or ""), "tiers": v.acheteur_nom,
                        "libelle": " – ".join(x for x in [str(v.exemplaire.immatriculation or ""), v.get_regime_tva_display()] if x),
                        "nature": "note_credit" if signe < 0 else "vente_vehicule",
                        "taux": taux, "base": base, "tva": tva_v, "autoliquidation": False,
                    })
                    if signe > 0:
                        nb_factures += 1
        except Exception:
            pass

        lignes = [
            {**l, "base": arrondi(l["base"]), "tva": arrondi(l["tva"])}
            for _t, l in sorted(par_taux.items())
        ]
        self._a_payer = {
            "lignes": lignes,
            "base": arrondi(sum((l["base"] for l in lignes), ZERO)),
            "tva": arrondi(sum((l["tva"] for l in lignes), ZERO)),
            "base_autoliquidation": arrondi(base_autoliquidation),
            # Locations (circuit / route) incluses dans la TVA à payer
            "locations": {
                "acomptes": {k: (arrondi(v) if k != "nb" else v) for k, v in locations["acomptes"].items()},
                "prestations": {k: (arrondi(v) if k != "nb" else v) for k, v in locations["prestations"].items()},
                "liste": sorted(locations["liste"], key=lambda l: l["date"]),
                "tva": arrondi(locations["acomptes"]["tva"] + locations["prestations"]["tva"]),
                "base": arrondi(locations["acomptes"]["base"] + locations["prestations"]["base"]),
                "nb": len({l["location"].pk for l in locations["liste"]}),
            },
            "nb_factures": nb_factures,
            "factures_internes": internes,
        }
        return self._a_payer

    # ------------------------------------------------------------
    # TVA à récupérer (achats)
    # ------------------------------------------------------------
    @staticmethod
    def _signe_achat(doc):
        """Note de crédit fournisseur : TVA à récupérer diminuée (montants négatifs)."""
        return Decimal(getattr(doc, "signe", 1))

    @staticmethod
    def _libelle_achat(doc, libelle):
        if getattr(doc, "est_note", False):
            return f"{doc.libelle_document} – {libelle or ''}".strip(" –")
        return libelle

    def _achats(self):
        from achat_mds.models import AchatMds
        base = tva = ZERO
        n = 0
        for achat in AchatMds.objects.select_related("fournisseur").filter(self._filtre_societe(), date_facture__range=(self.debut, self.fin)):
            # Marchandises / pièces (le transport est une source à part, avec sa propre déductibilité)
            sg = self._signe_achat(achat)
            b_ = (achat.achat_montant_htva or ZERO) * sg
            t_ = (achat.montant_tva_achat or ZERO) * sg
            base += b_
            tva += t_
            n += 1
            self._mvt_recuperer("achats", achat.date_facture, achat.reference_facture, achat.fournisseur,
                                self._libelle_achat(achat, achat.libelle_facture), b_, t_)
        return base, tva, n

    def _transport_achats(self):
        from achat_mds.models import AchatMds
        base = tva = ZERO
        n = 0
        for achat in AchatMds.objects.select_related("fournisseur").filter(self._filtre_societe(), date_facture__range=(self.debut, self.fin),
                                             transport_montant_htva__gt=0):
            sg = self._signe_achat(achat)
            b_ = (achat.transport_montant_htva or ZERO) * sg
            t_ = (achat.montant_tva_transport or ZERO) * sg
            base += b_
            tva += t_
            n += 1
            self._mvt_recuperer("transport_achats", achat.date_facture, achat.reference_facture, achat.fournisseur,
                                self._libelle_achat(achat, _("Transport – %(libelle)s") % {"libelle": achat.libelle_facture or ""}),
                                b_, t_)
        from outillage.models import Outillage
        for outil in Outillage.objects.select_related("fournisseur").filter(self._filtre_societe(), date_facture__range=(self.debut, self.fin),
                                              transport_montant_htva__gt=0):
            sg = self._signe_achat(outil)
            b_ = (outil.transport_montant_htva or ZERO) * sg
            t_ = (outil.montant_tva_transport or ZERO) * sg
            base += b_
            tva += t_
            n += 1
            self._mvt_recuperer("transport_achats", outil.date_facture, outil.reference_facture, outil.fournisseur,
                                self._libelle_achat(outil, _("Transport – %(libelle)s") % {"libelle": outil.libelle or ""}),
                                b_, t_)
        return base, tva, n

    def _outillage(self):
        from outillage.models import Outillage
        base = tva = ZERO
        n = 0
        for outil in Outillage.objects.select_related("fournisseur").filter(self._filtre_societe(), date_facture__range=(self.debut, self.fin)):
            # Outillage hors transport (le transport est dans « Frais de transport sur achats »)
            sg = self._signe_achat(outil)
            b_ = outil.achat_montant_htva * sg
            t_ = outil.montant_tva_achat * sg
            base += b_
            tva += t_
            n += 1
            self._mvt_recuperer("outillage", outil.date_facture, outil.reference_facture, outil.fournisseur,
                                self._libelle_achat(outil, outil.libelle), b_, t_)
        return base, tva, n

    def _carburant(self):
        from fuel.models import Fuel
        base = tva = ZERO
        n = 0
        for plein in Fuel.objects.select_related("voiture_exemplaire").filter(
            self._filtre_societe(), validation=True, date__date__range=(self.debut, self.fin)
        ):
            base += plein.montant_ht or ZERO
            tva += plein.montant_tva or ZERO
            n += 1
            self._mvt_recuperer("carburant", plein.date, f"#{plein.pk}", plein.nom_station,
                                getattr(plein.voiture_exemplaire, "immatriculation", ""),
                                plein.montant_ht, plein.montant_tva)
        return base, tva, n

    def _adblue(self):
        from adblue.models import AdBlue
        base = tva = ZERO
        n = 0
        for plein in AdBlue.objects.select_related("voiture_exemplaire").filter(
            self._filtre_societe(), validation=True, date__date__range=(self.debut, self.fin)
        ):
            base += plein.montant_ht or ZERO
            tva += plein.montant_tva or ZERO
            n += 1
            self._mvt_recuperer("adblue", plein.date, f"#{plein.pk}", plein.nom_station,
                                getattr(plein.voiture_exemplaire, "immatriculation", ""),
                                plein.montant_ht, plein.montant_tva)
        return base, tva, n

    def _electricite(self):
        from recharge.models import Electricite
        base = tva = ZERO
        n = 0
        for recharge in Electricite.objects.select_related("voiture_exemplaire").filter(
            self._filtre_societe(), validation=True, date__range=(self.debut, self.fin)
        ):
            base += recharge.montant_ht or ZERO
            tva += recharge.montant_tva or ZERO
            n += 1
            self._mvt_recuperer("electricite", recharge.date, f"#{recharge.pk}", recharge.nom_station,
                                getattr(recharge.voiture_exemplaire, "immatriculation", ""),
                                recharge.montant_ht, recharge.montant_tva)
        return base, tva, n

    def _maintenances_externes_qs(self):
        from maintenance.maintenance_externe.models import MaintenanceExterne
        # Les factures anciennes (historique du véhicule) ne sont pas reprises dans la TVA
        return MaintenanceExterne.objects.filter(
            self._filtre_societe(), date_facture__range=(self.debut, self.fin), historique=False
        )

    def _somme_maintenances_externes(self, qs, cle):
        base = tva = ZERO
        n = 0
        for m in qs.select_related("garage", "voiture_exemplaire"):
            base += m.total_htva or ZERO
            tva += m.total_tva or ZERO
            n += 1
            self._mvt_recuperer(cle, m.date_facture, m.numero_facture, m.garage,
                                getattr(m.voiture_exemplaire, "immatriculation", ""), m.total_htva, m.total_tva)
        return base, tva, n

    def _maintenances_externes(self):
        return self._somme_maintenances_externes(
            self._maintenances_externes_qs().filter(pays=self.pays_par_defaut()), "maintenances_externes"
        )

    def _maintenances_externes_etranger(self):
        return self._somme_maintenances_externes(
            self._maintenances_externes_qs().exclude(pays=self.pays_par_defaut()), "maintenances_externes_etranger"
        )

    def _maintenances_internes(self):
        from .models import FactureLine
        base = tva = ZERO
        n = 0
        for facture in self.factures_periode().filter(client_est_societe=True):
            n += 1
            base_f = tva_f = ZERO
            for ligne in facture.lines.all():
                if ligne.type_ligne != FactureLine.TypeLigne.PIECE or ligne.unit_cost is None:
                    continue
                montant = ligne.cout_total  # coût d'achat × quantité (× quote-part de notre société)
                tva_ligne = arrondi(montant * Decimal(ligne.vat_rate or 0) / Decimal("100"))
                base += montant
                tva += tva_ligne
                base_f += montant
                tva_f += tva_ligne
            self._mvt_recuperer("maintenances_internes", facture.issue_date, facture.numero,
                                facture.nom_client_courant(), _("Pièces (coût d'achat)"), base_f, tva_f)
        return base, tva, n

    @property
    def tva_a_recuperer(self):
        if self._a_recuperer is not None:
            return self._a_recuperer

        calculs = {
            "achats": self._achats,
            "transport_achats": self._transport_achats,
            "outillage": self._outillage,
            "carburant": self._carburant,
            "adblue": self._adblue,
            "electricite": self._electricite,
            "maintenances_externes": self._maintenances_externes,
            "maintenances_externes_etranger": self._maintenances_externes_etranger,
            "maintenances_internes": self._maintenances_internes,
        }
        lignes = []
        self._mvts_recuperer = []
        for cle, fonction in calculs.items():
            base, tva, n = fonction()
            pourcentage = self.deductibilite[cle]
            lignes.append({
                "cle": cle,
                "informatif": self.SOURCES[cle].get("informatif", False),
                "label": self.SOURCES[cle]["label"],
                "nb": n,
                "base": arrondi(base),
                "tva": arrondi(tva),
                "deductible": pourcentage,
                "tva_deductible": arrondi(tva * pourcentage / Decimal("100")),
            })

        comptees = [l for l in lignes if not l["informatif"]]
        self._a_recuperer = {
            "lignes": lignes,
            "base": arrondi(sum((l["base"] for l in comptees), ZERO)),
            "tva": arrondi(sum((l["tva"] for l in comptees), ZERO)),
            "tva_deductible": arrondi(sum((l["tva_deductible"] for l in comptees), ZERO)),
        }
        return self._a_recuperer

    # ------------------------------------------------------------
    # Solde
    # ------------------------------------------------------------
    @property
    def solde(self):
        """> 0 : TVA à payer à l'État ; < 0 : TVA à récupérer (crédit)."""
        return arrondi(self.tva_a_payer["tva"] - self.tva_a_recuperer["tva_deductible"])

    @property
    def a_payer(self):
        return self.solde > 0

    # ------------------------------------------------------------
    # Déclarations nationales (UE)
    # ------------------------------------------------------------
    def pays_par_defaut(self):
        """Pays du tenant (Societe.pays) : pays de la déclaration TVA."""
        from core.pays import pays_societe
        return pays_societe(self.societe)

    def declaration(self, pays=None):
        """
        Déclaration TVA indicative pour un pays de l'UE :
        {"pays", "formulaire", "lignes": [{"grille", "libelle", "montant"}], "officiel": bool}
        """
        pays = (pays or self.pays_par_defaut()).upper()
        modele = FORMULAIRES_TVA.get(pays)
        bases = {l["taux"]: l["base"] for l in self.tva_a_payer["lignes"]}
        due = self.tva_a_payer["tva"]
        deductible = self.tva_a_recuperer["tva_deductible"]
        solde = self.solde
        intra = self.tva_a_payer["base_autoliquidation"]

        lignes = []
        total = (modele or {}).get("total")
        if total:
            lignes.append({"grille": total[0], "libelle": total[1],
                           "montant": arrondi(self.tva_a_payer["base"] + intra)})
        cases_taux = (modele or {}).get("taux", {})
        restant = dict(bases)
        for taux, (case, libelle) in cases_taux.items():
            montant = restant.pop(Decimal(str(taux)).quantize(Decimal("0.01")), ZERO)
            lignes.append({"grille": case, "libelle": libelle, "montant": montant})
        # Taux sans case dédiée dans ce formulaire (ex. facture à 21 % déclarée en France)
        if (total or (modele or {}).get("sans_bases")) and not cases_taux:
            restant = {}
        for taux, base in sorted(restant.items()):
            lignes.append({
                "grille": "—",
                "libelle": _("Base à %(taux)s %% (taux sans case dédiée – à vérifier)") % {"taux": f"{taux:g}"},
                "montant": base,
            })

        cases = (modele or {}).get("cases", {})

        # Pays-Bas : btw privégebruik des voitures de société (forfait 2,7 % / 1,5 % de la catalogusprijs),
        # déclarée une fois par an dans la dernière aangifte de l'année, rubriek 1d (compta.auto_nl)
        if pays == "NL" and self.fin and self.fin.month == 12 and self.fin.day == 31:
            from compta.auto_nl import btw_privegebruik_total
            prive = arrondi(btw_privegebruik_total(self.societe, self.fin.year))
            if prive:
                lignes.append({"grille": "1d", "libelle": _("Privégebruik (auto's van de zaak, forfait)"),
                               "montant": prive})
                due += prive
                solde += prive

        def ajouter(cle, libelle_generique, montant):
            case = cases.get(cle)
            if modele and cle in cases and case is None:
                return  # rubrique absente de ce formulaire
            numero, libelle = case if case else ("—", libelle_generique)
            lignes.append({"grille": numero, "libelle": libelle, "montant": arrondi(montant)})

        ajouter("intra", _("Prestations intracommunautaires (autoliquidation)"), intra)
        ajouter("due", _("TVA due"), due)
        ajouter("deductible", _("TVA déductible"), deductible)
        case_payer, case_credit = cases.get("a_payer"), cases.get("credit")
        if case_payer and case_credit and case_payer[0] == case_credit[0]:
            # Même case pour le solde (ex. DE 83, NL 5g, ES 71) : montant signé, négatif = crédit
            libelle = case_payer[1] if solde >= 0 else case_credit[1]
            lignes.append({"grille": case_payer[0], "libelle": libelle, "montant": arrondi(solde)})
        else:
            ajouter("a_payer", _("TVA à payer"), solde if solde > 0 else ZERO)
            ajouter("credit", _("Crédit de TVA (à récupérer)"), -solde if solde < 0 else ZERO)

        return {
            "pays": pays,
            "pays_nom": dict(TVAConfig.PAYS_CHOICES).get(pays, pays),
            "formulaire": (modele or {}).get("formulaire", _("Déclaration périodique de TVA")),
            "lignes": lignes,
            "officiel": bool(modele),
        }

    def grilles_belges(self):
        """Compatibilité : déclaration belge."""
        return self.declaration("BE")["lignes"]


# Formulaires nationaux : numéros de cases/rubriques officiels (indicatifs, à faire valider).
# "taux" : {taux: (case de la base, libellé)} ; "cases" : intra / due / deductible / a_payer / credit
# (None = rubrique absente du formulaire). Les pays absents utilisent un modèle générique.
FORMULAIRES_TVA = {
    "BE": {
        "formulaire": _("Déclaration périodique à la TVA (Intervat)"),
        "taux": {
            0: ("00", _("Opérations soumises à un régime particulier / 0 %")),
            6: ("01", _("Opérations à 6 %")),
            12: ("02", _("Opérations à 12 %")),
            21: ("03", _("Opérations à 21 %")),
        },
        "cases": {
            "intra": ("44", _("Services intracommunautaires (autoliquidation)")),
            "due": ("54", _("TVA due sur les opérations")),
            "deductible": ("59", _("TVA déductible")),
            "a_payer": ("71", _("Taxe due à l'État")),
            "credit": ("72", _("Sommes dues par l'État")),
        },
    },
    "FR": {
        "formulaire": _("Déclaration CA3 (formulaire 3310-CA3)"),
        "taux": {
            20: ("08", _("Taux normal 20 % – base hors taxe")),
            10: ("9B", _("Taux réduit 10 % – base hors taxe")),
            5.5: ("09", _("Taux réduit 5,5 % – base hors taxe")),
            2.1: ("10", _("Taux particulier 2,1 % – base hors taxe")),
        },
        "cases": {
            "intra": ("E2", _("Autres opérations non imposables (prestations intracommunautaires)")),
            "due": ("16", _("Total de la TVA brute due")),
            "deductible": ("23", _("Total TVA déductible")),
            "a_payer": ("28", _("TVA nette due")),
            "credit": ("25", _("Crédit de TVA")),
        },
    },
    "DE": {
        "formulaire": _("Umsatzsteuer-Voranmeldung (UStVA)"),
        "taux": {
            19: ("81", _("Steuerpflichtige Umsätze 19 % – Bemessungsgrundlage")),
            7: ("86", _("Steuerpflichtige Umsätze 7 % – Bemessungsgrundlage")),
        },
        "cases": {
            "intra": ("21", _("Nicht steuerbare sonstige Leistungen (EU, Reverse Charge)")),
            "due": None,
            "deductible": ("66", _("Vorsteuerbeträge")),
            "a_payer": ("83", _("Verbleibende Umsatzsteuer-Vorauszahlung")),
            "credit": ("83", _("Verbleibender Überschuss (negativ)")),
        },
    },
    "NL": {
        "formulaire": _("Aangifte omzetbelasting"),
        "taux": {
            21: ("1a", _("Leveringen/diensten belast met hoog tarief (21 %)")),
            9: ("1b", _("Leveringen/diensten belast met laag tarief (9 %)")),
            0: ("1e", _("Leveringen/diensten belast met 0 % of niet bij u belast")),
        },
        "cases": {
            "intra": ("3b", _("Leveringen naar/diensten in landen binnen de EU")),
            "due": ("5a", _("Verschuldigde omzetbelasting")),
            "deductible": ("5b", _("Voorbelasting")),
            "a_payer": ("5g", _("Totaal te betalen")),
            "credit": ("5g", _("Totaal terug te vragen")),
        },
    },
    # Luxembourg : déclaration TVA mensuelle / trimestrielle eCDF (TVA_DECM / TVA_DECT, formulaire AED) ;
    # bases imposables 701 (17 %), 703 (14 %), 705 (8 %), 031 (3 % – appariement base / taxe déduit de l'ordre
    # des cases du formulaire, à vérifier) ; TVA correspondante 702, 704, 706, 040.
    "LU": {
        "formulaire": _("Déclaration de TVA (eCDF – AED)"),
        "total": ("012", _("Chiffre d'affaires global")),
        "taux": {
            17: ("701", _("Opérations imposables à 17 % – base (TVA : case 702)")),
            14: ("703", _("Opérations imposables à 14 % – base (TVA : case 704)")),
            8: ("705", _("Opérations imposables à 8 % – base (TVA : case 706)")),
            3: ("031", _("Opérations imposables à 3 % – base (TVA : case 040, à vérifier)")),
        },
        "cases": {
            "intra": ("423", _("Prestations de services à des assujettis d'autres États membres, non exonérées dans l'État du preneur")),
            "due": ("103", _("Total de la taxe due")),
            "deductible": ("104", _("Total de la taxe déductible")),
            "a_payer": ("105", _("Excédent à payer")),
            "credit": ("105", _("Excédent en faveur de l'assujetti")),
        },
    },
    "ES": {
        "formulaire": _("Modelo 303 (IVA)"),
        "taux": {
            4: ("01", _("Régimen general 4 % – base imponible")),
            10: ("04", _("Régimen general 10 % – base imponible")),
            21: ("07", _("Régimen general 21 % – base imponible")),
        },
        "cases": {
            "intra": ("120", _("Operaciones no sujetas por reglas de localización")),
            "due": ("27", _("Total cuota devengada")),
            "deductible": ("45", _("Total a deducir")),
            "a_payer": ("71", _("Resultado de la liquidación (a ingresar)")),
            "credit": ("71", _("Resultado de la liquidación (a compensar / devolver)")),
        },
    },
    # Irlande : VAT3 (revenue.ie) ; Danemark : momsangivelse, rubriques sans numéro (skat.dk) ; les deux ne demandent pas les bases
    "IE": {
        "formulaire": _("VAT3 return"),
        "sans_bases": True,
        "taux": {},
        "cases": {
            "intra": ("ES1", _("Intra-EU supplies of services")),
            "due": ("T1", _("VAT on sales")),
            "deductible": ("T2", _("VAT on purchases")),
            "a_payer": ("T3", _("VAT payable")),
            "credit": ("T4", _("VAT repayable")),
        },
    },
    "DK": {
        "formulaire": _("Momsangivelse (TastSelv Erhverv)"),
        "sans_bases": True,
        "taux": {},
        "cases": {
            "intra": ("B", _("Rubrik B – ydelser (værdien af ydelsessalg til andre EU-lande)")),
            "due": ("—", _("Salgsmoms (udgående moms)")),
            "deductible": ("—", _("Købsmoms (indgående moms)")),
            "a_payer": ("—", _("Momstilsvar – at betale")),
            "credit": ("—", _("Momstilsvar – negativt (udbetales)")),
        },
    },
    # Suède : momsdeklaration SKV 4700 – la case 05 réunit toutes les bases, l'impôt se ventile en 10, 11 et 12
    "SE": {
        "formulaire": _("Momsdeklaration (SKV 4700)"),
        "taux": {
            25: ("05", _("Momspliktig försäljning 25 % (moms : ruta 10)")),
            12: ("05", _("Momspliktig försäljning 12 % (moms : ruta 11)")),
            6: ("05", _("Momspliktig försäljning 6 % (moms : ruta 12)")),
        },
        "cases": {
            "intra": ("39", _("Försäljning av tjänster till annat EU-land (à vérifier)")),
            "due": ("10–12", _("Utgående moms")),
            "deductible": ("48", _("Ingående moms att dra av")),
            "a_payer": ("49", _("Moms att betala eller få tillbaka")),
            "credit": ("49", _("Moms att betala eller få tillbaka")),
        },
    },
    # Finlande : les cases 301 à 303 reçoivent l'impôt, pas la base
    "FI": {
        "formulaire": _("Arvonlisäveroilmoitus (OmaVero)"),
        "taux": {
            25.5: ("301", _("Kotimaan myynti 25,5 % – base (déclarer l'impôt en 301)")),
            13.5: ("302", _("Kotimaan myynti 13,5 % – base (déclarer l'impôt en 302)")),
            10: ("303", _("Kotimaan myynti 10 % – base (déclarer l'impôt en 303)")),
        },
        "cases": {
            "intra": ("312", _("Palvelujen myynti muihin EU-maihin (à vérifier)")),
            "due": ("301–303", _("Vero kotimaan myynnistä")),
            "deductible": ("307", _("Kohdekauden vähennettävä vero")),
            "a_payer": ("308", _("Maksettava vero")),
            "credit": ("308", _("Palautukseen oikeuttava vero (négatif)")),
        },
    },
    # Pologne : partie déclarative du JPK_V7 (podatki.gov.pl)
    "PL": {
        "formulaire": _("JPK_V7 (część deklaracyjna)"),
        "total": ("P_37", _("Łączna podstawa opodatkowania")),
        "taux": {
            5: ("P_15", _("Stawka 5 % – podstawa (podatek : P_16)")),
            8: ("P_17", _("Stawka 8 % – podstawa (podatek : P_18)")),
            23: ("P_19", _("Stawka 23 % – podstawa (podatek : P_20)")),
        },
        "cases": {
            "intra": ("P_12", _("Usługi dla podatników z innych państw UE (à vérifier)")),
            "due": ("P_38", _("Razem podatek należny")),
            "deductible": ("P_48", _("Razem podatek naliczony")),
            "a_payer": ("P_51", _("Podatek podlegający wpłacie do urzędu skarbowego")),
            "credit": ("P_53", _("Nadwyżka podatku naliczonego nad należnym")),
        },
    },
    # Tchéquie : přiznání k DPH (adisspr.mfcr.cz)
    "CZ": {
        "formulaire": _("Přiznání k dani z přidané hodnoty"),
        "taux": {
            21: ("1", _("Základní sazba 21 % – základ daně")),
            12: ("2", _("Snížená sazba 12 % – základ daně")),
        },
        "cases": {
            "intra": ("21", _("Poskytnutí služeb s místem plnění v jiném členském státě")),
            "due": ("62", _("Daň na výstupu")),
            "deductible": ("63", _("Odpočet daně")),
            "a_payer": ("64", _("Vlastní daň")),
            "credit": ("65", _("Nadměrný odpočet")),
        },
    },
    # Slovaquie : formulaire valable depuis le 01/07/2025 (pfseform.financnasprava.sk) ; déduction par taux en 18, 18a et 19
    "SK": {
        "formulaire": _("Daňové priznanie k DPH"),
        "taux": {
            19: ("01", _("Znížená sadzba 19 % – základ dane (daň : 02)")),
            5: ("01a", _("Znížená sadzba 5 % – základ dane (daň : 02a)")),
            23: ("03", _("Základná sadzba 23 % – základ dane (daň : 04)")),
        },
        "cases": {
            "due": ("17", _("Daň celkom")),
            "deductible": ("18–19", _("Odpočítanie dane celkom")),
            "a_payer": ("32", _("Vlastná daňová povinnosť")),
            "credit": ("33", _("Nadmerný odpočet")),
        },
    },
    # Slovénie : obrazec DDV-O (pisrs.si) ; le champ 11 réunit les bases de tous les taux
    "SI": {
        "formulaire": _("Obračun DDV (obrazec DDV-O)"),
        "taux": {
            22: ("11", _("Dobave blaga in storitev 22 % – osnova (DDV : polje 21)")),
            9.5: ("11", _("Dobave blaga in storitev 9,5 % – osnova (DDV : polje 22)")),
            5: ("11", _("Dobave blaga in storitev 5 % – osnova (DDV : polje 22a)")),
        },
        "cases": {
            "intra": ("12", _("Dobave blaga in storitev v druge države članice EU")),
            "due": ("21–22a", _("Obračunani DDV")),
            "deductible": ("41–42a", _("Odbitek DDV")),
            "a_payer": ("51", _("Obveznost DDV")),
            "credit": ("52", _("Presežek DDV")),
        },
    },
    # Croatie : obrazac PDV (porezna-uprava.gov.hr) ; la partie IV porte le solde, à payer ou à récupérer
    "HR": {
        "formulaire": _("Prijava PDV-a (obrazac PDV)"),
        "taux": {
            25: ("II.3", _("Isporuke dobara i usluga u RH po stopi 25 % – porezna osnovica")),
            13: ("II.2", _("Isporuke dobara i usluga u RH po stopi 13 % – porezna osnovica")),
            5: ("II.1", _("Isporuke dobara i usluga u RH po stopi 5 % – porezna osnovica")),
        },
        "cases": {
            "intra": ("I.4", _("Obavljene usluge unutar EU (à vérifier)")),
            "due": ("II", _("Oporezive transakcije – ukupno PDV")),
            "deductible": ("III", _("Obračunani pretporez – ukupno")),
            "a_payer": ("IV", _("Obveza PDV-a – za uplatu")),
            "credit": ("IV", _("Obveza PDV-a – za povrat")),
        },
    },
    # Roumanie : decont de TVA 300, modèle OPANAF 174/2026 (anaf.ro)
    "RO": {
        "formulaire": _("Decont de TVA (formular 300)"),
        "taux": {
            21: ("9", _("Livrări de bunuri și prestări de servicii, cota 21 % – bază")),
            11: ("10", _("Livrări de bunuri și prestări de servicii, cota 11 % – bază")),
        },
        "cases": {
            "intra": ("3.1", _("Prestări de servicii intracomunitare")),
            "due": ("19", _("Total taxă colectată")),
            "deductible": ("35", _("Total taxă dedusă")),
            "a_payer": ("37", _("Taxa de plată în perioada de raportare")),
            "credit": ("36", _("Suma negativă a TVA în perioada de raportare")),
        },
    },
    # Bulgarie : spravka-deklaratsia, annexe 13 du PPZDDS
    "BG": {
        "formulaire": _("Справка-декларация за ДДС"),
        "taux": {
            20: ("11", _("Облагаеми доставки 20 % – данъчна основа (ДДС : кл. 21)")),
            9: ("13", _("Облагаеми доставки 9 % – данъчна основа (ДДС : кл. 24)")),
        },
        "cases": {
            "intra": ("17", _("Услуги с място на изпълнение в друга държава членка (à vérifier)")),
            "due": ("20", _("Всичко начислен ДДС")),
            "deductible": ("40", _("Общо данъчен кредит")),
            "a_payer": ("50", _("ДДС за внасяне")),
            "credit": ("60", _("ДДС за възстановяване")),
        },
    },
    # Estonie : käibedeklaratsioon, vorm KMD (emta.ee)
    "EE": {
        "formulaire": _("Käibedeklaratsioon (KMD)"),
        "taux": {
            24: ("1", _("24 % määraga maksustatavad toimingud ja tehingud")),
            13: ("2²", _("13 % määraga maksustatavad toimingud ja tehingud")),
            9: ("2", _("9 % määraga maksustatavad toimingud ja tehingud")),
        },
        "cases": {
            "intra": ("3.1", _("Kauba ühendusesisene käive ja teise liikmesriigi maksukohustuslasele osutatud teenused")),
            "due": ("4", _("Käibemaks kokku")),
            "deductible": ("5", _("Kokku sisendkäibemaks")),
            "a_payer": ("12", _("Tasumisele kuuluv käibemaks")),
            "credit": ("13", _("Enammakstud käibemaks")),
        },
    },
    # Lettonie : PVN deklarācija (likumi.lv, vid.gov.lv)
    "LV": {
        "formulaire": _("PVN deklarācija"),
        "taux": {
            21: ("41", _("Ar PVN standartlikmi apliekamie darījumi (21 %)")),
            12: ("42", _("Ar PVN samazināto likmi 12 % apliekamie darījumi")),
            5: ("42¹", _("Ar PVN samazināto likmi 5 % apliekamie darījumi")),
        },
        "cases": {
            "intra": ("48²", _("Sniegtie pakalpojumi citu ES dalībvalstu nodokļa maksātājiem")),
            "due": ("S", _("Kopsumma – aprēķinātais nodoklis")),
            "deductible": ("P", _("Kopsumma – priekšnodoklis")),
            "a_payer": ("80", _("Valsts budžetā maksājamā nodokļa summa (à vérifier)")),
            "credit": ("70", _("No valsts budžeta atmaksājamā summa (à vérifier)")),
        },
    },
    # Lituanie : FR0600, version 2026 (vmi.lt) ; le champ 11 réunit les bases de tous les taux
    "LT": {
        "formulaire": _("PVM deklaracija (FR0600)"),
        "taux": {
            21: ("11", _("PVM apmokestinami sandoriai 21 % – vertė (PVM : 29)")),
            12: ("11", _("PVM apmokestinami sandoriai 12 % – vertė (PVM : 29A)")),
            5: ("11", _("PVM apmokestinami sandoriai 5 % – vertė (PVM : 31)")),
        },
        "cases": {
            "intra": ("20", _("Už šalies teritorijos ribų suteiktos paslaugos")),
            "due": ("29–31", _("Pardavimo PVM")),
            "deductible": ("35", _("Atskaitomas PVM")),
            "a_payer": ("36", _("Mokėtinas į biudžetą PVM")),
            "credit": ("36", _("Grąžintinas iš biudžeto (-) PVM")),
        },
    },
    # Chypre : VAT return, guide du Tax Department (mof.gov.cy)
    "CY": {
        "formulaire": _("VAT return (VAT 4)"),
        "total": ("6", _("Total value of sales and other outputs excluding VAT")),
        "taux": {},
        "cases": {
            "intra": ("8B", _("Total value of services provided in other Member States")),
            "due": ("3", _("Total VAT due")),
            "deductible": ("4", _("Input VAT")),
            "a_payer": ("5", _("VAT payable")),
            "credit": ("5", _("VAT refundable")),
        },
    },
    # Malte : VAT return des assujettis « article 10 » (spécimen 2024 et guides 2026)
    "MT": {
        "formulaire": _("VAT return (Article 10)"),
        "taux": {
            18: ("18", _("Taxable goods/services @ 18 % – value (tax : 23)")),
            12: ("18b", _("Taxable services @ 12 % – value (tax : 23b)")),
            7: ("18a", _("Taxable services @ 7 % – value (tax : 23a)")),
            5: ("19", _("Taxable goods/services @ 5 % – value (tax : 24)")),
        },
        "cases": {
            "intra": ("1", _("Exempt IC supplies of goods and supplies of services where customer is liable for the tax")),
            "due": ("26", _("Total output VAT")),
            "deductible": ("39", _("Total deductible input VAT")),
            "a_payer": ("45", _("Tax payable")),
            "credit": ("42", _("Excess credit carried forward")),
        },
    },
    # Portugal : declaração periódica de IVA, quadro 06 (Portugal continental ; Madère et Açores ont d'autres taux)
    "PT": {
        "formulaire": _("Declaração periódica de IVA (quadro 06)"),
        "total": ("90", _("Total da base tributável")),
        "taux": {
            6: ("1", _("Taxa reduzida 6 % – base tributável (imposto : campo 2)")),
            13: ("5", _("Taxa intermédia 13 % – base tributável (imposto : campo 6)")),
            23: ("3", _("Taxa normal 23 % – base tributável (imposto : campo 4)")),
        },
        "cases": {
            "intra": ("7", _("Transmissões intracomunitárias e operações assimiladas (à vérifier)")),
            "due": ("92", _("Imposto a favor do Estado")),
            "deductible": ("91", _("Imposto a favor do sujeito passivo")),
            "a_payer": ("93", _("Imposto a entregar ao Estado")),
            "credit": ("94", _("Crédito de imposto a recuperar")),
        },
    },
    "IT": {
        "formulaire": _("Comunicazione liquidazioni periodiche IVA (LIPE)"),
        "total": ("VP2", _("Totale operazioni attive (al netto dell'IVA)")),
        "taux": {},
        "cases": {
            "intra": None,
            "due": ("VP4", _("IVA esigibile")),
            "deductible": ("VP5", _("IVA detratta")),
            "a_payer": ("VP6", _("IVA dovuta")),
            "credit": ("VP6", _("IVA a credito")),
        },
    },
    "AT": {
        "formulaire": _("Umsatzsteuervoranmeldung (U30)"),
        "total": ("000", _("Gesamtbetrag der Bemessungsgrundlagen")),
        "taux": {
            20: ("022", _("Normalsteuersatz 20 % – Bemessungsgrundlage")),
            10: ("029", _("Ermäßigter Steuersatz 10 % – Bemessungsgrundlage")),
            13: ("006", _("Ermäßigter Steuersatz 13 % – Bemessungsgrundlage")),
        },
        "cases": {
            "intra": None,
            "due": None,
            "deductible": ("060", _("Gesamtbetrag der Vorsteuern")),
            "a_payer": ("095", _("Vorauszahlung (Zahllast)")),
            "credit": ("095", _("Überschuss")),
        },
    },
}

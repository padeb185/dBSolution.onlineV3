# -*- coding: utf-8 -*-
"""
Socle commun des paies nationales européennes (un module par pays dans utilisateurs/paie_ue/).

Un module de pays déclare :
    CODE, ANNEE (année des barèmes), HEURES_MOIS_TEMPS_PLEIN, MINIMUM_HORAIRE, CONGES (jours légaux pour un
    temps plein de 5 jours / semaine), OPTIONS (données propres au pays, saisies dans la paie), REGLES (libellés,
    organismes, échéances : voir utilisateurs/paie_pays.py), SOURCES et calculer(p).

calculer(p) reçoit une Paie et y inscrit chaque ligne :
    p.sal(...)    cotisation retenue au salarié        p.pat(...)   cotisation due par l'employeur
    p.impot(...)  impôt retenu (négatif = crédit)      p.info(...)  ligne d'information de la fiche
"""
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP, ROUND_UP

from django.utils.translation import gettext as _

ZERO = Decimal("0")
Q2 = Decimal("0.01")


def D(x):
    if isinstance(x, Decimal):
        return x
    if x in (None, ""):
        return ZERO
    return Decimal(str(x).replace(",", ".").replace(" ", "").replace("\u202f", ""))


def r2(x):
    return D(x).quantize(Q2, rounding=ROUND_HALF_UP)


def multiple(x, pas, sens="bas"):
    """Arrondi à un multiple de `pas` : vers le bas, le haut ou au plus proche."""
    mode = {"bas": ROUND_DOWN, "haut": ROUND_UP}.get(sens, ROUND_HALF_UP)
    pas = D(pas)
    return (D(x) / pas).to_integral_value(rounding=mode) * pas


def bareme(montant, tranches):
    """Impôt progressif non arrondi : tranches = [(plafond ou None, taux %), …]."""
    r, impot, bas = max(D(montant), ZERO), ZERO, ZERO
    for plafond, taux in tranches:
        haut = r if plafond is None else min(r, D(plafond))
        if haut > bas:
            impot += (haut - bas) * D(taux) / 100
        if plafond is None or r <= D(plafond):
            break
        bas = D(plafond)
    return impot


def plafonner(mensuel, prime, plafond_annuel):
    """Assiette du mois sous plafond : mensuel limité à plafond / 12, prime limitée au solde annuel."""
    mensuel, prime, plafond = D(mensuel), D(prime), D(plafond_annuel)
    an = mensuel * 12
    return min(mensuel, plafond / 12) + (min(an + prime, plafond) - min(an, plafond))


def annualiser(fonction, mensuel, prime=ZERO):
    """Retenue du mois d'un impôt annuel : 1/12 de l'impôt de l'année + impôt marginal de la prime."""
    an = D(mensuel) * 12
    base = fonction(an)
    return base / 12, (fonction(an + D(prime)) - base if prime else ZERO)


class Option:
    """Donnée de paie propre au pays. type : decimal, entier, bool ou choix."""

    def __init__(self, nom, libelle, type="decimal", defaut=None, choix=(), aide=""):
        self.nom, self.libelle, self.type, self.defaut = nom, libelle, type, defaut
        self.choix, self.aide = list(choix), aide

    def lire(self, valeur):
        if self.type == "bool":
            if isinstance(valeur, str):
                return valeur in ("True", "true", "1", "on")
            return bool(self.defaut) if valeur is None else bool(valeur)
        if valeur in (None, ""):
            valeur = self.defaut
        if self.type == "decimal":
            return None if valeur in (None, "") else D(valeur)
        if self.type == "entier":
            return int(D(valeur or 0))
        valides = [str(c[0]) for c in self.choix]
        return str(valeur) if str(valeur) in valides else str(self.defaut)


# Option commune à tous les pays
PRIME = Option("prime", "", "decimal", "0")


class Options(dict):
    def __getattr__(self, nom):
        try:
            return self[nom]
        except KeyError as exc:
            raise AttributeError(nom) from exc


class Paie:
    def __init__(self, module, salaire, prime, atn, options, statut, fraction, annee, mois, enfants, cumul):
        self.module, self.o = module, options
        self.salaire, self.prime, self.atn = salaire, prime, atn
        self.brut = salaire + prime
        self.mensuel = salaire + atn             # assiette régulière du mois (sans la prime)
        self.base = self.brut + atn              # assiette du mois, prime et avantages compris
        self.statut, self.dirigeant = statut, statut == "dirigeant"
        self.fraction, self.annee, self.mois = fraction, annee, mois
        self.enfants = int(enfants or 0)
        self.cumul = cumul                       # {"brut": salaires soumis des mois précédents de l'année}
        self.lignes, self.infos, self.organismes = [], [], {}
        self.imposable = self.base
        self.total_sal = self.total_pat = self.total_impot = ZERO

    def _ligne(self, genre, libelle, base, taux, montant, org, compte):
        montant = r2(D(base) * D(taux) / 100 if montant is None else montant)
        if montant:
            self.lignes.append({"genre": genre, "libelle": str(libelle), "organisme": org, "montant": montant,
                                "base": r2(base) if base is not None else None,
                                "taux": D(taux) if taux is not None else None})
            if genre != "impot":
                o = self.organismes.setdefault(org, {"sal": ZERO, "pat": ZERO, "compte": compte})
                o[genre] += montant
        return montant

    def sal(self, libelle, base=None, taux=None, montant=None, org="social", compte="454000"):
        m = self._ligne("sal", libelle, base, taux, montant, org, compte)
        self.total_sal += m
        return m

    def pat(self, libelle, base=None, taux=None, montant=None, org="social", compte="454000"):
        m = self._ligne("pat", libelle, base, taux, montant, org, compte)
        self.total_pat += m
        return m

    def impot(self, libelle, montant, base=None, taux=None):
        m = self._ligne("impot", libelle, base, taux, montant, "impot", "453000")
        self.total_impot += m
        return m

    def info(self, libelle, montant, unite=None):
        self.infos.append({"libelle": str(libelle), "montant": r2(montant), "unite": unite})


def pct(x):
    """12.30 → « 12,3 »."""
    return f"{D(x).normalize():f}".replace(".", ",")


class Moteur:
    """Adapte un module de pays à l'interface attendue par PaieUtilisateur (voir paie_royaume_uni)."""

    COMPTES = ("618000", "620200", "621000", "453000", "454000", "459000", "455000", "550000")

    def __init__(self, module):
        self.module = module
        self.CODE = module.CODE
        self.HEURES_MOIS_TEMPS_PLEIN = D(module.HEURES_MOIS_TEMPS_PLEIN)
        self.MINIMUM_HORAIRE = D(module.MINIMUM_HORAIRE)
        self.OPTIONS = list(module.OPTIONS)

    def options(self, saisies=None):
        saisies = saisies or {}
        return Options({o.nom: o.lire(saisies.get(o.nom)) for o in [PRIME] + self.OPTIONS})

    def calculer_paie(self, brut, statut="employe", regime_travail=100, taux_horaire=None, heures_sup=0,
                      majoration_heures_sup=0, atn_autres=0, voiture=None, date_paie=None, conges_jours_pris=0,
                      conges_jours_droit=None, parametres=None, enfants=0, cumul_annee=None):
        from datetime import date
        m = self.module
        date_paie = date_paie or date.today()
        o = self.options(parametres)
        fraction = (D(regime_travail or 100) / 100) or Decimal("1")
        brut_base = r2(brut or 0)
        sup = ZERO
        if heures_sup and taux_horaire and statut != "dirigeant":
            sup = r2(D(heures_sup) * D(taux_horaire) * (1 + D(majoration_heures_sup or 0) / 100))
        prime, atn = r2(max(o.prime or ZERO, ZERO)), r2(atn_autres or 0)
        p = Paie(m, brut_base + sup, prime, atn, o, statut, fraction, date_paie.year, date_paie.month, enfants,
                 cumul_annee or {"brut": ZERO})
        p.contractuel = brut_base                # salaire du mois sans heures supplémentaires ni prime
        m.calculer(p)
        net = r2(p.brut - p.total_sal - p.total_impot)
        droit = D(conges_jours_droit) if conges_jours_droit not in (None, "") else \
            (D(m.CONGES) * fraction).quantize(Decimal("0.1"))
        z = ZERO
        return {
            "pays": m.CODE, "moteur_ue": True, "annee_bareme": m.ANNEE, "annee": date_paie.year,
            "fraction": fraction, "brut_base": brut_base, "montant_heures_sup": sup, "prime": prime,
            "brut": p.brut, "brut_majore": p.base, "onss_brut": p.total_sal, "bonus_emploi": z, "onss": p.total_sal,
            "atn_voiture": z, "atn_total": atn, "imposable": r2(max(p.imposable, z)), "reduction_heures_sup": z,
            "precompte": p.total_impot,
            "taux_precompte": r2(p.total_impot / p.imposable * 100) if p.imposable > 0 else z,
            "soli": z, "kirchensteuer": z, "pret_etudiant": z, "impots_total": p.total_impot, "csss": z,
            "double_pecule": None, "treizieme_mois": None,
            "conges": {"droit": droit, "jours_pris": D(conges_jours_pris or 0), "simple_pecule": z,
                       "pecule_ouvrier_annuel": z, "salaire_journalier": z},
            "net": net, "taux_patronal": r2(p.total_pat / p.base * 100) if p.base > 0 else z,
            "cotisations_patronales": p.total_pat, "reduction_structurelle": z, "reduction_groupe_cible": z,
            "cotisations_patronales_nettes": p.total_pat, "vacances_employeur": z, "cotisation_co2": z,
            "brut_employeur": r2(p.brut + p.total_pat), "dirigeant": p.dirigeant,
            "sv_an": p.total_sal, "sv_ag": p.total_pat, "par_organisme": p.organismes,
            "lignes_cotisations": p.lignes, "infos": p.infos,
        }

    def lignes_fiche(self, r, ligne, salaire_brut_heure=None, heures=None, heures_sup=None, majoration=0,
                     devise="€"):
        L = [ligne(_("Salaire de base"), base=heures or None, taux=salaire_brut_heure, unite_taux=f"{devise}/h",
                   montant=r["brut_base"], signe="+")]
        if r["montant_heures_sup"]:
            L.append(ligne(_("Heures supplémentaires (majoration %(m)s %%)") % {"m": majoration}, base=heures_sup,
                           montant=r["montant_heures_sup"], signe="+"))
        if r["prime"]:
            L.append(ligne(_("Prime, 13e / 14e mois ou pécule versé ce mois"), montant=r["prime"], signe="+"))
        L.append(ligne(_("Rémunération brute"), montant=r["brut"], style="total"))
        if r["atn_total"]:
            L.append(ligne(_("Avantages en nature (imposables, non versés)"), montant=r["atn_total"], style="info"))
        for c in r["lignes_cotisations"]:
            if c["genre"] == "sal":
                L.append(ligne(c["libelle"], base=c["base"], taux=c["taux"], montant=abs(c["montant"]),
                               signe="-" if c["montant"] > 0 else "+"))
        L.append(ligne(_("Rémunération imposable"), montant=r["imposable"], style="info"))
        for c in r["lignes_cotisations"]:
            if c["genre"] == "impot":
                L.append(ligne(c["libelle"], base=c["base"], taux=c["taux"], montant=abs(c["montant"]),
                               signe="-" if c["montant"] > 0 else "+"))
        L.append(ligne(_("Net à payer"), montant=r["net"], style="total"))
        for i in r["infos"]:
            L.append(ligne(i["libelle"], montant=i["montant"], style="info", unite=i["unite"]))
        if r["annee"] != r["annee_bareme"]:
            L.append(ligne(_("Attention : barèmes %(b)s appliqués à une paie de %(a)s") % {
                "b": r["annee_bareme"], "a": r["annee"]}, style="info"))
        conges = r["conges"]
        if conges["jours_pris"] or conges["droit"]:
            L.append(ligne(_("Congés : droit annuel"), montant=conges["droit"], style="info", unite="j"))
            L.append(ligne(_("Congés : jours pris ce mois"), montant=conges["jours_pris"], style="info", unite="j"))
        return L

    def ecritures_paie(self, statut, brut, par_organisme=None, impots=ZERO, net_salaire=ZERO, date_paiement=None):
        """Écritures en comptes internes (PCMN), converties dans le plan national à l'affichage."""
        L = []

        def ligne(compte, libelle, debit=ZERO, credit=ZERO, type_="salaire"):
            debit, credit = r2(debit), r2(credit)
            if debit < 0 or credit < 0:           # crédit d'impôt restitué au salarié : créance sur le Trésor
                debit, credit = max(-credit, ZERO), max(-debit, ZERO)
            if debit or credit:
                L.append({"compte": compte, "intitule": "", "libelle": libelle, "debit": debit, "credit": credit,
                          "type": type_})

        regles = self.module.REGLES
        ligne("618000" if statut == "dirigeant" else "620200", _("Rémunération brute"), debit=D(brut))
        organismes = par_organisme or {}
        # 621000 : seul compte de charges patronales présent dans tous les plans nationaux
        ligne("621000", _("Cotisations sociales et de prévoyance patronales"),
              debit=sum((D(o.get("pat")) for o in organismes.values()), ZERO))
        ligne("453000", str(regles["impot"][0]), credit=D(impots))
        noms = regles.get("organismes", {})
        for cle, o in organismes.items():
            ligne(o.get("compte") or "454000", str(noms.get(cle) or regles["social"][0]),
                  credit=D(o.get("sal")) + D(o.get("pat")))
        ligne("455000", _("Rémunération nette"), credit=D(net_salaire))
        if date_paiement and net_salaire:
            ligne("455000", _("Paiement de la rémunération nette"), debit=D(net_salaire), type_="paiement")
            ligne("550000", _("Paiement de la rémunération nette"), credit=D(net_salaire), type_="paiement")
        return L

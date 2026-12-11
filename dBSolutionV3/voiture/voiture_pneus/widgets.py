"""
Choix d'un pneu en cascade dans les maintenances (contrôle pneus, check-up, check-up piste) :
manufacturier → nom (gamme) → taille → pneu (indices, homologation).

    SelectPneuCascade(prefixe="pneu_train_av")

Le widget est un <select> ordinaire (une option par pneu, avec data-fabricant / data-nom / data-taille) suivi
d'un petit script qui relie les champs du même train :
  - id_<prefixe>_fabricant      : manufacturier (champ du modèle) ;
  - id_<prefixe>_filtre_nom     : nom du pneu (rempli par le script d'après le manufacturier) ;
  - id_<prefixe>_filtre_taille  : taille (remplie d'après le manufacturier et le nom).
L'option vide garde la même référence que le train monté.
"""
from django import forms
from django.utils.html import escapejs
from django.utils.safestring import mark_safe


def taille_pneu(pneu):
    from .dimension import dimension
    return dimension(pneu.pneus_largeur, pneu.pneus_hauteur, pneu.pneus_jante, pneu.indice_vitesse or "",
                     pneu.indice_charge or "")


def libelle_pneu(pneu):
    """« Pilot Sport 5 – 225/45 R17 94Y (AO) »."""
    vitesse = (pneu.indice_vitesse or "").replace("ZR", "").strip()
    morceaux = [pneu.nom_type or pneu.get_type_pneus_display(), "–", taille_pneu(pneu),
                f"{pneu.indice_charge or ''}{vitesse}"]
    if getattr(pneu, "numero_oem", ""):
        morceaux.append(f"({pneu.numero_oem})")
    return " ".join(m for m in morceaux if m)


class SelectPneuCascade(forms.Select):

    def __init__(self, prefixe, textes=None, attrs=None, choices=()):
        super().__init__(attrs=attrs, choices=choices)
        self.prefixe = prefixe
        self.textes = textes or {}

    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex=subindex, attrs=attrs)
        pneu = getattr(value, "instance", None)
        if pneu is not None:
            option["attrs"].update({"data-fabricant": pneu.manufacturier, "data-nom": pneu.nom_type or "",
                                    "data-taille": taille_pneu(pneu)})
        return option

    def render(self, name, value, attrs=None, renderer=None):
        html = super().render(name, value, attrs, renderer)
        p = escapejs(self.prefixe)
        tous = escapejs(self.textes.get("tous", "—"))
        script = """
<script>
(function () {
    var p = "%(p)s", TOUS = "%(tous)s";
    var pneu = document.getElementById("id_" + p + "_nouveau");
    if (!pneu || pneu.dataset.cascade) return;
    pneu.dataset.cascade = "1";
    var fab = document.getElementById("id_" + p + "_fabricant"),
        nom = document.getElementById("id_" + p + "_filtre_nom"),
        taille = document.getElementById("id_" + p + "_filtre_taille");
    var options = Array.from(pneu.options).map(function (o) { return o.cloneNode(true); });
    function valeurs(cle, filtre) {
        var vus = [];
        options.forEach(function (o) {
            if (o.value && filtre(o) && o.dataset[cle] && vus.indexOf(o.dataset[cle]) < 0) vus.push(o.dataset[cle]);
        });
        return vus.sort(function (a, b) { return a.localeCompare(b, undefined, {numeric: true}); });
    }
    function remplir(sel, liste) {
        if (!sel) return;
        var garde = sel.value || sel.dataset.initial || "";
        sel.innerHTML = "";
        sel.add(new Option(TOUS, ""));
        liste.forEach(function (v) { sel.add(new Option(v, v)); });
        if (liste.indexOf(garde) >= 0) sel.value = garde;
        sel.dataset.initial = "";
    }
    var f = function () { return fab && fab.value && fab.value !== "CHOISIR" ? fab.value : ""; };
    var okFab = function (o) { return !f() || o.dataset.fabricant === f(); };
    var okNom = function (o) { return okFab(o) && (!nom || !nom.value || o.dataset.nom === nom.value); };
    var okTaille = function (o) { return okNom(o) && (!taille || !taille.value || o.dataset.taille === taille.value); };
    function majPneus() {
        var garde = pneu.value;
        pneu.innerHTML = "";
        options.forEach(function (o) { if (!o.value || okTaille(o)) pneu.appendChild(o.cloneNode(true)); });
        pneu.value = Array.from(pneu.options).some(function (o) { return o.value === garde; }) ? garde : "";
    }
    function majNoms() { remplir(nom, valeurs("nom", okFab)); majTailles(); }
    function majTailles() { remplir(taille, valeurs("taille", okNom)); majPneus(); }
    // Pneu déjà choisi (modification) : filtres positionnés sur sa marque, son nom et sa taille
    var choisi = pneu.options[pneu.selectedIndex];
    if (choisi && choisi.value) {
        if (fab && (!fab.value || fab.value === "CHOISIR")) fab.value = choisi.dataset.fabricant;
        if (nom) nom.dataset.initial = choisi.dataset.nom;
        if (taille) taille.dataset.initial = choisi.dataset.taille;
    }
    if (fab) fab.addEventListener("change", majNoms);
    if (nom) nom.addEventListener("change", majTailles);
    if (taille) taille.addEventListener("change", majPneus);
    pneu.addEventListener("change", function () {
        var o = pneu.options[pneu.selectedIndex];
        if (o && o.value && fab && o.dataset.fabricant) fab.value = o.dataset.fabricant;
    });
    majNoms();
})();
</script>""" % {"p": p, "tous": tous}
        return mark_safe(html + script)


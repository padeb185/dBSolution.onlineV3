/*
 * Bouton « + » à côté de chaque liste de fournisseurs d'un formulaire de saisie : ouvre le formulaire d'ajout
 * de fournisseur dans une fenêtre ; à l'enregistrement, le fournisseur est ajouté à la liste et sélectionné,
 * sans perdre ce qui est déjà saisi dans le formulaire d'origine.
 * Configuration : window.AJOUT_FOURNISSEUR = {url, titre} (base.html).
 */
(function () {
    "use strict";
    var cfg = window.AJOUT_FOURNISSEUR;
    if (!cfg || !cfg.url) return;
    var SELECTEUR = 'select[name="fournisseur"], select[name$="-fournisseur"], select[name="fournisseur_id"]';
    var cible = null;   // liste d'où le « + » a été cliqué

    function listes() {
        return Array.prototype.filter.call(document.querySelectorAll(SELECTEUR), function (s) {
            // formulaires de saisie seulement : pas les filtres (GET) ni les listes désactivées
            return s.form && (s.form.getAttribute("method") || "").toLowerCase() === "post" && !s.disabled;
        });
    }

    function equiper(select) {
        if (select.dataset.ajoutFournisseur) return;
        select.dataset.ajoutFournisseur = "1";
        var boite = document.createElement("div");
        boite.style.cssText = "display:flex;gap:.5rem;align-items:center;";
        select.parentNode.insertBefore(boite, select);
        boite.appendChild(select);
        select.style.flex = "1 1 auto";
        select.style.minWidth = "0";
        var bouton = document.createElement("button");
        bouton.type = "button";
        bouton.textContent = "+";
        bouton.title = cfg.titre || "+";
        bouton.setAttribute("aria-label", cfg.titre || "+");
        bouton.style.cssText = "flex:0 0 auto;width:2.25rem;height:2.25rem;border-radius:.375rem;background:#1d4ed8;" +
            "color:#fff;font-weight:700;font-size:1.25rem;line-height:1;cursor:pointer;";
        bouton.addEventListener("click", function () {
            cible = select;
            var sep = cfg.url.indexOf("?") === -1 ? "?" : "&";
            var f = window.open(cfg.url + sep + "popup=1", "ajout_fournisseur", "width=900,height=800,scrollbars=yes");
            if (f) f.focus();
        });
        boite.appendChild(bouton);
    }

    function ajouter(id, nom) {
        listes().forEach(function (s) {
            var existe = Array.prototype.some.call(s.options, function (o) { return o.value === id; });
            if (!existe) s.appendChild(new Option(nom, id));
        });
        if (cible) {
            cible.value = id;
            cible.dispatchEvent(new Event("change", {bubbles: true}));
            if (window.jQuery) window.jQuery(cible).trigger("change.select2");
        }
    }

    window.addEventListener("message", function (e) {
        if (e.origin !== window.location.origin) return;
        var d = e.data || {};
        if (d.type === "fournisseur_cree" && d.id) ajouter(String(d.id), String(d.nom || ""));
    });

    function initialiser() { listes().forEach(equiper); }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initialiser);
    else initialiser();
    // lignes ajoutées après coup (formulaires à lignes multiples)
    new MutationObserver(function () { initialiser(); }).observe(document.documentElement, {childList: true, subtree: true});
})();

/* Plan tarifaire : prix TVAC et caution fixe repris quand véhicule + circuit + tours / km correspondent.
   Un prix saisi à la main n'est jamais remplacé ; un prix repris du plan suit les changements. */
(function () {
    const el = document.getElementById("plans-tarifaires");
    const form = document.getElementById("location-form");
    if (!el || !form) return;
    const P = JSON.parse(el.textContent || "[]");
    if (!P.length) return;
    const CLES = ["voiture_exemplaire", "type_location", "circuit", "nombre_tours", "kilometrage"];
    const MSG = "msg";
    const entier = (v) => { const x = parseInt(v, 10); return isNaN(x) ? null : x; };
    const nombre = (v) => { const x = parseFloat(String(v || "").replace(",", ".")); return isNaN(x) ? 0 : x; };
    const groupe = (n) => n.closest(".ligne-vehicule-sup") || form;
    const champ = (g, nom) => g.querySelector(`[name='${nom}'], [name$='-${nom}']`);
    const nomBase = (n) => (n.name || "").replace(/^.*-/, "");

    function trouver(g) {
        const v = champ(g, "voiture_exemplaire"), c = champ(g, "circuit"), t = champ(g, "type_location");
        if (!v || !v.value || !c || !c.value || (t && t.value !== "circuit")) return null;
        const tours = entier(champ(g, "nombre_tours") && champ(g, "nombre_tours").value);
        const km = entier(champ(g, "kilometrage") && champ(g, "kilometrage").value);
        if (tours === null && km === null) return null;
        return P.find(function (p) {
            if (p.vehicule !== v.value || p.circuit !== c.value) return false;
            if (tours !== null && p.tours !== null && p.tours !== tours) return false;
            if (km !== null && p.km !== null && p.km !== km) return false;
            return (tours !== null && p.tours === tours) || (km !== null && p.km === km);
        }) || null;
    }

    function appliquer(g) {
        const plan = trouver(g), prix = champ(g, "prix");
        if (prix) {
            let info = g.querySelector(".info-plan-tarifaire");
            if (plan && (!prix.value || prix.dataset.auto === "1")) {
                prix.value = plan.prix;
                prix.dataset.auto = "1";
                prix.dispatchEvent(new Event("input", {bubbles: true}));
                if (!info) {
                    info = document.createElement("p");
                    info.className = "info-plan-tarifaire text-sm text-green-700 mt-1";
                    info.textContent = MSG;
                    prix.insertAdjacentElement("afterend", info);
                }
            } else if (!plan && prix.dataset.auto === "1") {
                prix.value = ""; delete prix.dataset.auto;
                prix.dispatchEvent(new Event("input", {bubbles: true}));
                if (info) info.remove();
            }
        }
        // Caution fixe du véhicule : formulaire de modification ou véhicule 1
        const caution = document.getElementById("id_caution_montant");
        if (caution && (g === form || g.dataset.principal === "1")) {
            if (plan && nombre(plan.caution) > 0 && (!nombre(caution.value) || caution.dataset.auto === "1")) {
                caution.value = plan.caution; caution.dataset.auto = "1";
                caution.dispatchEvent(new Event("input", {bubbles: true}));
                caution.dispatchEvent(new Event("change", {bubbles: true}));
            } else if (!plan && caution.dataset.auto === "1") {
                caution.value = ""; delete caution.dataset.auto;
                caution.dispatchEvent(new Event("change", {bubbles: true}));
            }
        }
    }

    function surEvenement(e) {
        const n = e.target;
        if (!n.name) return;
        const base = nomBase(n);
        if (e.isTrusted && (base === "prix" || n.id === "id_caution_montant")) {
            delete n.dataset.auto;  // saisie manuelle : on n'y touche plus
            const info = groupe(n).querySelector(".info-plan-tarifaire");
            if (base === "prix" && info) info.remove();
            return;
        }
        if (CLES.includes(base)) appliquer(groupe(n));
    }
    form.addEventListener("change", surEvenement);
    form.addEventListener("input", surEvenement);
    // Au chargement : seulement les prix encore vides
    const groupes = form.querySelectorAll(".ligne-vehicule-sup");
    (groupes.length ? Array.from(groupes) : [form]).forEach(appliquer);
})();

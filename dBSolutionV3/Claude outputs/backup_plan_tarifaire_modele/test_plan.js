/* Plan tarifaire : recherché en base (véhicule, sinon modèle / génération / variante, + circuit + tours / km).
   Prix TVAC et caution fixe repris ; un prix saisi à la main n'est jamais remplacé, un prix repris suit les changements. */
(function () {
    const form = document.getElementById("location-form");
    if (!form) return;
    const URL_PLAN = "/plan/";
    const CLES = ["voiture_exemplaire", "type_location", "circuit", "nombre_tours", "kilometrage"];
    const MSG = {vehicule: "msg",
                 modele: "msg"};
    const nombre = (v) => { const x = parseFloat(String(v || "").replace(",", ".")); return isNaN(x) ? 0 : x; };
    const groupe = (n) => n.closest(".ligne-vehicule-sup") || form;
    const champ = (g, nom) => g.querySelector(`[name='${nom}'], [name$='-${nom}']`);
    const val = (g, nom) => { const c = champ(g, nom); return c ? c.value : ""; };
    const nomBase = (n) => (n.name || "").replace(/^.*-/, "");

    function poser(g, plan) {
        const prix = champ(g, "prix");
        if (prix) {
            let info = g.querySelector(".info-plan-tarifaire");
            if (plan && (!prix.value || prix.dataset.auto === "1")) {
                prix.value = plan.prix; prix.dataset.auto = "1";
                prix.dispatchEvent(new Event("input", {bubbles: true}));
                if (!info) {
                    info = document.createElement("p");
                    info.className = "info-plan-tarifaire text-sm text-green-700 mt-1";
                    prix.insertAdjacentElement("afterend", info);
                }
                info.textContent = MSG[plan.niveau] || MSG.vehicule;
            } else if (!plan && prix.dataset.auto === "1") {
                prix.value = ""; delete prix.dataset.auto;
                prix.dispatchEvent(new Event("input", {bubbles: true}));
                if (info) info.remove();
            }
        }
        // Caution fixe : formulaire de modification ou véhicule 1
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

    function chercher(g) {
        const params = new URLSearchParams({
            vehicule: val(g, "voiture_exemplaire"), circuit: val(g, "circuit"),
            type_location: val(g, "type_location") || "circuit",
            tours: val(g, "nombre_tours"), km: val(g, "kilometrage"),
        });
        if (!params.get("vehicule") || !params.get("circuit") || (!params.get("tours") && !params.get("km"))) {
            poser(g, null); return;
        }
        const jeton = (g._jetonPlan = (g._jetonPlan || 0) + 1);
        fetch(URL_PLAN + "?" + params.toString(), {credentials: "same-origin", headers: {"X-Requested-With": "XMLHttpRequest"}})
            .then(r => r.ok ? r.json() : {plan: null})
            .then(d => { if (jeton === g._jetonPlan) poser(g, d.plan); })
            .catch(() => {});
    }
    const minuteurs = new WeakMap();
    function planifier(g) { clearTimeout(minuteurs.get(g)); minuteurs.set(g, setTimeout(() => chercher(g), 300)); }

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
        if (CLES.includes(base)) planifier(groupe(n));
    }
    form.addEventListener("change", surEvenement);
    form.addEventListener("input", surEvenement);
    // Au chargement : seulement les prix encore vides
    const groupes = form.querySelectorAll(".ligne-vehicule-sup");
    (groupes.length ? Array.from(groupes) : [form]).forEach(function (g) { if (!val(g, "prix")) chercher(g); });
})();

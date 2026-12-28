document.addEventListener("DOMContentLoaded", function () {
    // Second camembert : coûts (couleurs des postes) et recettes (verts)
    const elG = document.getElementById("camembert-couts-recettes");
    if (elG && typeof Chart !== "undefined") {
        const g = JSON.parse(document.getElementById("donnees-camembert-global").textContent);
        const totalG = g.reduce((s, x) => s + x.montant, 0);
        const RECETTE = "Recette";
        const fmtG = v => v.toLocaleString(undefined, {minimumFractionDigits: 2, maximumFractionDigits: 2});
        document.querySelectorAll(".part-global").forEach(td => {
            const m = parseFloat(td.dataset.montant) || 0;
            td.textContent = totalG ? (m / totalG * 100).toFixed(1) + " %" : "";
        });
        new Chart(elG, {
            type: "pie",
            data: {labels: g.map(x => (x.sens === "recette" ? RECETTE + " : " : "") + x.libelle),
                   datasets: [{data: g.map(x => x.montant), backgroundColor: g.map(x => x.couleur),
                               borderColor: g.map(x => x.sens === "recette" ? "#14532d" : "#fff"),
                               borderWidth: g.map(x => x.sens === "recette" ? 3 : 2)}]},
            options: {
                responsive: true,
                plugins: {
                    legend: {position: "bottom", labels: {boxWidth: 12, font: {size: 11}}},
                    tooltip: {callbacks: {label: c => c.label + " : " + fmtG(c.raw) + " € (" + (totalG ? (c.raw / totalG * 100).toFixed(1) : 0) + " %)"}}
                }
            }
        });
    }
    const el = document.getElementById("camembert-couts");
    if (!el || typeof Chart === "undefined") return;
    const d = JSON.parse(document.getElementById("donnees-camembert").textContent);
    const total = d.reduce((s, x) => s + x.montant, 0);
    new Chart(el, {
        type: "pie",
        data: {labels: d.map(x => x.libelle), datasets: [{data: d.map(x => x.montant), backgroundColor: d.map(x => x.couleur), borderColor: "#fff", borderWidth: 2}]},
        options: {
            responsive: true,
            plugins: {
                legend: {position: "bottom", labels: {boxWidth: 12, font: {size: 11}}},
                tooltip: {callbacks: {label: c => c.label + " : " + c.raw.toLocaleString(undefined, {minimumFractionDigits: 2, maximumFractionDigits: 2}) + " € (" + (total ? (c.raw / total * 100).toFixed(1) : 0) + " %)"}}
            }
        }
    });
});

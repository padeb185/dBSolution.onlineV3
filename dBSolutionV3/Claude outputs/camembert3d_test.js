/*
 * Camembert 3D (canvas, sans bibliothèque) : disque incliné + épaisseur, info-bulle au survol,
 * légende HTML (couleur, libellé, valeur, %).
 *
 *   Camembert3D(canvas, legendeEl, {labels: [...], valeurs: [...], unite: " L", decimales: 2,
 *                                   couleurs: [...], vide: "Aucune donnée"})
 * Retourne un objet { maj(labels, valeurs) }.
 */
(function () {
    "use strict";
    var COULEURS = ["#2563eb", "#16a34a", "#f59e0b", "#dc2626", "#7c3aed", "#0891b2", "#db2777",
        "#65a30d", "#ea580c", "#4f46e5", "#0d9488", "#be123c", "#a16207", "#475569", "#9333ea"];

    function assombrir(hex, f) {
        var n = parseInt(hex.slice(1), 16);
        var r = Math.round(((n >> 16) & 255) * f), g = Math.round(((n >> 8) & 255) * f), b = Math.round((n & 255) * f);
        return "rgb(" + r + "," + g + "," + b + ")";
    }

    function nf(v, d) {
        return Number(v).toLocaleString(document.documentElement.lang || "fr",
            {minimumFractionDigits: d, maximumFractionDigits: d});
    }

    window.Camembert3D = function (canvas, legende, opt) {
        opt = opt || {};
        var couleurs = opt.couleurs || COULEURS, unite = opt.unite || "", dec = opt.decimales == null ? 2 : opt.decimales;
        var ctx = canvas.getContext("2d"), parts = [], survol = -1, total = 0;
        var bulle = document.createElement("div");
        bulle.style.cssText = "position:absolute;pointer-events:none;background:rgba(17,24,39,.9);color:#fff;" +
            "padding:4px 8px;border-radius:6px;font-size:12px;display:none;white-space:nowrap;z-index:10";
        canvas.parentElement.style.position = "relative";
        canvas.parentElement.appendChild(bulle);

        function geometrie() {
            var dpr = window.devicePixelRatio || 1, w = canvas.clientWidth, h = canvas.clientHeight;
            if (canvas.width !== w * dpr || canvas.height !== h * dpr) {
                canvas.width = w * dpr; canvas.height = h * dpr;
            }
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            var epaisseur = Math.max(12, h * 0.12);
            var rx = Math.min(w * 0.45, (h - epaisseur) * 0.95), ry = rx * 0.5;
            return {w: w, h: h, cx: w / 2, cy: (h - epaisseur) / 2 + 4, rx: rx, ry: ry, ep: epaisseur};
        }

        function dessiner() {
            var g = geometrie();
            ctx.clearRect(0, 0, g.w, g.h);
            if (!total) {
                ctx.fillStyle = "#6b7280"; ctx.font = "14px sans-serif"; ctx.textAlign = "center";
                ctx.fillText(opt.vide || "—", g.cx, g.h / 2);
                return;
            }
            var dec_ = function (p) { return p.i === survol ? 8 : 0; };
            // 1) parois (de l'arrière vers l'avant : uniquement la moitié avant est visible)
            parts.slice().sort(function (a, b) {
                return Math.sin((b.a0 + b.a1) / 2) < Math.sin((a.a0 + a.a1) / 2) ? 1 : -1;
            }).forEach(function (p) {
                var dx = Math.cos((p.a0 + p.a1) / 2) * dec_(p), dy = Math.sin((p.a0 + p.a1) / 2) * dec_(p) * 0.5;
                var a0 = Math.max(p.a0, 0), a1 = Math.min(p.a1, Math.PI);
                // côté face avant (angles entre 0 et π, en bas de l'ellipse)
                [[p.a0, p.a1]].forEach(function () {
                    var segs = [];
                    if (p.a1 > 0 && p.a0 < Math.PI) segs.push([a0, a1]);
                    if (p.a1 > 2 * Math.PI) segs.push([Math.max(p.a0, 2 * Math.PI), Math.min(p.a1, 3 * Math.PI)]);
                    segs.forEach(function (s) {
                        ctx.beginPath();
                        ctx.ellipse(g.cx + dx, g.cy + dy, g.rx, g.ry, 0, s[0], s[1], false);
                        ctx.lineTo(g.cx + dx + g.rx * Math.cos(s[1]), g.cy + dy + g.ry * Math.sin(s[1]) + g.ep);
                        ctx.ellipse(g.cx + dx, g.cy + dy + g.ep, g.rx, g.ry, 0, s[1], s[0], true);
                        ctx.closePath();
                        ctx.fillStyle = assombrir(p.c, 0.7); ctx.fill();
                    });
                });
            });
            // 2) dessus
            parts.forEach(function (p) {
                var dx = Math.cos((p.a0 + p.a1) / 2) * dec_(p), dy = Math.sin((p.a0 + p.a1) / 2) * dec_(p) * 0.5;
                ctx.beginPath();
                ctx.moveTo(g.cx + dx, g.cy + dy);
                ctx.ellipse(g.cx + dx, g.cy + dy, g.rx, g.ry, 0, p.a0, p.a1, false);
                ctx.closePath();
                ctx.fillStyle = p.c; ctx.fill();
                ctx.strokeStyle = "rgba(255,255,255,.8)"; ctx.lineWidth = 1; ctx.stroke();
                // pourcentage sur les parts assez grandes
                var pct = p.v / total;
                if (pct >= 0.05) {
                    var am = (p.a0 + p.a1) / 2;
                    ctx.fillStyle = "#fff"; ctx.font = "bold 11px sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
                    ctx.fillText(Math.round(pct * 100) + " %", g.cx + dx + Math.cos(am) * g.rx * 0.62, g.cy + dy + Math.sin(am) * g.ry * 0.62);
                }
            });
        }

        function legendeHtml(labels) {
            if (!legende) return;
            legende.innerHTML = "";
            parts.forEach(function (p) {
                var li = document.createElement("div");
                li.style.cssText = "display:flex;align-items:center;gap:6px;font-size:12px;cursor:default";
                li.innerHTML = '<span style="width:12px;height:12px;border-radius:3px;background:' + p.c + ';flex-shrink:0"></span>' +
                    "<span>" + p.l + " : <strong>" + nf(p.v, dec) + unite + "</strong> (" + nf(p.v * 100 / total, 1) + " %)</span>";
                li.addEventListener("mouseenter", function () { survol = p.i; dessiner(); });
                li.addEventListener("mouseleave", function () { survol = -1; dessiner(); });
                legende.appendChild(li);
            });
        }

        function maj(labels, valeurs) {
            parts = []; total = 0;
            (valeurs || []).forEach(function (v) { total += Math.max(0, Number(v) || 0); });
            var a = -Math.PI / 2;
            (labels || []).forEach(function (l, i) {
                var v = Math.max(0, Number(valeurs[i]) || 0);
                if (!v || !total) return;
                var da = v / total * 2 * Math.PI;
                parts.push({i: i, l: l, v: v, a0: a, a1: a + da, c: couleurs[i % couleurs.length]});
                a += da;
            });
            // angles ramenés dans [0, 2π[ pour le calcul des parois visibles
            parts.forEach(function (p) {
                while (p.a0 < 0) { p.a0 += 2 * Math.PI; p.a1 += 2 * Math.PI; }
            });
            legendeHtml(labels);
            dessiner();
        }

        canvas.addEventListener("mousemove", function (e) {
            var g = geometrie(), r = canvas.getBoundingClientRect();
            var x = (e.clientX - r.left - g.cx) / g.rx, y = (e.clientY - r.top - g.cy) / g.ry;
            var trouve = -1;
            if (x * x + y * y <= 1) {
                var ang = Math.atan2(y, x); if (ang < 0) ang += 2 * Math.PI;
                parts.forEach(function (p) {
                    var t = ang; while (t < p.a0) t += 2 * Math.PI;
                    if (t < p.a1) trouve = p.i;
                });
            }
            if (trouve !== survol) { survol = trouve; dessiner(); }
            var p = parts.filter(function (q) { return q.i === trouve; })[0];
            if (p) {
                bulle.textContent = p.l + " : " + nf(p.v, dec) + unite + " (" + nf(p.v * 100 / total, 1) + " %)";
                bulle.style.left = (e.clientX - r.left + 12) + "px"; bulle.style.top = (e.clientY - r.top + 12) + "px";
                bulle.style.display = "block";
            } else { bulle.style.display = "none"; }
        });
        canvas.addEventListener("mouseleave", function () { survol = -1; bulle.style.display = "none"; dessiner(); });
        window.addEventListener("resize", dessiner);

        maj(opt.labels, opt.valeurs);
        return {maj: maj};
    };
})();

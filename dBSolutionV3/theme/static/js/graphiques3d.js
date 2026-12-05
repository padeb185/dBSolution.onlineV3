/*
 * Graphiques 3D en SVG, sans dépendance (même principe que camembert3d.js).
 *
 *   Graphiques3D.barres(element, {
 *       labels: ["Janv.", ...],
 *       series: [{nom: "HTVA", valeurs: [1200, null, ...], couleur: "#2563eb", clairs: [false, true, ...]}],
 *       infos: [["12 ventes"], ...]              // lignes ajoutées à l'info-bulle (facultatif)
 *   }, {format: v => ..., vide: "Aucune vente", hauteur: 300, titre: "...", inclinees: true});
 *       → barres groupées en relief (projection oblique), axe gradué, info-bulle, légende.
 *
 *   Graphiques3D.matrice(element, {
 *       lignes: ["2024", "2025"], colonnes: ["Janv.", ...], valeurs: [[...], [...]]
 *   }, {format: v => ..., vide: "...", hauteur: 380});
 *       → histogramme 3D lignes × colonnes (ex. années × mois), orientable : glisser horizontalement
 *         ou boutons ⟲ ⟳ ; l'angle est conservé quand on redessine (changement HTVA / nombre).
 */
(function () {
    "use strict";
    var NS = "http://www.w3.org/2000/svg";
    var COULEURS = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16", "#64748b", "#ea580c"];

    function el(nom, attrs) {
        var e = document.createElementNS(NS, nom);
        for (var k in attrs) { e.setAttribute(k, attrs[k]); }
        return e;
    }
    function rgb(hex) {
        var n = parseInt(hex.slice(1), 16);
        return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
    }
    function teinte(hex, f, clair) {
        var c = rgb(hex).map(function (v) {
            v = v * f;
            if (clair) { v = v + (255 - v) * 0.6; }
            return Math.max(0, Math.min(255, Math.round(v)));
        });
        return "rgb(" + c.join(",") + ")";
    }
    function pts(liste) {
        return liste.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ");
    }
    function echapper(t) {
        return String(t).replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; });
    }
    // Pas « rond » de l'axe : 1, 2, 2,5 ou 5 × 10^n
    function pasRond(max, n) {
        if (max <= 0) { return 1; }
        var brut = max / n, p = Math.pow(10, Math.floor(Math.log10(brut))), r = brut / p;
        return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 2.5 ? 2.5 : r <= 5 ? 5 : 10) * p;
    }
    function formatDefaut(locale) {
        return function (v) { return Number(v).toLocaleString(locale, {maximumFractionDigits: 2}); };
    }
    function bulle(conteneur) {
        var b = document.createElement("div");
        b.style.cssText = "position:absolute;pointer-events:none;background:#111827;color:#fff;font-size:12px;" +
            "padding:6px 9px;border-radius:6px;white-space:nowrap;display:none;z-index:20;box-shadow:0 2px 6px rgba(0,0,0,.25)";
        conteneur.appendChild(b);
        return {
            montrer: function (ev, html) {
                var r = conteneur.getBoundingClientRect();
                b.innerHTML = html;
                b.style.display = "block";
                var x = ev.clientX - r.left + 12;
                if (x + b.offsetWidth > r.width) { x = ev.clientX - r.left - b.offsetWidth - 12; }
                b.style.left = Math.max(0, x) + "px";
                b.style.top = (ev.clientY - r.top + 12) + "px";
            },
            cacher: function () { b.style.display = "none"; }
        };
    }
    function survol(elements, info, html) {
        elements.forEach(function (e) {
            e.style.cursor = "pointer";
            e.addEventListener("mousemove", function (ev) {
                info.montrer(ev, html);
                elements.forEach(function (x) { x.style.filter = "brightness(1.15)"; });
            });
            e.addEventListener("mouseleave", function () {
                info.cacher();
                elements.forEach(function (x) { x.style.filter = ""; });
            });
        });
    }
    function messageVide(conteneur, texte) {
        conteneur.innerHTML = '<p class="text-gray-500 text-sm py-8 text-center">' + echapper(texte || "—") + "</p>";
    }

    // ------------------------------------------------------------------
    // Barres groupées en relief
    // ------------------------------------------------------------------
    function barres(conteneur, donnees, options) {
        options = options || {};
        var locale = options.locale || document.documentElement.lang || "fr-BE";
        var fmt = options.format || formatDefaut(locale);
        var labels = donnees.labels || [], series = (donnees.series || []).filter(function (s) { return s && s.valeurs; });
        conteneur.innerHTML = "";
        var max = 0, aucune = true;
        series.forEach(function (s) {
            s.valeurs.forEach(function (v) {
                if (v !== null && v !== undefined) { max = Math.max(max, Number(v) || 0); if (Number(v)) { aucune = false; } }
            });
        });
        if (!labels.length || aucune) { messageVide(conteneur, options.vide); return; }

        var W = 760, H = options.hauteur || 300;
        var n = labels.length, ns = series.length;
        var incline = options.inclinees || n > 12;
        var gauche = 78, droite = 30, haut = 28, bas = incline ? 62 : 34;
        var prof = Math.min(18, (W - gauche - droite) / n * 0.32);      // profondeur du relief
        var dx = prof * 0.87, dy = prof * 0.5;
        var largeurGroupe = (W - gauche - droite - dx) / n;
        var lb = Math.min(46, largeurGroupe * 0.72 / ns);               // largeur d'une barre
        var y0 = H - bas, hUtile = H - bas - haut - dy;
        var pas = pasRond(max, 4), sommet = Math.ceil(max / pas) * pas || pas;
        var Y = function (v) { return y0 - (Math.max(0, v) / sommet) * hUtile; };

        var svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": options.titre || ""});
        svg.style.overflow = "visible";
        svg.style.maxHeight = H + "px";

        // fond : plan arrière + sol + graduations
        var fond = el("g", {});
        var xg = gauche, xd = W - droite - dx;
        fond.appendChild(el("polygon", {points: pts([[xg, y0], [xd, y0], [xd + dx, y0 - dy], [xg + dx, y0 - dy]]),
                                        fill: "#f1f5f9", stroke: "#cbd5e1", "stroke-width": 0.8}));
        fond.appendChild(el("polygon", {points: pts([[xg, y0], [xg + dx, y0 - dy], [xg + dx, haut], [xg, haut + dy]]),
                                        fill: "#f8fafc", stroke: "#cbd5e1", "stroke-width": 0.8}));
        for (var v = 0; v <= sommet + 1e-9; v += pas) {
            var yy = Y(v);
            fond.appendChild(el("polyline", {points: pts([[xg, yy], [xg + dx, yy - dy], [xd + dx, yy - dy]]),
                                             fill: "none", stroke: v ? "#e2e8f0" : "#94a3b8", "stroke-width": 0.8}));
            var t = el("text", {x: xg - 6, y: yy + 4, "text-anchor": "end", "font-size": 11, fill: "#64748b"});
            t.textContent = fmt(v);
            fond.appendChild(t);
        }
        svg.appendChild(fond);

        var info = bulle(conteneur);
        var gBarres = el("g", {}), gTextes = el("g", {"pointer-events": "none"});
        labels.forEach(function (label, i) {
            var x0 = gauche + i * largeurGroupe + (largeurGroupe - lb * ns) / 2;
            series.forEach(function (s, j) {
                var brut = s.valeurs[i];
                if (brut === null || brut === undefined) { return; }
                var val = Number(brut) || 0;
                if (val <= 0) { return; }                            // pas de tuile plate pour 0
                var couleur = s.couleur || COULEURS[j % COULEURS.length];
                var clair = s.clairs ? !!s.clairs[i] : false;
                var x = x0 + j * lb, yt = Y(val), w = lb * 0.86;
                var face = el("polygon", {points: pts([[x, y0], [x + w, y0], [x + w, yt], [x, yt]]),
                                          fill: teinte(couleur, 1, clair)});
                var cote = el("polygon", {points: pts([[x + w, y0], [x + w + dx, y0 - dy], [x + w + dx, yt - dy], [x + w, yt]]),
                                          fill: teinte(couleur, 0.68, clair)});
                var dessus = el("polygon", {points: pts([[x, yt], [x + w, yt], [x + w + dx, yt - dy], [x + dx, yt - dy]]),
                                            fill: teinte(couleur, 1.18, clair)});
                gBarres.appendChild(cote);
                gBarres.appendChild(face);
                gBarres.appendChild(dessus);
                var html = "<b>" + echapper(label) + "</b><br>" + echapper(s.nom || "") + (s.nom ? " : " : "") + echapper(fmt(val));
                (donnees.infos && donnees.infos[i] || []).forEach(function (l) { html += "<br>" + echapper(l); });
                survol([face, cote, dessus], info, html);
            });
            var lx = gauche + (i + 0.5) * largeurGroupe;
            var txt = el("text", {x: lx, y: y0 + 16, "text-anchor": incline ? "end" : "middle", "font-size": 11, fill: "#334155"});
            if (incline) { txt.setAttribute("transform", "rotate(-38 " + lx + " " + (y0 + 16) + ")"); }
            txt.textContent = label;
            gTextes.appendChild(txt);
        });
        svg.appendChild(gBarres);
        svg.appendChild(gTextes);

        conteneur.style.position = "relative";
        if (ns > 1 || options.legende) {
            var leg = document.createElement("div");
            leg.className = "flex flex-wrap gap-4 text-xs text-gray-600 mb-1";
            series.forEach(function (s, j) {
                leg.insertAdjacentHTML("beforeend", '<span class="inline-flex items-center gap-1"><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:' +
                    (s.couleur || COULEURS[j % COULEURS.length]) + '"></span>' + echapper(s.nom || "") + "</span>");
            });
            conteneur.appendChild(leg);
        }
        conteneur.appendChild(svg);
    }

    // ------------------------------------------------------------------
    // Histogramme 3D lignes × colonnes, orientable
    // ------------------------------------------------------------------
    function matrice(conteneur, donnees, options) {
        options = options || {};
        var locale = options.locale || document.documentElement.lang || "fr-BE";
        var fmt = options.format || formatDefaut(locale);
        var lignes = donnees.lignes || [], colonnes = donnees.colonnes || [], valeurs = donnees.valeurs || [];
        var max = 0;
        valeurs.forEach(function (r) { (r || []).forEach(function (v) { max = Math.max(max, Number(v) || 0); }); });
        if (!lignes.length || !colonnes.length || !max) {
            delete conteneur._matrice3d;
            messageVide(conteneur, options.vide);
            return;
        }
        // l'angle est conservé entre deux dessins (bascule HTVA / nombre)
        var angle = (conteneur._matrice3d && conteneur._matrice3d.angle !== undefined) ? conteneur._matrice3d.angle : -0.62;
        conteneur.innerHTML = "";
        conteneur.style.position = "relative";
        conteneur._matrice3d = {angle: angle};

        var W = 760, H = options.hauteur || 380;
        var C = colonnes.length, R = lignes.length;
        var rayon = Math.sqrt(Math.pow(C / 2 + 1.2, 2) + Math.pow(R / 2 + 1.2, 2));
        var s = (Math.min(W, H * 2.1) * 0.56) / rayon;                // unité de grille à l'écran
        var inclinaison = 0.52;                                        // ≈ 31° de plongée
        var sinP = Math.sin(inclinaison), cosP = Math.cos(inclinaison);
        var hMax = H * 0.5;
        var cx = W / 2, cy = H * 0.6;
        var taille = 0.72;                                             // emprise d'une barre dans sa case

        var svg = el("svg", {viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": options.titre || ""});
        svg.style.maxHeight = H + "px";
        svg.style.touchAction = "pan-y";
        svg.style.cursor = "grab";
        svg.style.userSelect = "none";
        var info = bulle(conteneur);
        var palette = options.couleurs || COULEURS;

        function projeter(x, z, y, a) {
            var xr = x * Math.cos(a) - z * Math.sin(a), zr = x * Math.sin(a) + z * Math.cos(a);
            return [cx + xr * s, cy + zr * s * sinP - (y / max) * hMax * cosP, zr];
        }

        function dessiner() {
            var a = conteneur._matrice3d.angle;
            while (svg.firstChild) { svg.removeChild(svg.firstChild); }
            var ca = Math.cos(a), sa = Math.sin(a);
            var xMin = -C / 2, xMax = C / 2, zMin = -R / 2, zMax = R / 2;

            // sol
            var sol = [projeter(xMin, zMin, 0, a), projeter(xMax, zMin, 0, a), projeter(xMax, zMax, 0, a), projeter(xMin, zMax, 0, a)];
            svg.appendChild(el("polygon", {points: pts(sol), fill: "#f1f5f9", stroke: "#cbd5e1", "stroke-width": 1}));
            var grille = el("g", {stroke: "#e2e8f0", "stroke-width": 0.8});
            for (var c = 1; c < C; c++) {
                var p1 = projeter(xMin + c, zMin, 0, a), p2 = projeter(xMin + c, zMax, 0, a);
                grille.appendChild(el("line", {x1: p1[0], y1: p1[1], x2: p2[0], y2: p2[1]}));
            }
            for (var r = 1; r < R; r++) {
                var q1 = projeter(xMin, zMin + r, 0, a), q2 = projeter(xMax, zMin + r, 0, a);
                grille.appendChild(el("line", {x1: q1[0], y1: q1[1], x2: q2[0], y2: q2[1]}));
            }
            svg.appendChild(grille);

            // étiquettes le long des bords tournés vers l'observateur
            var gTextes = el("g", {"pointer-events": "none", "font-size": 11, fill: "#334155"});
            var zBord = ca > 0 ? zMax + 0.55 : zMin - 0.55;
            colonnes.forEach(function (lab, i) {
                var p = projeter(xMin + i + 0.5, zBord, 0, a);
                var t = el("text", {x: p[0], y: p[1] + 4, "text-anchor": "middle"});
                t.textContent = lab;
                gTextes.appendChild(t);
            });
            var xBord = sa > 0 ? xMax + 0.7 : xMin - 0.7;
            lignes.forEach(function (lab, j) {
                var p = projeter(xBord, zMin + j + 0.5, 0, a);
                var t = el("text", {x: p[0], y: p[1] + 4, "text-anchor": "middle", "font-weight": 700,
                                    fill: palette[j % palette.length]});
                t.textContent = lab;
                gTextes.appendChild(t);
            });

            // barres : de la plus éloignée à la plus proche (algorithme du peintre)
            var boites = [];
            lignes.forEach(function (lab, j) {
                colonnes.forEach(function (col, i) {
                    var v = Number((valeurs[j] || [])[i]) || 0;
                    if (v <= 0) { return; }
                    var x = xMin + i + 0.5, z = zMin + j + 0.5;
                    boites.push({i: i, j: j, v: v, x: x, z: z, prof: x * sa + z * ca});
                });
            });
            boites.sort(function (b1, b2) { return b1.prof - b2.prof; });
            var demi = taille / 2;
            boites.forEach(function (b) {
                var couleur = palette[b.j % palette.length];
                var x0 = b.x - demi, x1 = b.x + demi, z0 = b.z - demi, z1 = b.z + demi;
                var P = function (x, z, y) { return projeter(x, z, y, a); };
                var faces = [];
                // faces latérales visibles : normale tournée vers l'observateur
                if (sa > 0) { faces.push([[P(x1, z0, 0), P(x1, z1, 0), P(x1, z1, b.v), P(x1, z0, b.v)], 0.62]); }
                else { faces.push([[P(x0, z0, 0), P(x0, z1, 0), P(x0, z1, b.v), P(x0, z0, b.v)], 0.62]); }
                if (ca > 0) { faces.push([[P(x0, z1, 0), P(x1, z1, 0), P(x1, z1, b.v), P(x0, z1, b.v)], 0.82]); }
                else { faces.push([[P(x0, z0, 0), P(x1, z0, 0), P(x1, z0, b.v), P(x0, z0, b.v)], 0.82]); }
                faces.push([[P(x0, z0, b.v), P(x1, z0, b.v), P(x1, z1, b.v), P(x0, z1, b.v)], 1.15]);
                var elems = faces.map(function (f) {
                    var poly = el("polygon", {points: pts(f[0]), fill: teinte(couleur, f[1]), stroke: teinte(couleur, 0.55),
                                              "stroke-width": 0.4, "stroke-linejoin": "round"});
                    svg.appendChild(poly);
                    return poly;
                });
                survol(elems, info, "<b>" + echapper(colonnes[b.i]) + " " + echapper(lignes[b.j]) + "</b><br>" + echapper(fmt(b.v)));
            });
            svg.appendChild(gTextes);

            var tMax = el("text", {x: 8, y: 16, "font-size": 11, fill: "#64748b", "pointer-events": "none"});
            tMax.textContent = (options.libelleMax || "Max") + " : " + fmt(max);
            svg.appendChild(tMax);
        }

        // rotation : glisser horizontalement (souris, doigt) ou boutons
        var depart = null, enAttente = false;
        function planifier() {
            if (enAttente) { return; }
            enAttente = true;
            requestAnimationFrame(function () { enAttente = false; dessiner(); });
        }
        svg.addEventListener("pointerdown", function (ev) {
            depart = {x: ev.clientX, angle: conteneur._matrice3d.angle};
            svg.style.cursor = "grabbing";
            info.cacher();
            try { svg.setPointerCapture(ev.pointerId); } catch (e) { /* navigateur ancien */ }
        });
        svg.addEventListener("pointermove", function (ev) {
            if (!depart) { return; }
            conteneur._matrice3d.angle = depart.angle + (ev.clientX - depart.x) / 160;
            planifier();
        });
        function fin() { depart = null; svg.style.cursor = "grab"; }
        svg.addEventListener("pointerup", fin);
        svg.addEventListener("pointercancel", fin);

        var barre = document.createElement("div");
        barre.className = "flex items-center gap-2 mb-2 text-sm";
        var aide = options.aideRotation || "Glissez pour faire pivoter";
        barre.innerHTML = '<button type="button" data-r="-1" class="px-2 py-1 rounded bg-gray-200 hover:bg-gray-300" aria-label="⟲">⟲</button>' +
            '<button type="button" data-r="1" class="px-2 py-1 rounded bg-gray-200 hover:bg-gray-300" aria-label="⟳">⟳</button>' +
            '<span class="text-gray-500">' + echapper(aide) + "</span>";
        barre.querySelectorAll("button").forEach(function (b) {
            b.addEventListener("click", function () {
                conteneur._matrice3d.angle += Number(b.dataset.r) * Math.PI / 8;
                dessiner();
            });
        });
        conteneur.appendChild(barre);
        conteneur.appendChild(svg);
        dessiner();
    }

    window.Graphiques3D = {barres: barres, matrice: matrice};
})();

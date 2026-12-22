/* ==========================================================================
   CONTROLADOR PRINCIPAL — EL AMIGO INSERVIBLE v3.0
   - Caras delanteras: Fondo Blanco (#FFFFFF) + Dibujo y Marco Azul FB2 (#0066CC) + Texto Negro (#141414)
   - Contraportada: Gigante «RE-GA-LO-IN-SER-VI-BLE» en Naranja YR68 (#F37021) a toda carta
   - Manual Ilustrado de LAS REGLAS en A4 (2 páginas = 1 hoja doble cara)
   ========================================================================== */
(function () {
  const STORAGE_KEY = "amigo_inservible_minimal_v6";

  let appState = null;
  let filterOrigin = "all";
  let searchQuery = "";
  let artDisplayMode = "full"; // 'full' | 'trace' | 'blank'
  let titleFontMode = "rubik"; // 'rubik' | 'marker'
  let printDuplexMode = "alternating";
  let editingCardId = null;

  function cloneDefaultData() {
    return JSON.parse(JSON.stringify(window.AMIGO_INSERVIBLE_DATA));
  }

  function loadState() {
    const base = cloneDefaultData();
    try {
      const savedRaw = localStorage.getItem(STORAGE_KEY);
      if (savedRaw) {
        const saved = JSON.parse(savedRaw);
        if (saved && Array.isArray(saved.cards) && saved.cards.length >= 35) {
          base.cards = saved.cards;
          if (saved.back) base.game.back = Object.assign(base.game.back, saved.back);
          if (saved.poop_threshold_players) base.game.poop_threshold_players = saved.poop_threshold_players;
          if (saved.titleFontMode) titleFontMode = saved.titleFontMode;
        }
      }
    } catch (err) {
      console.warn("Usando datos base:", err);
    }
    if (!Array.isArray(base.game.back.lines) || base.game.back.lines.length < 4) {
      base.game.back.lines = ["RE-GA-", "LO-IN-", "SER-VI-", "BLE"];
    }
    appState = base;
    applyFontMode();
  }

  function applyFontMode() {
    document.body.classList.toggle("font-marker", titleFontMode === "marker");
    const sel = document.getElementById("font-style-select");
    if (sel) sel.value = titleFontMode;
  }

  function persistState() {
    try {
      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({
          cards: appState.cards,
          back: appState.game.back,
          poop_threshold_players: appState.game.poop_threshold_players,
          titleFontMode,
        })
      );
    } catch (err) {
      console.warn("Aviso localStorage:", err);
    }
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function formatRuleLeadBold(ruleText, isBlank) {
    const clean = escapeHtml(ruleText || "");
    if (isBlank) return clean;
    const words = clean.split(" ");
    if (words.length <= 3) return `<b>${clean}</b>`;
    const cut = Math.min(4, Math.ceil(words.length * 0.28));
    return `<b>${words.slice(0, cut).join(" ")}</b> ${words.slice(cut).join(" ")}`;
  }

  /* ---------- MARCO DIBUJADO A MANO ESTILO OK TAROT EN AZUL FB2 ---------- */
  function buildTarotBlueFrameSVG() {
    return `<svg class="card-tarot-frame-svg" viewBox="0 0 630 880" xmlns="http://www.w3.org/2000/svg" fill="none">
      <path d="M 30 32 C 185 28, 445 33, 600 31 C 603 260, 598 615, 601 849 C 440 852, 190 847, 31 850 C 28 610, 33 255, 30 32 Z"
            stroke="#0066CC" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>`;
  }

  /* ---------- CARA DELANTERA (SOLO AZUL FB2 + TEXTO EN NEGRO SOBRE BLANCO) ---------- */
  function buildCardFrontHTML(card, options) {
    const opts = options || {};
    const titleStr = (card.title || "").trim();
    const titleLen = titleStr.length;
    const maxWordLen = Math.max(...titleStr.split(/\s+/).map((w) => w.length));
    const titleSizeClass =
      maxWordLen >= 13
        ? "single-long-word"
        : titleLen <= 13
        ? "short-title"
        : titleLen >= 19
        ? "long-title"
        : "";
    const isDenseRule = (card.rule || "").length > 102;
    const baseOpacity = typeof card.baseOpacity === "number" ? card.baseOpacity / 100 : 1;
    const showPoop = typeof opts.forcePoop === "boolean" ? opts.forcePoop : Boolean(card.poop_plus);
    const threshold = appState.game.poop_threshold_players || 8;

    const modeClass =
      artDisplayMode === "trace"
        ? "art-mode-trace"
        : artDisplayMode === "blank"
        ? "art-mode-blank"
        : "";

    return `
      <div class="game-card ${modeClass}">
        ${buildTarotBlueFrameSVG()}
        <div class="game-card-inner">
          <div class="card-header-minimal">
            <h3 class="card-title ${titleSizeClass}">${escapeHtml(card.title)}</h3>
            ${card.is_instant ? `<span class="card-instant-tag">⚡ EN CUALQUIER MOMENTO</span>` : ""}
          </div>

          <div class="card-art-box">
            <img class="card-art-base" src="${escapeHtml(card.artwork)}" alt="${escapeHtml(card.title)}" style="opacity:${baseOpacity}"/>
            ${
              card.overlayDataUrl
                ? `<img class="card-art-overlay" src="${card.overlayDataUrl}" alt="Dibujo a mano"/>`
                : ""
            }
          </div>

          <div class="card-rule-box">
            <p class="card-rule-text ${isDenseRule ? "dense-rule" : ""} ${card.is_blank_template ? "blank-lines" : ""}">${formatRuleLeadBold(card.rule, card.is_blank_template)}</p>
            ${
              showPoop
                ? `<div class="card-corner-row"><span class="poop-corner-badge" title="Incluir en partidas de ${threshold}+ jugadores"><img src="iconos/caca.svg" alt="Caca"/><span>${threshold}+</span></span></div>`
                : ""
            }
          </div>
        </div>
      </div>
    `;
  }

  /* ---------- CONTRAPORTADA GIGANTE: «RE-GA-LO-IN-SER-VI-BLE» EN NARANJA YR68 ---------- */
  function buildCardBackHTML() {
    const b = appState.game.back || {};
    const lines = Array.isArray(b.lines) && b.lines.length >= 4 ? b.lines : ["RE-GA-", "LO-IN-", "SER-VI-", "BLE"];
    const inverted = b.style === "giant_white_on_orange";
    const fg = inverted ? "#FFFFFF" : "#F37021";
    const innerFill = inverted ? "#F37021" : "#FFFFFF";

    // Calibración exacta por longitud para llenar toda la carta (504 x 760 unidades de 630 x 880)
    function rowFontSize(txt, isLast) {
      const len = Math.max(1, (txt || "").length);
      if (isLast && len <= 4) return 226;
      if (len <= 4) return 195;
      if (len <= 6) return 166;
      if (len === 7) return 152;
      return Math.max(96, Math.round(1040 / len));
    }

    const ys = [208, 392, 574, 796];
    const svgRows = [0, 1, 2, 3]
      .map((i) => {
        const raw = (lines[i] || "").trim();
        if (!raw) return "";
        const fs = rowFontSize(raw, i === 3);
        return `<text x="315" y="${ys[i]}" text-anchor="middle" textLength="496" lengthAdjust="spacingAndGlyphs"
          font-family="Rubik, Arial Black, sans-serif" font-weight="900" font-size="${fs}" fill="${fg}">${escapeHtml(raw)}</text>`;
      })
      .join("");

    return `
      <div class="card-back">
        <svg class="card-back-svg" viewBox="0 0 630 880" xmlns="http://www.w3.org/2000/svg">
          <rect width="630" height="880" fill="#FFFFFF"/>
          <path d="M 38 40 C 190 36, 440 41, 592 39 C 595 265, 590 615, 593 841 C 435 844, 195 839, 39 842 C 36 605, 41 260, 38 40 Z"
                fill="${innerFill}" stroke="#F37021" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
          ${svgRows}
        </svg>
      </div>
    `;
  }

  /* ---------- EXPANSIÓN DEL MAZO ---------- */
  function getExpandedDeck() {
    const expanded = [];
    appState.cards.forEach((c) => {
      const total = Math.max(0, Number(c.copies) || 0);
      const extraPoop = Number(c.poop_extra_copies) || 0;
      for (let i = 0; i < total; i++) {
        const copyHasPoop = Boolean(c.poop_plus) || (extraPoop > 0 && i >= total - extraPoop);
        expanded.push({ card: c, forcePoop: copyHasPoop });
      }
    });
    return expanded;
  }

  /* ---------- GALERÍA ---------- */
  function renderGallery() {
    const gallery = document.getElementById("cards-gallery");
    const expanded = getExpandedDeck();
    const totalDeck = expanded.length;
    const poopCount = expanded.filter((x) => x.forcePoop).length;
    const baseCount = totalDeck - poopCount;
    const totalSheets = Math.ceil(totalDeck / 9);
    const threshold = appState.game.poop_threshold_players || 8;

    document.getElementById("deck-summary-pill").innerHTML =
      `🃏 <b>${totalDeck} cartas totales</b> (${totalSheets} hojas A4 × 9 cartas) · ` +
      `<b>${baseCount}</b> mazo base + <b>${poopCount}</b> con icono 💩 en esquina (para <b>${threshold}+ jugadores</b>)`;

    const filtered = appState.cards.filter((c) => {
      if (filterOrigin === "instant" && !c.is_instant) return false;
      else if (filterOrigin === "poop" && !c.poop_plus && !c.poop_extra_copies) return false;
      else if (filterOrigin === "blank" && !c.is_blank_template) return false;
      else if (!["all", "instant", "poop", "blank"].includes(filterOrigin) && c.origin !== filterOrigin) return false;

      if (searchQuery) {
        const q = searchQuery.toLowerCase();
        const hay = (c.title + " " + c.rule + " " + (c.subtitle || "")).toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    gallery.innerHTML = filtered
      .map(
        (c) => `
      <div class="card-wrapper">
        ${buildCardFrontHTML(c)}
        <div class="card-actions-bar">
          <button type="button" class="btn btn-sm btn-blue" data-draw-card="${c.id}">✏️ Dibujar</button>
          <button type="button" class="btn btn-sm" data-edit-card="${c.id}">📝 Texto</button>
          <button type="button" class="btn btn-sm" data-toggle-poop="${c.id}" title="Activar/quitar caca en la esquina para +${threshold} jugadores" style="${c.poop_plus ? "background:#141414;color:#fff;" : ""}">💩</button>
          <div style="display:inline-flex;align-items:center;border:2px solid var(--ink);border-radius:8px;background:#fff;">
            <button type="button" style="border:none;background:none;font-weight:900;cursor:pointer;padding:3px 6px;" data-copy-delta="-1" data-copy-id="${c.id}">−</button>
            <span style="font-size:11.5px;font-weight:900;padding:0 3px;">×${c.copies}</span>
            <button type="button" style="border:none;background:none;font-weight:900;cursor:pointer;padding:3px 6px;" data-copy-delta="1" data-copy-id="${c.id}">+</button>
          </div>
        </div>
      </div>
    `
      )
      .join("");

    gallery.querySelectorAll("[data-draw-card]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = appState.cards.find((x) => x.id === btn.dataset.drawCard);
        if (card) window.HandDrawStudio.open(card.id, card.title, card.artwork, card.overlayDataUrl, card.baseOpacity);
      });
    });

    gallery.querySelectorAll("[data-edit-card]").forEach((btn) => {
      btn.addEventListener("click", () => openTextEditor(btn.dataset.editCard));
    });

    gallery.querySelectorAll("[data-toggle-poop]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = appState.cards.find((x) => x.id === btn.dataset.togglePoop);
        if (!card) return;
        card.poop_plus = !card.poop_plus;
        persistState();
        renderGallery();
        renderPrintSheets();
      });
    });

    gallery.querySelectorAll("[data-copy-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = appState.cards.find((x) => x.id === btn.dataset.copyId);
        if (!card) return;
        card.copies = Math.max(0, Math.min(18, (Number(card.copies) || 0) + Number(btn.dataset.copyDelta)));
        persistState();
        renderGallery();
        renderPrintSheets();
      });
    });
  }

  /* ---------- EDITOR DE TEXTO ---------- */
  function openTextEditor(cardId) {
    const card = appState.cards.find((c) => c.id === cardId);
    if (!card) return;
    editingCardId = cardId;
    document.getElementById("ed-title").value = card.title;
    document.getElementById("ed-category").value = card.category;
    document.getElementById("ed-copies").value = card.copies;
    document.getElementById("ed-instant").checked = Boolean(card.is_instant);
    document.getElementById("ed-poop").checked = Boolean(card.poop_plus);
    document.getElementById("ed-rule").value = card.rule;
    document.getElementById("ed-artwork").value = card.artwork;
    updateEditorLivePreview();
    document.getElementById("text-modal").classList.add("open");
  }

  function updateEditorLivePreview() {
    const base = appState.cards.find((c) => c.id === editingCardId) || appState.cards[0];
    const temp = Object.assign({}, base, {
      title: document.getElementById("ed-title").value,
      category: document.getElementById("ed-category").value,
      copies: Number(document.getElementById("ed-copies").value) || 1,
      is_instant: document.getElementById("ed-instant").checked,
      poop_plus: document.getElementById("ed-poop").checked,
      rule: document.getElementById("ed-rule").value,
      artwork: document.getElementById("ed-artwork").value,
    });
    document.getElementById("ed-live-preview").innerHTML = buildCardFrontHTML(temp);
  }

  /* ---------- CONTRAPORTADA ---------- */
  function renderBackDesigner() {
    const b = appState.game.back;
    const lines = b.lines || ["RE-GA-", "LO-IN-", "SER-VI-", "BLE"];
    [0, 1, 2, 3].forEach((i) => {
      const inp = document.getElementById(`back-line-${i}`);
      if (inp) inp.value = lines[i] || "";
    });
    const styleSel = document.getElementById("back-style-select");
    if (styleSel) styleSel.value = b.style || "giant_orange_on_white";
    document.getElementById("back-preview-holder").innerHTML = buildCardBackHTML();
  }

  /* ---------- PLIEGOS A4 A DOBLE CARA (9 CARTAS POR A4) ---------- */
  function buildCropMarksSVG() {
    const xs = [10.5, 73.5, 136.5, 199.5];
    const ys = [16.5, 104.5, 192.5, 280.5];
    const lines = [];
    xs.forEach((x) => {
      lines.push(`<line x1="${x}" y1="10.5" x2="${x}" y2="15.2" stroke="#141414" stroke-width="0.25"/>`);
      lines.push(`<line x1="${x}" y1="281.8" x2="${x}" y2="286.5" stroke="#141414" stroke-width="0.25"/>`);
    });
    ys.forEach((y) => {
      lines.push(`<line x1="4.5" y1="${y}" x2="9.2" y2="${y}" stroke="#141414" stroke-width="0.25"/>`);
      lines.push(`<line x1="200.8" y1="${y}" x2="205.5" y2="${y}" stroke="#141414" stroke-width="0.25"/>`);
    });
    return `<svg class="crop-marks" viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg">${lines.join("")}</svg>
      <div class="reg-target reg-tl"></div><div class="reg-target reg-tr"></div>
      <div class="reg-target reg-bl"></div><div class="reg-target reg-br"></div>`;
  }

  function renderPrintSheets() {
    const container = document.getElementById("print-sheets-container");
    if (!container) return;

    const expanded = getExpandedDeck();
    const totalSheets = Math.max(1, Math.ceil(expanded.length / 9));

    document.getElementById("print-stats-banner").innerHTML =
      `🖨️ <b>${expanded.length} cartas</b> en <b>${totalSheets} hojas A4</b> (9 cartas por A4 · 63 × 88 mm · Caras en Azul FB2 + Negro · Contraportada Gigante en Naranja YR68) · ` +
      (printDuplexMode === "alternating"
        ? `<b>${totalSheets * 2} páginas PDF</b> (Cara + Contraportada alternadas listas para doble cara)`
        : `<b>${totalSheets + 1} páginas PDF</b> (${totalSheets} hojas de caras + 1 hoja de Contraportada Naranja)`);

    const pagesHTML = [];
    const crops = buildCropMarksSVG();

    for (let s = 0; s < totalSheets; s++) {
      const slice = expanded.slice(s * 9, s * 9 + 9);
      const frontCells = [];
      for (let i = 0; i < 9; i++) {
        if (slice[i]) {
          frontCells.push(buildCardFrontHTML(slice[i].card, { forcePoop: slice[i].forcePoop }));
        } else {
          frontCells.push(`<div class="game-card" style="box-shadow:none;border:0.12mm dashed #e4e4e7;"></div>`);
        }
      }

      pagesHTML.push(`
        <section class="a4-sheet">
          <div class="sheet-header-info">
            <span>EL AMIGO INSERVIBLE · HOJA ${s + 1}/${totalSheets} (CARAS · AZUL FB2 + TEXTO NEGRO)</span>
            <span>9 CARTAS POR A4 (63×88mm) · IMPRIMIR AL 100% (TAMAÑO REAL)</span>
          </div>
          ${crops}
          <div class="a4-grid fronts-grid">${frontCells.join("")}</div>
          <div class="sheet-footer-info">
            <span>✂️ Cortar por las marcas de esta cara delantera</span>
            <span>Doble cara: Voltear por el borde largo</span>
          </div>
        </section>
      `);

      if (printDuplexMode === "alternating") {
        pagesHTML.push(buildBackSheetHTML(s + 1, totalSheets, slice, crops));
      }
    }

    if (printDuplexMode === "fronts_plus_one_back") {
      pagesHTML.push(buildBackSheetHTML(1, 1, new Array(9).fill(true), crops));
    }

    container.innerHTML = pagesHTML.join("");
  }

  function buildBackSheetHTML(sheetNum, totalSheets, slice, crops) {
    const mirroredCells = [];
    for (let row = 0; row < 3; row++) {
      for (let col = 0; col < 3; col++) {
        const idx = row * 3 + (2 - col);
        mirroredCells.push(slice[idx] ? buildCardBackHTML() : `<div class="card-back" style="box-shadow:none;border:none;"></div>`);
      }
    }
    return `
      <section class="a4-sheet">
        <div class="sheet-header-info">
          <span>EL AMIGO INSERVIBLE · HOJA ${sheetNum}/${totalSheets} (CONTRAPORTADA NARANJA YR68 ESPEJADA)</span>
          <span>RE-GA-LO-IN-SER-VI-BLE · MARGEN BLANCO DE SEGURIDAD</span>
        </div>
        ${crops}
        <div class="a4-grid backs-grid">${mirroredCells.join("")}</div>
        <div class="sheet-footer-info">
          <span>Contraportada gigante Naranja YR68 (#F37021)</span>
          <span>Fondo blanco perimetral anti-descuadre</span>
        </div>
      </section>
    `;
  }

  function saveCardDrawing(targetId, payload) {
    const card = appState.cards.find((c) => c.id === targetId);
    if (card) {
      card.overlayDataUrl = payload.overlayDataUrl;
      card.baseOpacity = payload.baseOpacity;
    }
    persistState();
    renderGallery();
    renderPrintSheets();
  }

  function triggerPrintCards() {
    document.body.classList.remove("printing-rules");
    renderPrintSheets();
    window.print();
  }

  function triggerPrintRules() {
    document.body.classList.add("printing-rules");
    window.print();
    setTimeout(() => {
      if (!new URLSearchParams(window.location.search).get("printrules")) {
        document.body.classList.remove("printing-rules");
      }
    }, 500);
  }

  function initUI() {
    loadState();

    document.getElementById("poop-threshold-input").value = appState.game.poop_threshold_players || 8;
    document.getElementById("poop-threshold-input").addEventListener("change", (e) => {
      appState.game.poop_threshold_players = Math.max(4, Math.min(20, Number(e.target.value) || 8));
      persistState();
      renderGallery();
      renderPrintSheets();
      if (window.AmigoSandbox) window.AmigoSandbox.refresh();
    });

    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        document.getElementById(btn.dataset.tab).classList.add("active");
        if (btn.dataset.tab === "tab-print") renderPrintSheets();
      });
    });

    document.getElementById("filter-origin").addEventListener("change", (e) => {
      filterOrigin = e.target.value;
      renderGallery();
    });
    document.getElementById("filter-search").addEventListener("input", (e) => {
      searchQuery = e.target.value.trim();
      renderGallery();
    });
    document.getElementById("font-style-select").addEventListener("change", (e) => {
      titleFontMode = e.target.value;
      applyFontMode();
      persistState();
    });
    document.querySelectorAll(".art-mode-select").forEach((sel) => {
      sel.addEventListener("change", (e) => {
        artDisplayMode = e.target.value;
        document.querySelectorAll(".art-mode-select").forEach((s) => { s.value = artDisplayMode; });
        renderGallery();
        renderPrintSheets();
      });
    });

    document.getElementById("btn-add-card").addEventListener("click", () => {
      const nextNum = appState.cards.length + 1;
      const newId = String(nextNum).padStart(2, "0") + "_personalizada_" + Date.now().toString().slice(-4);
      appState.cards.push({
        num: nextNum,
        id: newId,
        title: "NUEVA REGLA #" + nextNum,
        subtitle: "HECHA A MANO",
        category: "naranja",
        origin: "nueva",
        copies: 1,
        poop_plus: false,
        is_instant: false,
        rule: "Escribe aquí la acción de la carta y dibuja encima en Azul FB2.",
        artwork: "ilustraciones/54_carta_en_blanco.svg",
        sim_effect: "steal_target",
      });
      persistState();
      renderGallery();
      renderPrintSheets();
      openTextEditor(newId);
    });

    document.querySelectorAll("[data-deck-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const preset = btn.dataset.deckPreset;
        const defaults = cloneDefaultData().cards;
        appState.cards.forEach((c) => {
          if (preset === "unique54") c.copies = 1;
          else {
            const def = defaults.find((d) => d.id === c.id);
            c.copies = def ? def.copies : 1;
          }
        });
        persistState();
        renderGallery();
        renderPrintSheets();
        if (window.AmigoSandbox) window.AmigoSandbox.refresh();
      });
    });

    document.getElementById("btn-export-json").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(appState, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "amigo_inservible_editable.json";
      a.click();
    });

    document.getElementById("input-import-json").addEventListener("change", (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        try {
          const parsed = JSON.parse(ev.target.result);
          if (parsed && Array.isArray(parsed.cards)) {
            appState.cards = parsed.cards;
            if (parsed.game && parsed.game.back) appState.game.back = parsed.game.back;
            persistState();
            renderGallery();
            renderBackDesigner();
            renderPrintSheets();
          }
        } catch (err) {
          alert("JSON inválido.");
        }
      };
      reader.readAsText(file);
      e.target.value = "";
    });

    document.getElementById("btn-reset-all").addEventListener("click", () => {
      if (!confirm("¿Restaurar las cartas minimalistas en Azul FB2 y la contraportada Naranja YR68?")) return;
      localStorage.removeItem(STORAGE_KEY);
      loadState();
      renderGallery();
      renderBackDesigner();
      renderPrintSheets();
      if (window.AmigoSandbox) window.AmigoSandbox.refresh();
    });

    ["ed-title", "ed-category", "ed-copies", "ed-instant", "ed-poop", "ed-rule", "ed-artwork"].forEach((id) => {
      document.getElementById(id).addEventListener("input", updateEditorLivePreview);
      document.getElementById(id).addEventListener("change", updateEditorLivePreview);
    });

    document.getElementById("btn-ed-save").addEventListener("click", () => {
      const card = appState.cards.find((c) => c.id === editingCardId);
      if (card) {
        card.title = document.getElementById("ed-title").value.trim() || card.title;
        card.category = document.getElementById("ed-category").value;
        card.copies = Math.max(0, Number(document.getElementById("ed-copies").value) || 0);
        card.is_instant = document.getElementById("ed-instant").checked;
        card.poop_plus = document.getElementById("ed-poop").checked;
        card.rule = document.getElementById("ed-rule").value.trim();
        card.artwork = document.getElementById("ed-artwork").value.trim() || card.artwork;
        persistState();
        renderGallery();
        renderPrintSheets();
      }
      document.getElementById("text-modal").classList.remove("open");
    });
    document.getElementById("btn-ed-close").addEventListener("click", () => {
      document.getElementById("text-modal").classList.remove("open");
    });

    [0, 1, 2, 3].forEach((idx) => {
      const inp = document.getElementById(`back-line-${idx}`);
      if (!inp) return;
      inp.addEventListener("input", () => {
        appState.game.back.lines = [0, 1, 2, 3].map((i) => document.getElementById(`back-line-${i}`).value);
        persistState();
        document.getElementById("back-preview-holder").innerHTML = buildCardBackHTML();
        renderPrintSheets();
      });
    });
    document.getElementById("back-style-select").addEventListener("change", (e) => {
      appState.game.back.style = e.target.value;
      persistState();
      document.getElementById("back-preview-holder").innerHTML = buildCardBackHTML();
      renderPrintSheets();
    });

    document.getElementById("print-duplex-mode").addEventListener("change", (e) => {
      printDuplexMode = e.target.value;
      renderPrintSheets();
    });
    document.querySelectorAll(".btn-trigger-print").forEach((btn) => {
      btn.addEventListener("click", triggerPrintCards);
    });
    document.querySelectorAll(".btn-trigger-print-rules").forEach((btn) => {
      btn.addEventListener("click", triggerPrintRules);
    });

    const params = new URLSearchParams(window.location.search);
    if (params.get("font") === "marker") {
      titleFontMode = "marker";
      applyFontMode();
    }
    if (params.get("preset") === "unique54") {
      appState.cards.forEach((c) => { c.copies = 1; });
    }
    if (params.get("duplex") === "singleback") {
      printDuplexMode = "fronts_plus_one_back";
    }
    if (params.get("artmode")) {
      artDisplayMode = params.get("artmode");
    }
    if (params.get("printrules") === "1") {
      document.body.classList.add("printing-rules");
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      document.getElementById("tab-rules").classList.add("active");
    } else if (params.get("printview") === "1") {
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      document.getElementById("tab-print").classList.add("active");
    }

    renderGallery();
    renderBackDesigner();
    renderPrintSheets();
    window.HandDrawStudio.init();
    window.AmigoSandbox.init();
  }

  window.AmigoStudio = {
    getCards: () => appState.cards,
    getCategories: () => appState.categories,
    getPoopThreshold: () => appState.game.poop_threshold_players || 8,
    saveCardDrawing,
  };

  document.addEventListener("DOMContentLoaded", initUI);
})();

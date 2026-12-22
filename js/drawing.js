/* ==========================================================================
   ESTUDIO DE DIBUJO A MANO ENCIMA — REGLA DE LOS 3 COLORES (Negro, YR68, FB2)
   ========================================================================== */
(function () {
  // Los 3 colores oficiales del juego + Blanco corrector
  const PALETTE = [
    { hex: "#0066CC", name: "Azul Copic FB2 (Color principal de cartas)" },
    { hex: "#141414", name: "Negro Clásico (Texto / detalle)" },
    { hex: "#F37021", name: "Naranja Copic YR68 (Contraportada)" },
    { hex: "#FFFFFF", name: "Blanco Puro (Corrector)" },
  ];

  let currentTargetId = null;
  let tool = "pen";
  let strokeColor = "#0066CC";
  let strokeSize = 4;
  let isDrawing = false;
  let points = [];
  let undoStack = [];

  function initDrawingStudio() {
    const modal = document.getElementById("draw-modal");
    const canvas = document.getElementById("hand-canvas");
    if (!modal || !canvas) return;
    const ctx = canvas.getContext("2d");

    const swatchContainer = document.getElementById("draw-swatches");
    swatchContainer.innerHTML = "";
    PALETTE.forEach((item) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "color-swatch" + (item.hex === strokeColor ? " active" : "");
      btn.style.background = item.hex;
      btn.title = item.name;
      btn.addEventListener("click", () => {
        strokeColor = item.hex;
        if (tool === "eraser") setTool("pen");
        swatchContainer.querySelectorAll(".color-swatch").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
      });
      swatchContainer.appendChild(btn);
    });

    document.querySelectorAll("[data-draw-tool]").forEach((btn) => {
      btn.addEventListener("click", () => setTool(btn.dataset.drawTool));
    });

    document.getElementById("draw-size").addEventListener("input", (e) => {
      strokeSize = Number(e.target.value);
      document.getElementById("draw-size-label").textContent = strokeSize + " px";
    });

    document.getElementById("draw-base-opacity").addEventListener("input", (e) => {
      const val = Number(e.target.value);
      document.getElementById("draw-base-opacity-label").textContent = val + "%";
      document.getElementById("draw-base-img").style.opacity = String(val / 100);
    });

    function getPos(e) {
      const rect = canvas.getBoundingClientRect();
      return {
        x: ((e.clientX - rect.left) / rect.width) * canvas.width,
        y: ((e.clientY - rect.top) / rect.height) * canvas.height,
      };
    }

    canvas.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      canvas.setPointerCapture(e.pointerId);
      pushUndo();
      isDrawing = true;
      points = [getPos(e)];
      drawStrokeStep(ctx, true);
    });

    canvas.addEventListener("pointermove", (e) => {
      if (!isDrawing) return;
      e.preventDefault();
      points.push(getPos(e));
      drawStrokeStep(ctx, false);
    });

    function endStroke() {
      isDrawing = false;
      points = [];
    }
    canvas.addEventListener("pointerup", endStroke);
    canvas.addEventListener("pointercancel", endStroke);

    document.getElementById("btn-draw-undo").addEventListener("click", () => {
      if (!undoStack.length) return;
      ctx.putImageData(undoStack.pop(), 0, 0);
    });

    document.getElementById("btn-draw-clear").addEventListener("click", () => {
      pushUndo();
      ctx.clearRect(0, 0, canvas.width, canvas.height);
    });

    document.getElementById("draw-upload-input").addEventListener("change", (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        const img = new Image();
        img.onload = () => {
          pushUndo();
          const scale = Math.min(canvas.width / img.width, canvas.height / img.height);
          const w = img.width * scale;
          const h = img.height * scale;
          ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
      e.target.value = "";
    });

    document.getElementById("btn-clean-paper").addEventListener("click", () => {
      pushUndo();
      cleanPaperBackground(ctx, canvas);
    });

    document.getElementById("btn-draw-download").addEventListener("click", () => {
      exportCombinedDrawing((dataUrl) => {
        const a = document.createElement("a");
        a.href = dataUrl;
        a.download = (currentTargetId === "__BACK__" ? "contracarta" : currentTargetId) + "_dibujo.png";
        a.click();
      });
    });

    document.getElementById("btn-draw-save").addEventListener("click", () => {
      const baseOpacity = Number(document.getElementById("draw-base-opacity").value);
      const overlayDataUrl = isCanvasBlank(canvas) ? null : canvas.toDataURL("image/png");
      window.AmigoStudio.saveCardDrawing(currentTargetId, { overlayDataUrl, baseOpacity });
      closeModal();
    });

    document.getElementById("btn-draw-close").addEventListener("click", closeModal);
  }

  function setTool(newTool) {
    tool = newTool;
    document.querySelectorAll("[data-draw-tool]").forEach((btn) => {
      btn.classList.toggle("btn-black", btn.dataset.drawTool === newTool);
    });
  }

  function drawStrokeStep(ctx, isDot) {
    ctx.save();
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    if (tool === "eraser") {
      ctx.globalCompositeOperation = "destination-out";
      ctx.strokeStyle = "rgba(0,0,0,1)";
      ctx.lineWidth = strokeSize * 2.5;
    } else {
      ctx.globalCompositeOperation = "source-over";
      ctx.strokeStyle = strokeColor;
      ctx.lineWidth = strokeSize;
    }

    if (isDot || points.length < 2) {
      const p = points[0];
      ctx.beginPath();
      ctx.arc(p.x, p.y, ctx.lineWidth / 2, 0, Math.PI * 2);
      ctx.fillStyle = tool === "eraser" ? "rgba(0,0,0,1)" : strokeColor;
      ctx.fill();
    } else {
      const len = points.length;
      ctx.beginPath();
      ctx.moveTo(points[len - 2].x, points[len - 2].y);
      ctx.lineTo(points[len - 1].x, points[len - 1].y);
      ctx.stroke();
    }
    ctx.restore();
  }

  function cleanPaperBackground(ctx, canvas) {
    const imgData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const d = imgData.data;
    for (let i = 0; i < d.length; i += 4) {
      if (d[i + 3] === 0) continue;
      const r = d[i], g = d[i + 1], b = d[i + 2];
      const lum = 0.299 * r + 0.587 * g + 0.114 * b;
      const sat = Math.max(r, g, b) - Math.min(r, g, b);
      if (lum > 178 && sat < 36) {
        d[i + 3] = 0;
      } else if (lum < 130 && sat < 35) {
        d[i] = 20;
        d[i + 1] = 20;
        d[i + 2] = 20;
        d[i + 3] = 255;
      }
    }
    ctx.putImageData(imgData, 0, 0);
  }

  function pushUndo() {
    const canvas = document.getElementById("hand-canvas");
    const ctx = canvas.getContext("2d");
    if (undoStack.length >= 20) undoStack.shift();
    undoStack.push(ctx.getImageData(0, 0, canvas.width, canvas.height));
  }

  function isCanvasBlank(canvas) {
    const data = canvas.getContext("2d").getImageData(0, 0, canvas.width, canvas.height).data;
    for (let i = 3; i < data.length; i += 16) {
      if (data[i] > 5) return false;
    }
    return true;
  }

  function exportCombinedDrawing(callback) {
    const canvas = document.getElementById("hand-canvas");
    const baseImg = document.getElementById("draw-base-img");
    const baseOpacity = Number(document.getElementById("draw-base-opacity").value) / 100;
    const out = document.createElement("canvas");
    out.width = canvas.width;
    out.height = canvas.height;
    const octx = out.getContext("2d");
    octx.fillStyle = "#FFFFFF";
    octx.fillRect(0, 0, out.width, out.height);
    if (baseOpacity > 0 && baseImg.complete && baseImg.naturalWidth > 0) {
      octx.save();
      octx.globalAlpha = baseOpacity;
      const scale = Math.min(out.width / baseImg.naturalWidth, out.height / baseImg.naturalHeight);
      const w = baseImg.naturalWidth * scale;
      const h = baseImg.naturalHeight * scale;
      octx.drawImage(baseImg, (out.width - w) / 2, (out.height - h) / 2, w, h);
      octx.restore();
    }
    octx.drawImage(canvas, 0, 0);
    callback(out.toDataURL("image/png"));
  }

  function openDrawingStudio(targetId, title, baseArtworkSrc, existingOverlay, existingBaseOpacity) {
    currentTargetId = targetId;
    undoStack = [];
    document.getElementById("draw-modal-title").textContent = "✏️ Dibujar a Mano (3 Colores) — " + title;
    const baseImg = document.getElementById("draw-base-img");
    const opacityVal = typeof existingBaseOpacity === "number" ? existingBaseOpacity : 100;
    baseImg.src = baseArtworkSrc;
    baseImg.style.opacity = String(opacityVal / 100);
    document.getElementById("draw-base-opacity").value = opacityVal;
    document.getElementById("draw-base-opacity-label").textContent = opacityVal + "%";

    const canvas = document.getElementById("hand-canvas");
    const ctx = canvas.getContext("2d");
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (existingOverlay) {
      const img = new Image();
      img.onload = () => ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      img.src = existingOverlay;
    }
    setTool("pen");
    document.getElementById("draw-modal").classList.add("open");
  }

  function closeModal() {
    document.getElementById("draw-modal").classList.remove("open");
  }

  window.HandDrawStudio = {
    init: initDrawingStudio,
    open: openDrawingStudio,
  };
})();

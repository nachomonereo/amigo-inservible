/* ==========================================================================
   SANDBOX JUGABLE DE MESA + SIMULADOR MONTE CARLO DE JUGABILIDAD
   Soporta filtrado automático del icono de Caca (💩) para +X jugadores.
   ========================================================================== */
(function () {
  const REACTION_EFFECTS = ["nope", "reflect", "boomerang", "karma", "redirect"];
  const GLOBAL_EFFECTS = ["global_shuffle", "rotate_left", "rotate_right", "triangle_swap"];

  const DEFAULT_PLAYERS = [
    { name: "Jugador 1", age: 29 },
    { name: "Jugador 2", age: 32 },
    { name: "Jugador 3", age: 11 },
    { name: "Jugador 4", age: 14 },
    { name: "Jugador 5", age: 52 },
    { name: "Jugador 6", age: 68 },
    { name: "Jugador 7", age: 24 },
    { name: "Jugador 8", age: 37 },
    { name: "Jugador 9", age: 19 },
    { name: "Jugador 10", age: 42 },
    { name: "Jugador 11", age: 31 },
    { name: "Jugador 12", age: 27 },
    { name: "Jugador 13", age: 46 },
    { name: "Jugador 14", age: 16 },
    { name: "Jugador 15", age: 34 },
    { name: "Jugador 16", age: 39 },
    { name: "Jugador 17", age: 22 },
    { name: "Jugador 18", age: 50 },
    { name: "Jugador 19", age: 12 },
    { name: "Jugador 20", age: 26 },
  ];

  const WRAPPED_GIFTS_POOL = [
    { wrap: "Caja gigante con lazo", secret: "Freidora de aire XL", size: 98, round: 15, bling: 50, xmas: 75, weight: 92, value: 95 },
    { wrap: "Cajita diminuta", secret: "Pendrive con memes", size: 8, round: 20, bling: 30, xmas: 20, weight: 6, value: 25 },
    { wrap: "Esfera plateada", secret: "Bola disco de baño", size: 48, round: 99, bling: 90, xmas: 45, weight: 52, value: 64 },
    { wrap: "Sobre con brilli-brilli", secret: "Tarjeta regalo 30€", size: 14, round: 5, bling: 99, xmas: 60, weight: 4, value: 88 },
    { wrap: "Paquete muy festivo", secret: "Calcetines con luces", size: 35, round: 30, bling: 45, xmas: 99, weight: 22, value: 48 },
    { wrap: "Cilindro pesado", secret: "Vino reserva + abridor", size: 45, round: 86, bling: 40, xmas: 55, weight: 88, value: 85 },
    { wrap: "Caja mediana ruidosa", secret: "Taza con foto absurda", size: 42, round: 40, bling: 20, xmas: 30, weight: 58, value: 28 },
    { wrap: "Paquete blando", secret: "Manta con mangas", size: 62, round: 50, bling: 35, xmas: 25, weight: 40, value: 62 },
    { wrap: "Caja minimalista", secret: "Altavoz Bluetooth", size: 38, round: 35, bling: 88, xmas: 70, weight: 64, value: 90 },
    { wrap: "Bulto lleno de celo", secret: "Desatascador con lazo", size: 70, round: 45, bling: 10, xmas: 15, weight: 46, value: 12 },
    { wrap: "Caja pesadísima", secret: "Pesa rusa de 6 kg", size: 50, round: 65, bling: 15, xmas: 10, weight: 99, value: 70 },
    { wrap: "Paquete con cascabeles", secret: "Juego de mesa bolsillo", size: 30, round: 20, bling: 60, xmas: 92, weight: 35, value: 78 },
    { wrap: "Tubo alargado", secret: "Paraguas samurái", size: 78, round: 75, bling: 25, xmas: 20, weight: 48, value: 80 },
    { wrap: "Caja perfumada", secret: "Vela olor a croqueta", size: 28, round: 72, bling: 65, xmas: 50, weight: 44, value: 58 },
    { wrap: "Bolsa brillante", secret: "Gafas LED de fiesta", size: 24, round: 25, bling: 96, xmas: 40, weight: 15, value: 45 },
    { wrap: "Caja reciclada", secret: "Surtido ibérico", size: 56, round: 15, bling: 12, xmas: 35, weight: 82, value: 96 },
    { wrap: "Paquete triangular", secret: "Toblerone gigante", size: 60, round: 10, bling: 55, xmas: 65, weight: 76, value: 82 },
    { wrap: "Bola blandita", secret: "Peluche aguacate", size: 66, round: 91, bling: 30, xmas: 40, weight: 28, value: 72 },
    { wrap: "Cajita negra", secret: "Bote de pepinillos", size: 26, round: 78, bling: 22, xmas: 18, weight: 60, value: 30 },
    { wrap: "Paquete con lazo", secret: "Planta carnívora", size: 44, round: 55, bling: 48, xmas: 58, weight: 50, value: 68 },
  ];

  let state = null;
  let timerInterval = null;

  function isReactionCard(card) {
    return REACTION_EFFECTS.includes(card.sim_effect);
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function buildDeckForPlayerCount(numPlayers, respectPoopRule) {
    const threshold = window.AmigoStudio.getPoopThreshold();
    const cards = window.AmigoStudio.getCards();
    const deck = [];
    cards.forEach((c) => {
      if (c.is_blank_template) return; // Las cartas en blanco se rellenan en mesa
      const total = Math.max(0, Number(c.copies) || 0);
      const extraPoop = Number(c.poop_extra_copies) || 0;
      for (let i = 0; i < total; i++) {
        const copyHasPoop = Boolean(c.poop_plus) || (extraPoop > 0 && i >= total - extraPoop);
        if (respectPoopRule && numPlayers < threshold && copyHasPoop) continue;
        deck.push(Object.assign({}, c, { hasPoopBadge: copyHasPoop }));
      }
    });
    return shuffle(deck);
  }

  function startNewGame() {
    const numPlayers = Math.max(3, Math.min(20, Number(document.getElementById("sb-players").value) || 8));
    const cardsPerPlayer = Math.max(1, Math.min(3, Number(document.getElementById("sb-hand-size").value) || 3));
    const respectPoop = document.getElementById("sb-poop-filter").checked;
    const threshold = window.AmigoStudio.getPoopThreshold();

    let deck = buildDeckForPlayerCount(numPlayers, respectPoop);
    while (deck.length < numPlayers * cardsPerPlayer + 4) {
      deck = deck.concat(buildDeckForPlayerCount(numPlayers, false));
    }

    const gifts = shuffle(WRAPPED_GIFTS_POOL).slice(0, numPlayers).map((g, idx) =>
      Object.assign({}, g, { gid: "G" + (idx + 1), infinite: false })
    );

    const players = [];
    for (let i = 0; i < numPlayers; i++) {
      const base = DEFAULT_PLAYERS[i % DEFAULT_PLAYERS.length];
      players.push({
        idx: i,
        name: base.name,
        age: base.age,
        gift: gifts[i],
        hand: deck.splice(0, cardsPerPlayer),
        frozenTurns: 0,
        skipTurns: 0,
        curses: [],
        swapsCount: 0,
      });
    }

    state = {
      players,
      drawPile: deck,
      discardPile: [],
      turnIndex: 0,
      round: 1,
      totalSwaps: 0,
      shieldsUsed: 0,
      unwrapped: false,
      historySnapshots: [],
      log: [],
    };

    addLog(
      `🎁 Partida iniciada: <b>${numPlayers} jugadores</b> con regalo envuelto y <b>${cardsPerPlayer} carta(s)</b>. ` +
        (numPlayers >= threshold
          ? `💩 Cartas de +${threshold} jugadores incluidas.`
          : `✨ Mazo base compacto (cartas 💩 de +${threshold} apartadas).`)
    );
    renderSandbox();
  }

  function addLog(msg) {
    state.log.unshift(msg);
    if (state.log.length > 80) state.log.pop();
  }

  function swapGifts(pA, pB, reason) {
    if (!pA || !pB || pA === pB) return false;
    if (pB.frozenTurns > 0) {
      addLog("❄️ " + pB.name + " tiene el regalo blindado/dormido esta ronda.");
      return false;
    }
    const tmp = pA.gift;
    pA.gift = pB.gift;
    pB.gift = tmp;
    pA.swapsCount++;
    pB.swapsCount++;
    state.totalSwaps++;
    addLog("🔄 " + pA.name + " ↔ " + pB.name + (reason ? " (" + reason + ")" : "") + ".");
    return true;
  }

  function findBestTarget(actor) {
    const candidates = state.players.filter((p) => p !== actor && p.frozenTurns === 0);
    if (!candidates.length) return null;
    return candidates.sort((a, b) => b.gift.value - a.gift.value)[0];
  }

  function playCardFromHand(playerIdx, cardIndex, explicitTargetIdx) {
    if (!state) return;
    const actor = state.players[playerIdx];
    const card = actor.hand[cardIndex];
    if (!card) return;

    if (card.sim_effect === "endgame_steal" && !state.unwrapped) {
      addLog("💣 " + actor.name + " se guarda «EXPLOSIÓN FINAL» para después de abrir los regalos.");
      advanceTurn();
      renderSandbox();
      return;
    }

    actor.hand.splice(cardIndex, 1);
    state.discardPile.push(card);
    state.historySnapshots.push(state.players.map((p) => p.gift));

    let target =
      typeof explicitTargetIdx === "number" && state.players[explicitTargetIdx] !== actor
        ? state.players[explicitTargetIdx]
        : findBestTarget(actor);

    addLog(`🃏 <b>${actor.name}</b> juega <b>${card.title}</b>.`);

    if (card.id.includes("mesias")) triggerPartyTimer(30, "⚡ 30s REGALO DEL MESÍAS");
    if (card.id.includes("bomba")) triggerPartyTimer(4, "💣 ¡4s BOMBA CONTRARRELOJ!");

    if (target && ["steal_target", "swap_trait", "poison_swap", "duel_steal", "peek_steal"].includes(card.sim_effect)) {
      const shieldIdx = target.hand.findIndex((c) => isReactionCard(c));
      if (shieldIdx >= 0) {
        const shield = target.hand.splice(shieldIdx, 1)[0];
        state.discardPile.push(shield);
        state.shieldsUsed++;
        if (shield.sim_effect === "reflect") {
          addLog(`🪞 <b>${target.name}</b> rebota el efecto con <b>${shield.title}</b>.`);
          if (card.sim_effect === "poison_swap") actor.skipTurns++;
          finishTurn();
          return;
        } else if (shield.sim_effect === "karma") {
          addLog(`☯️ <b>${target.name}</b> activa <b>KARMA</b> y roba a un tercero.`);
          swapGifts(actor, target, card.title);
          const third = findBestTarget(target);
          if (third && third !== actor) swapGifts(target, third, "Karma");
          finishTurn();
          return;
        } else if (shield.sim_effect === "redirect") {
          const other = state.players.find((p) => p !== target && p !== actor && p.frozenTurns === 0);
          if (other) {
            addLog(`🕶️ <b>${target.name}</b> desvía el robo hacia ${other.name}.`);
            target = other;
          }
        } else {
          addLog(`🛡️ <b>${target.name}</b> cancela la jugada con <b>${shield.title}</b>.`);
          finishTurn();
          return;
        }
      }
    }

    const eff = card.sim_effect;
    if (eff === "swap_trait") {
      let trait = "size", asc = false;
      if (card.id.includes("minion")) { trait = "size"; asc = true; }
      else if (card.id.includes("360")) trait = "round";
      else if (card.id.includes("bling")) trait = "bling";
      else if (card.id.includes("festivo")) trait = "xmas";
      else if (card.id.includes("bascula")) trait = "weight";
      const sorted = state.players.slice().sort((a, b) => (asc ? a.gift[trait] - b.gift[trait] : b.gift[trait] - a.gift[trait]));
      if (sorted[0] && sorted[0] !== actor) swapGifts(actor, sorted[0], card.title);
    } else if (eff === "steal_target" || eff === "duel_steal" || eff === "random_steal" || eff === "endgame_steal") {
      if (eff === "random_steal") {
        const others = state.players.filter((p) => p !== actor);
        target = others[Math.floor(Math.random() * others.length)];
      }
      if (target) swapGifts(actor, target, card.title);
    } else if (eff === "peek_steal") {
      if (target) {
        addLog(`🕵️ ${actor.name} espía el paquete de ${target.name} («${target.gift.secret}»).`);
        if (target.gift.value > actor.gift.value) swapGifts(actor, target, "le convenció");
      }
    } else if (eff === "global_shuffle") {
      const pool = shuffle(state.players.map((p) => p.gift));
      state.players.forEach((p, i) => {
        if (p.frozenTurns === 0) { p.gift = pool[i]; p.swapsCount++; }
      });
      state.totalSwaps += state.players.length;
      addLog("🌪️ ¡Todos los regalos cambian de dueño!");
    } else if (eff === "rotate_left" || eff === "rotate_right") {
      const dir = eff === "rotate_left" ? -1 : 1;
      const n = state.players.length;
      const cur = state.players.map((p) => p.gift);
      state.players.forEach((p, i) => { p.gift = cur[(i - dir + n) % n]; p.swapsCount++; });
      state.totalSwaps += n;
      addLog("🔁 Todos los regalos rotan a la " + (dir < 0 ? "izquierda" : "derecha") + ".");
    } else if (eff === "triangle_swap") {
      const n = state.players.length;
      const p2 = state.players[(actor.idx + Math.floor(n / 2)) % n];
      const p3 = state.players[(actor.idx + Math.floor(n / 2) + 1) % n];
      if (p2 !== actor && p3 !== actor && p2 !== p3) {
        const g1 = actor.gift; actor.gift = p2.gift; p2.gift = p3.gift; p3.gift = g1;
        state.totalSwaps += 3;
        addLog(`🚢 Rotación en triángulo entre ${actor.name}, ${p2.name} y ${p3.name}.`);
      }
    } else if (eff === "third_party_swap" || eff === "judge_swap") {
      const pool = shuffle(state.players);
      if (pool.length >= 2) swapGifts(pool[0], pool[1], card.title);
    } else if (eff === "hand_swap") {
      const left = state.players[(actor.idx + 1) % state.players.length];
      const tmp = actor.hand; actor.hand = left.hand; left.hand = tmp;
      addLog(`🃏 ${actor.name} cambia sus cartas con ${left.name}.`);
    } else if (eff === "rewind") {
      if (state.historySnapshots.length >= 2) {
        const snap = state.historySnapshots[state.historySnapshots.length - 2];
        state.players.forEach((p, idx) => { p.gift = snap[idx]; });
        addLog("⏪ Regalos rebobinados 2 turnos atrás.");
      }
    } else if (eff === "revive_card") {
      if (target) swapGifts(actor, target, "Carta reciclada");
    } else if (eff === "freeze") {
      actor.frozenTurns = 2;
      addLog(`❄️ ${actor.name} queda blindado durante 1 ronda.`);
    } else if (eff === "curse") {
      actor.curses.push(card.title.replace("REGALO ", ""));
    } else if (eff === "hot_potato") {
      actor.gift.infinite = true;
      addLog("♾️ Regalo Infinito activado: cambiará en cada turno.");
    } else if (eff === "poison_swap") {
      if (target && swapGifts(actor, target, card.title)) {
        target.skipTurns++;
      }
    } else if (eff === "draw_extra") {
      if (state.drawPile.length > 0) actor.hand.push(state.drawPile.shift());
    }

    finishTurn();
  }

  function finishTurn() {
    const infHolder = state.players.find((p) => p.gift.infinite);
    if (infHolder) {
      const nextP = state.players[(infHolder.idx + 1) % state.players.length];
      if (nextP !== infHolder && nextP.frozenTurns === 0) swapGifts(infHolder, nextP, "Infinito ♾️");
    }
    advanceTurn();
    renderSandbox();
  }

  function advanceTurn() {
    const total = state.players.length;
    for (let step = 0; step < total; step++) {
      state.turnIndex = (state.turnIndex + 1) % total;
      if (state.turnIndex === 0) state.round++;
      const p = state.players[state.turnIndex];
      if (p.frozenTurns > 0) p.frozenTurns--;
      if (p.skipTurns > 0) {
        p.skipTurns--;
        addLog(`⏭️ ${p.name} pierde turno.`);
        continue;
      }
      break;
    }

    const anyActive = state.players.some((p) =>
      p.hand.some((c) => !isReactionCard(c) && c.sim_effect !== "endgame_steal")
    );
    if (!anyActive && !state.unwrapped) {
      state.unwrapped = true;
      addLog("🎉 <b>¡TODOS ABREN SUS REGALOS!</b> (Si alguien guardó Explosión Final, puede usarla ahora).");
    }
  }

  function botStep() {
    if (!state) return;
    if (state.unwrapped) {
      const bomber = state.players.find((p) => p.hand.some((c) => c.sim_effect === "endgame_steal"));
      if (bomber) {
        playCardFromHand(bomber.idx, bomber.hand.findIndex((c) => c.sim_effect === "endgame_steal"));
      } else {
        addLog("✅ Fin de la partida.");
        renderSandbox();
      }
      return;
    }
    const actor = state.players[state.turnIndex];
    const idx = actor.hand.findIndex((c) => !isReactionCard(c) && c.sim_effect !== "endgame_steal");
    if (idx < 0) {
      const drop = actor.hand.findIndex((c) => c.sim_effect !== "endgame_steal");
      if (drop >= 0) state.discardPile.push(actor.hand.splice(drop, 1)[0]);
      advanceTurn();
      renderSandbox();
      return;
    }
    playCardFromHand(actor.idx, idx);
  }

  function triggerPartyTimer(seconds, label) {
    const banner = document.getElementById("party-timer-banner");
    if (!banner) return;
    clearInterval(timerInterval);
    let rem = seconds;
    banner.style.display = "block";
    banner.textContent = label + " — " + rem + "s";
    timerInterval = setInterval(() => {
      rem--;
      if (rem <= 0) {
        clearInterval(timerInterval);
        banner.textContent = "🚨 ¡TIEMPO!";
        setTimeout(() => { banner.style.display = "none"; }, 2400);
      } else {
        banner.textContent = label + " — " + rem + "s";
      }
    }, 1000);
  }

  function renderSandbox() {
    if (!state) return;
    const cats = window.AmigoStudio.getCategories();
    const ring = document.getElementById("sb-players-ring");
    const targetSelect = document.getElementById("sb-target-select");
    const activePlayer = state.players[state.turnIndex];

    targetSelect.innerHTML = '<option value="">🎯 Objetivo automático</option>';
    state.players.forEach((p) => {
      if (p !== activePlayer) {
        const opt = document.createElement("option");
        opt.value = String(p.idx);
        opt.textContent = p.name + " — " + (state.unwrapped ? p.gift.secret : p.gift.wrap);
        targetSelect.appendChild(opt);
      }
    });

    ring.innerHTML = state.players
      .map((p) => {
        const isTurn = !state.unwrapped && p.idx === state.turnIndex;
        const giftLabel = state.unwrapped
          ? `🎁 <b>${p.gift.secret}</b>`
          : `📦 <b>${p.gift.wrap}</b>`;
        return `
        <div class="player-seat ${isTurn ? "active-turn" : ""}">
          <div class="seat-header">
            <span>${isTurn ? "👉 " : ""}${p.name}</span>
            <span class="badge-tag">🃏 ${p.hand.length}</span>
          </div>
          <div class="gift-pill">
            <div>${giftLabel}</div>
            <div class="gift-traits">
              <span>📏${p.gift.size}</span><span>⚪${p.gift.round}</span><span>✨${p.gift.bling}</span><span>🎄${p.gift.xmas}</span><span>⚖️${p.gift.weight}</span>
            </div>
          </div>
          <div class="status-badges">
            ${p.frozenTurns > 0 ? '<span class="badge-tag">❄️ Blindado</span>' : ""}
            ${p.gift.infinite ? '<span class="badge-tag">♾️ Infinito</span>' : ""}
            ${p.curses.map((c) => `<span class="badge-tag">${c}</span>`).join("")}
            <span class="badge-tag">🔄 ${p.swapsCount}</span>
          </div>
        </div>`;
      })
      .join("");

    document.getElementById("sb-active-title").innerHTML = state.unwrapped
      ? "🎉 ¡Regalos Abiertos! Fase de Explosión Final"
      : `Turno de <b style="color:var(--yr68)">${activePlayer.name}</b> · Ronda ${state.round} · Mazo central: ${state.drawPile.length}`;

    const handDiv = document.getElementById("sb-active-hand");
    const handOwner = state.unwrapped
      ? state.players.find((p) => p.hand.some((c) => c.sim_effect === "endgame_steal")) || activePlayer
      : activePlayer;

    handDiv.innerHTML = handOwner.hand.length
      ? handOwner.hand
          .map((c, idx) => {
            const cat = cats[c.category] || cats.naranja;
            return `
            <button type="button" class="mini-card-btn" data-play-p="${handOwner.idx}" data-play-c="${idx}">
              <div class="mini-card-head" style="background:${cat.color}">
                ${c.title} ${c.hasPoopBadge ? "💩" : ""}
              </div>
              <div class="mini-card-body">${c.rule}</div>
            </button>`;
          })
          .join("")
      : `<p style="color:#64748b;margin:4px 0;">Sin cartas en mano. Pulsa «Simular 1 Turno».</p>`;

    handDiv.querySelectorAll("[data-play-p]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const tVal = targetSelect.value === "" ? undefined : Number(targetSelect.value);
        playCardFromHand(Number(btn.dataset.playP), Number(btn.dataset.playC), tVal);
      });
    });

    document.getElementById("sb-live-stats").innerHTML =
      `<span class="pill-stat">🔄 Cambios: ${state.totalSwaps}</span>` +
      `<span class="pill-stat">🛡️ Reacciones: ${state.shieldsUsed}</span>`;

    document.getElementById("sb-log").innerHTML = state.log.map((e) => `<div class="log-entry">${e}</div>`).join("");
  }

  function simulateBatch(numPlayers, cardsPerPlayer, iterations) {
    const threshold = window.AmigoStudio.getPoopThreshold();
    const sampleDeck = buildDeckForPlayerCount(numPlayers, true);
    const deckSize = sampleDeck.length;

    let totalSwaps = 0;
    let totalClashes = 0;

    for (let it = 0; it < iterations; it++) {
      let d = shuffle(sampleDeck);
      while (d.length < numPlayers * cardsPerPlayer + 3) d = d.concat(shuffle(sampleDeck));
      const hands = [];
      for (let p = 0; p < numPlayers; p++) hands.push(d.splice(0, cardsPerPlayer));

      let swaps = 0, clashes = 0;
      for (let r = 0; r < cardsPerPlayer; r++) {
        for (let p = 0; p < numPlayers; p++) {
          const card = hands[p][r];
          if (!card || isReactionCard(card)) continue;
          const victim = (p + 1 + Math.floor(Math.random() * (numPlayers - 1))) % numPlayers;
          const vShield = hands[victim].findIndex((c, ci) => ci >= r && c && isReactionCard(c));
          if (vShield >= 0 && Math.random() < 0.7) {
            clashes++;
            hands[victim][vShield] = null;
          } else if (GLOBAL_EFFECTS.includes(card.sim_effect)) {
            swaps += Math.max(2, Math.round(numPlayers * 0.65));
          } else {
            swaps += 1;
          }
        }
      }
      totalSwaps += swaps;
      totalClashes += clashes;
    }

    const swapsPerPlayer = totalSwaps / iterations / numPlayers;
    const avgClashes = totalClashes / iterations;
    const estMinutes = Math.round(numPlayers * cardsPerPlayer * 0.75 + 4);
    let funScore = 95;
    if (numPlayers < 4) funScore -= 22;
    if (estMinutes > 44) funScore -= (estMinutes - 44) * 0.9;
    if (swapsPerPlayer < 1.1) funScore -= 13;
    funScore = Math.max(45, Math.min(99, Math.round(funScore)));

    return {
      numPlayers,
      cardsPerPlayer,
      deckSize,
      poopActive: numPlayers >= threshold,
      threshold,
      cardsNeeded: numPlayers * cardsPerPlayer,
      swapsPerPlayer: swapsPerPlayer.toFixed(1),
      avgClashes: avgClashes.toFixed(1),
      estMinutes,
      funScore,
    };
  }

  function runLabAnalysis() {
    const p = Number(document.getElementById("lab-players").value) || 10;
    const k = Number(document.getElementById("lab-cards").value) || 3;
    const res = simulateBatch(p, k, 800);

    document.getElementById("lab-custom-result").innerHTML = `
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
        <span class="pill-stat" style="background:var(--yr68);color:#fff;">🎯 Diversión: <b>${res.funScore}/100</b></span>
        <span class="pill-stat">⏱️ Duración: <b>~${res.estMinutes} min</b></span>
        <span class="pill-stat">🔄 Cambios por persona: <b>${res.swapsPerPlayer}x</b></span>
        <span class="pill-stat">🛡️ Duelos de Escudo: <b>${res.avgClashes}</b></span>
        <span class="pill-stat">${res.poopActive ? `💩 Incluye cartas +${res.threshold} (${res.deckSize} cartas)` : `✨ Mazo Base sin 💩 (${res.deckSize} cartas)`}</span>
      </div>
      <p style="margin:4px 0 0;font-size:13px;font-weight:700;">
        ${
          p >= 13 && k === 3
            ? "💡 Consejo: para " + p + " jugadores, repartir 2 cartas por persona mantiene la partida ágil (~" + Math.round(p * 2 * 0.75 + 4) + " min) sin esperas."
            : "✅ Configuración muy equilibrada: se reparten " + res.cardsNeeded + " cartas y quedan " + Math.max(0, res.deckSize - res.cardsNeeded) + " en reserva."
        }
      </p>
    `;
  }

  function initSandbox() {
    document.getElementById("btn-sb-new").addEventListener("click", startNewGame);
    document.getElementById("btn-sb-step").addEventListener("click", botStep);
    document.getElementById("btn-sb-finish").addEventListener("click", () => {
      if (!state) startNewGame();
      let guard = 0;
      while (!state.unwrapped && guard < 200) { botStep(); guard++; }
      botStep();
    });
    document.getElementById("btn-sb-unwrap").addEventListener("click", () => {
      if (!state) return;
      state.unwrapped = true;
      addLog("🎁 ¡Regalos abiertos!");
      renderSandbox();
    });
    document.getElementById("btn-timer-30").addEventListener("click", () => triggerPartyTimer(30, "⚡ 30s DEL MESÍAS"));
    document.getElementById("btn-timer-4").addEventListener("click", () => triggerPartyTimer(4, "💣 ¡4s BOMBA!"));
    document.getElementById("btn-lab-run").addEventListener("click", runLabAnalysis);
    startNewGame();
    runLabAnalysis();
  }

  window.AmigoSandbox = {
    init: initSandbox,
    refresh: () => { startNewGame(); runLabAnalysis(); },
  };
})();

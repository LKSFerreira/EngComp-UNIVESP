/* COM170 — Revisão guiada para a prova. Sem dependências, funciona offline (abrir index.html). */
(function () {
  "use strict";

  /* ------------------------------------------------------------------ util */
  const SELFTEST = location.hash === "#selftest";
  const KEY = SELFTEST ? "com170_revisao_selftest" : "com170_revisao_v1";
  const $ = (s) => document.querySelector(s);
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const pad = (n) => String(n).padStart(2, "0");
  const hhmm = (ms) => { const d = new Date(ms); return pad(d.getHours()) + ":" + pad(d.getMinutes()); };
  const LETRAS = ["A", "B", "C", "D", "E"];

  function shuffle(a) {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }

  /* ----------------------------------------------------------- plano/tempo */
  // Mesma ordem, sempre. Previsibilidade ajuda a não se perder.
  const SEQ = [
    { id: "mapa", tipo: "mapa", min: 6, nome: "Mapa geral da disciplina" },
    { id: "q1", tipo: "bloco", q: 1, min: 14 }, { id: "p1", tipo: "pausa", min: 5 },
    { id: "q2", tipo: "bloco", q: 2, min: 14 }, { id: "p2", tipo: "pausa", min: 10 },
    { id: "q3", tipo: "bloco", q: 3, min: 14 }, { id: "p3", tipo: "pausa", min: 5 },
    { id: "q4", tipo: "bloco", q: 4, min: 14 }, { id: "p4", tipo: "pausa", min: 10 },
    { id: "q5", tipo: "bloco", q: 5, min: 14 }, { id: "p5", tipo: "pausa", min: 5 },
    { id: "q6", tipo: "bloco", q: 6, min: 14 }, { id: "p6", tipo: "pausa", min: 5 },
    { id: "q7", tipo: "bloco", q: 7, min: 14 },
    { id: "final", tipo: "final", min: 12, nome: "Simulado final (14 questões)" },
    { id: "folha", tipo: "folha", min: 3, nome: "Folha final (para ler no caminho)" }
  ];
  SEQ.forEach((s, i) => { if (s.tipo === "bloco") { const Q = QUINZENAS[s.q - 1]; s.nome = "Quinzena " + s.q + " • " + Q.titulo; } });
  const TOTAL_MIN = SEQ.reduce((a, s) => a + s.min, 0);

  function defaultState() {
    return { start: null, deadline: "16:30", apertado: false, tema: "claro", fonte: 1, done: {}, prog: {}, cartas: {}, caso: {}, quiz: {}, perm: {}, final: null, rota: { n: "home" } };
  }
  let S = (function () { try { return Object.assign(defaultState(), JSON.parse(localStorage.getItem(KEY)) || {}); } catch (e) { return defaultState(); } })();
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignora */ } }

  function deadlineMs() { const [h, m] = S.deadline.split(":").map(Number); const d = new Date(); d.setHours(h, m, 0, 0); return d.getTime(); }
  function planStart(i) { // minuto planejado do início do item i
    const base = S.start || Date.now();
    let m = 0; for (let k = 0; k < i; k++) m += SEQ[k].min - (S.apertado && SEQ[k].tipo === "bloco" ? 3 : 0);
    return base + m * 60000;
  }
  function nextIndex() { for (let i = 0; i < SEQ.length; i++) if (!S.done[SEQ[i].id]) return i; return -1; }
  const qsDe = (q) => QUESTOES.map((x, i) => ({ x, i })).filter((o) => o.x.q === q).map((o) => o.i);

  /* ---------------------------------------------------------- questões */
  function permDe(i) { // embaralha UMA vez e guarda: a certa muda de posição, mas não muda ao recarregar
    if (!S.perm[i]) { S.perm[i] = shuffle([0, 1, 2, 3, 4]); save(); }
    return S.perm[i];
  }
  function altsDe(i) { // devolve [{texto, porque, certa}] já embaralhadas
    const q = QUESTOES[i];
    const todas = [{ texto: q.certa[0], porque: q.certa[1], certa: true }].concat(q.erradas.map((e) => ({ texto: e[0], porque: e[1], certa: false })));
    return permDe(i).map((k) => todas[k]);
  }
  function errosAtuais() { return Object.keys(S.quiz).filter((i) => S.quiz[i] && S.quiz[i].ok === false).map(Number); }
  function cartasNao() { return Object.keys(S.cartas).filter((k) => S.cartas[k] === "n"); }

  /* -------------------------------------------------------------- render */
  const app = () => $("#app");
  let timerId = null, pausaFim = null;

  function go(r) { S.rota = r; save(); render(); window.scrollTo(0, 0); }
  function setHTML(h) { app().innerHTML = h; }

  function barraBloco(q, passoAtual) {
    const passos = [["mapa", "Mapa"], ["cartas", "Cartas"]].concat(S.apertado ? [] : [["caso", "Caso"]]).concat([["quiz", "Quiz"]]);
    const idx = passos.findIndex((p) => p[0] === passoAtual);
    return '<div class="passos" aria-label="Passos desta quinzena">' + passos.map((p, k) => '<span class="passo ' + (k < idx ? "feito" : k === idx ? "atual" : "") + '">' + (k < idx ? "✔ " : "") + (k + 1) + ". " + p[1] + "</span>").join("") + "</div>";
  }

  function render() {
    document.documentElement.dataset.tema = S.tema;
    document.documentElement.style.fontSize = (S.fonte * 100) + "%";
    clearInterval(timerId); timerId = null;
    const r = S.rota || { n: "home" };
    ({ home, mapa, bloco, pausa, final, folha, reforco }[r.n] || home)(r);
    atualizaTopo();
    if (r.n === "pausa") timerId = setInterval(tickPausa, 500);
  }

  /* ------------------------------------------------------------- topo */
  function atualizaTopo() {
    const agora = Date.now(); const fim = deadlineMs();
    const resta = Math.max(0, Math.round((fim - agora) / 60000));
    const feitos = SEQ.filter((s) => S.done[s.id]).length;
    const pct = Math.round((feitos / SEQ.length) * 100);
    $("#relogio").textContent = hhmm(agora);
    $("#restante").textContent = fim > agora ? "Faltam " + Math.floor(resta / 60) + "h" + pad(resta % 60) + " até " + S.deadline : "Fim do tempo de estudo (" + S.deadline + "). Agora é descansar e ir pra prova.";
    $("#barra").style.width = pct + "%";
    $("#barraTxt").textContent = feitos + " de " + SEQ.length + " etapas (" + pct + "%)";
    document.title = hhmm(agora) + " • COM170 Revisão";
  }

  /* -------------------------------------------------------------- home */
  function home() {
    const ni = nextIndex();
    const prox = ni >= 0 ? SEQ[ni] : null;
    let rotulo = "Começar agora", sub = "Primeiro, um mapa geral de 6 minutos. Depois, sete quinzenas, sempre na mesma ordem.";
    if (S.start && prox) { rotulo = "Continuar: " + nomeItem(prox); sub = "Previsto para " + hhmm(planStart(ni)) + " (" + prox.min + " min)."; }
    if (!prox) { rotulo = "Revisar caderno de reforço"; sub = "Tudo concluído. Agora é só reforçar o que ficou frágil e descansar."; }
    let ritmo = "";
    if (S.start && prox) {
      const d = Math.round((Date.now() - planStart(ni)) / 60000);
      if (d > 6) ritmo = '<p class="aviso atencao"><b>Você está cerca de ' + d + ' min atrás do plano.</b> Sem pânico: ative o <b>Modo apertado</b> (nas configurações, no fim da página). Ele corta o passo “Caso” e ganha 3 min por quinzena.</p>';
      else if (d < -6) ritmo = '<p class="aviso ok"><b>Você está ' + Math.abs(d) + " min adiantado.</b> Use a sobra para o caderno de reforço.</p>";
      else ritmo = '<p class="aviso ok"><b>No ritmo.</b> Siga o próximo passo.</p>';
    }
    const nCartas = cartasNao().length, nErros = errosAtuais().length;
    const linhas = SEQ.map((s, i) => {
      const feito = !!S.done[s.id]; const atual = i === ni;
      const hora = hhmm(planStart(i));
      let det = "";
      if (s.tipo === "bloco") {
        const p = S.prog[s.q] || {}; const ids = qsDe(s.q); const ac = ids.filter((k) => S.quiz[k] && S.quiz[k].ok).length; const resp = ids.filter((k) => S.quiz[k]).length;
        det = '<span class="mini">' + ["mapa", "cartas", "caso", "quiz"].filter((k) => !(S.apertado && k === "caso")).map((k) => '<i class="' + (p[k] ? "on" : "") + '"></i>').join("") + "</span>" + (resp ? '<span class="nota">' + ac + "/" + ids.length + "</span>" : "");
      }
      if (s.tipo === "pausa") return '<li class="linha pausa ' + (feito ? "feito" : "") + '"><span class="hora">' + hora + '</span><span class="rot">☕ Pausa de ' + s.min + " min</span>" + (feito ? '<span class="ok">✔</span>' : "") + "</li>";
      const botao = '<button class="linha-btn" data-a="abrir" data-id="' + s.id + '">';
      return '<li class="linha ' + (feito ? "feito " : "") + (atual ? "atual" : "") + '">' + botao + '<span class="hora">' + hora + '</span><span class="rot">' + esc(nomeItem(s)) + '</span><span class="dur">' + s.min + " min</span>" + det + (feito ? '<span class="ok">✔</span>' : atual ? '<span class="seta">▶</span>' : "") + "</button></li>";
    }).join("");
    setHTML(
      '<section class="cartao destaque"><h1>' + (S.start ? "Seu plano de hoje" : "Vamos juntos, passo a passo") + '</h1>' +
      (S.start ? "" : '<p>A prova de <b>COM170 — Inteligência Artificial (IA) na Prática Acadêmica e Profissional</b> é <b>presencial, às 18h</b>. O e-book oficial de revisão diz: <i>“na prova, os conceitos aparecem em situações novas”</i>. Por isso este treino é feito de <b>casos</b>, não de decoreba.</p><p>Cada quinzena tem <b>4 passos, sempre na mesma ordem</b>: Mapa → Cartas → Caso → Quiz. Você nunca precisa decidir o que vem depois: o botão grande sempre sabe.</p>') +
      ritmo +
      '<button class="grande" data-a="continuar">' + esc(rotulo) + "</button><p class=\"sub\">" + esc(sub) + "</p></section>" +
      '<section class="cartao"><h2>Trilha (' + Math.round(TOTAL_MIN / 60 * 10) / 10 + " h no total)</h2><ol class=\"trilha\">" + linhas + "</ol></section>" +
      '<section class="cartao"><h2>Caderno de reforço</h2><p>' + nCartas + " carta(s) que você não lembrou • " + nErros + ' questão(ões) errada(s).</p><button class="sec" data-a="reforco">Abrir caderno de reforço</button></section>' +
      '<details class="cartao config"><summary>Configurações</summary>' +
      '<label>Horário-limite do estudo <input type="time" id="cfgFim" value="' + S.deadline + '"></label>' +
      '<label><input type="checkbox" id="cfgApertado" ' + (S.apertado ? "checked" : "") + '> Modo apertado (pula o passo “Caso”)</label>' +
      '<div class="linhaBtns"><button class="sec" data-a="tema">Tema claro/escuro</button><button class="sec" data-a="fonte" data-d="1">A+</button><button class="sec" data-a="fonte" data-d="-1">A−</button><button class="sec" data-a="zerarRelogio">Reiniciar o horário do plano para agora</button><button class="perigo" data-a="reset">Apagar todo o progresso</button></div></details>'
    );
    const f = $("#cfgFim"); if (f) f.onchange = () => { S.deadline = f.value || "16:30"; save(); render(); };
    const c = $("#cfgApertado"); if (c) c.onchange = () => { S.apertado = c.checked; save(); render(); };
  }
  function nomeItem(s) { return s.nome || s.id; }

  /* -------------------------------------------------------------- mapa geral */
  function mapa() {
    const V = VISAO_GERAL;
    setHTML(
      '<section class="cartao"><p class="trilha-topo">Etapa 1 • Mapa geral • ~6 min</p><h1>O desenho da disciplina</h1>' +
      "<p>Antes de qualquer detalhe, veja o <b>esqueleto</b>. Tudo que você estudou cabe nele.</p>" +
      V.movimentos.map((m) => '<div class="caixa"><h3>' + esc(m.nome) + ' <small>(' + m.quinzenas + ")</small></h3><p><b>Pergunta:</b> " + esc(m.pergunta) + "</p><p>" + esc(m.ideia) + "</p></div>").join("") +
      '<h2>Quatro etapas, sete quinzenas</h2><div class="grade4">' + V.etapas.map((e) => '<div class="caixa etapa"><h3>' + e.nome + "</h3><small>" + e.sub + "</small><p>" + esc(e.q).replace(/\n/g, "<br>") + "</p></div>").join("") + "</div>" +
      '<div class="aviso atencao"><b>Regra de ouro:</b> ' + esc(V.regraDeOuro) + "</div>" +
      '<h2>Táticas para o momento da prova</h2><ul class="lista">' + V.taticas.map((t) => "<li>" + esc(t) + "</li>").join("") + "</ul>" +
      '<button class="grande" data-a="fimMapa">Entendi o mapa. Ir para a Quinzena 1</button></section>'
    );
  }

  /* ------------------------------------------------------------------ bloco */
  function bloco(r) {
    const Q = QUINZENAS[r.q - 1]; const prog = (S.prog[r.q] = S.prog[r.q] || {});
    const cab = '<p class="trilha-topo">Quinzena ' + Q.n + " de 7 • " + esc(Q.etapa) + "</p>";
    if (r.passo === "mapa") {
      setHTML('<section class="cartao">' + cab + "<h1>" + esc(Q.titulo) + "</h1>" + barraBloco(r.q, "mapa") +
        '<p class="pergunta-guia"><b>Pergunta-guia:</b> ' + esc(Q.pergunta) + "</p>" +
        '<div class="grade4">' + Q.eixos.map((e) => '<div class="caixa eixo"><h3>' + esc(e.n) + "</h3><p>" + esc(e.c) + '</p><p class="pq">❓ ' + esc(e.q) + "</p></div>").join("") + "</div>" +
        '<p class="dica">Olhe por 30 segundos. Tente dizer, para cada eixo, o que você lembra.</p>' +
        '<button class="grande" data-a="passo" data-q="' + r.q + '" data-p="cartas">Ver as cartas</button></section>');
      return;
    }
    if (r.passo === "cartas") {
      const i = r.i || 0; const n = Q.cartas.length;
      if (i >= n) {
        prog.mapa = true; prog.cartas = true; save();
        const sei = Q.cartas.filter((_, k) => S.cartas[Q.n + "-" + k] === "s").length;
        setHTML('<section class="cartao">' + cab + "<h1>Cartas concluídas</h1>" + barraBloco(r.q, "cartas") + "<p>Você lembrou de <b>" + sei + " de " + n + "</b>. As que não lembrou foram para o caderno de reforço e vão voltar no simulado final.</p>" +
          '<button class="grande" data-a="passo" data-q="' + r.q + '" data-p="' + (S.apertado ? "quiz" : "caso") + '">Seguir</button></section>');
        return;
      }
      const c = Q.cartas[i]; const mostra = !!r.mostra;
      setHTML('<section class="cartao carta">' + cab + barraBloco(r.q, "cartas") + '<p class="contador">Carta ' + (i + 1) + " de " + n + "</p>" +
        '<div class="frente"><p class="rotulo">PERGUNTA</p><h2>' + esc(c.f) + "</h2></div>" +
        (mostra
          ? '<div class="verso"><p class="rotulo">RESPOSTA</p><div class="texto">' + c.b + "</div>" +
            (c.p ? '<div class="na-prova"><b>Na prova:</b> ' + c.p + "</div>" : "") +
            (c.x ? '<div class="armadilha"><b>⚠ Armadilha:</b> ' + c.x + "</div>" : "") + "</div>" +
            '<p class="dica">Seja honesto: você teria acertado sem olhar?</p>' +
            '<div class="duplo"><button class="bom" data-a="carta" data-q="' + r.q + '" data-i="' + i + '" data-v="s">✔ Lembrei</button><button class="ruim" data-a="carta" data-q="' + r.q + '" data-i="' + i + '" data-v="n">↻ Não lembrei</button></div>'
          : '<p class="dica">Antes de virar: responda na cabeça ou em voz alta (uns 10 segundos). Lembrar com esforço é o que fixa.</p><button class="grande" data-a="mostrar">Mostrar a resposta <kbd>espaço</kbd></button>') +
        "</section>");
      return;
    }
    if (r.passo === "caso") {
      const mostra = !!r.mostra;
      setHTML('<section class="cartao">' + cab + "<h1>Caso para analisar</h1>" + barraBloco(r.q, "caso") +
        '<div class="caixa caso"><p>' + esc(Q.caso.e) + "</p></div>" +
        (mostra
          ? '<div class="verso"><p class="rotulo">RESPOSTA COMENTADA (e-book oficial)</p><div class="texto">' + Q.caso.r + '</div></div><p class="dica">Você citaria os conceitos principais?</p><div class="duplo"><button class="bom" data-a="casoRes" data-q="' + r.q + '" data-v="s">✔ Sim, o essencial</button><button class="ruim" data-a="casoRes" data-q="' + r.q + '" data-v="n">↻ Preciso rever</button></div>'
          : '<p class="dica">Pense 30 segundos: que conceito de cada eixo do mapa se aplica? Depois confira.</p><button class="grande" data-a="mostrar">Ver resposta comentada <kbd>espaço</kbd></button>') + "</section>");
      return;
    }
    if (r.passo === "quiz") {
      const ids = qsDe(r.q); const k = r.i || 0;
      if (k >= ids.length) { prog.quiz = true; save(); return resumo(r, Q, ids); }
      questao(ids[k], k, ids.length, { passo: "quiz", q: r.q, i: k, resp: r.resp }, cab + barraBloco(r.q, "quiz"));
      return;
    }
    go({ n: "bloco", q: r.q, passo: "mapa" });
  }

  function questao(idx, k, total, ctx, cabeca, examinar) {
    const q = QUESTOES[idx]; const alts = altsDe(idx); const resp = ctx.resp; // resp: índice escolhido (ou undefined)
    const respondida = resp !== undefined && resp !== null;
    let html = '<section class="cartao">' + cabeca + '<p class="contador">Questão ' + (k + 1) + " de " + total + " • " + esc(q.tema) + (q.oficial ? ' • <span class="selo">oficial do AVA (Ambiente Virtual de Aprendizagem)</span>' : "") + "</p>" +
      '<div class="enunciado"><p>' + esc(q.e) + "</p></div><div class=\"alts\">";
    alts.forEach((a, j) => {
      let cls = "alt";
      if (respondida && !examinar) { if (a.certa) cls += " certa"; else if (j === resp) cls += " errada"; if (j === resp) cls += " escolhida"; }
      if (respondida && examinar && j === resp) cls += " escolhida";
      html += '<button class="' + cls + '" ' + (respondida ? "disabled " : "") + 'data-a="resp" data-j="' + j + '"><span class="letra">' + LETRAS[j] + "</span><span>" + esc(a.texto) + "</span></button>";
    });
    html += "</div>";
    if (respondida && !examinar) {
      const esc_ = alts[resp]; const certaIdx = alts.findIndex((a) => a.certa);
      html += '<div class="feedback ' + (esc_.certa ? "ok" : "erro") + '"><p class="fb-titulo">' + (esc_.certa ? "✅ Correta" : "❌ Não é essa (a certa é a " + LETRAS[certaIdx] + ")") + "</p>" +
        (esc_.certa ? "<p>" + esc(esc_.porque) + "</p>" : "<p><b>Por que a " + LETRAS[resp] + " engana:</b> " + esc(esc_.porque) + "</p><p><b>Por que a " + LETRAS[certaIdx] + " está certa:</b> " + esc(alts[certaIdx].porque) + "</p>") +
        "<details><summary>Ver por que cada uma das outras está errada</summary><ul>" + alts.map((a, j) => (a.certa || j === resp) ? "" : "<li><b>" + LETRAS[j] + ".</b> " + esc(a.porque) + "</li>").join("") + "</ul></details></div>" +
        '<button class="grande" data-a="proxima">Próxima <kbd>enter</kbd></button>';
    } else if (!respondida) {
      html += '<p class="dica">Dica: leia o que o enunciado PEDE, diga a resposta na cabeça e só então olhe as alternativas. Teclas A–E também funcionam.</p>';
    }
    setHTML(html + "</section>");
    window.__ctx = ctx;
  }

  function resumo(r, Q, ids) {
    const ac = ids.filter((k) => S.quiz[k] && S.quiz[k].ok).length;
    const sei = Q.cartas.filter((_, k) => S.cartas[Q.n + "-" + k] === "s").length;
    const msg = ac === ids.length ? "Muito bem. Esta quinzena está firme." : ac >= ids.length - 1 ? "Quase tudo. Veja só a que errou no caderno de reforço." : "Tudo bem errar aqui: é pra isso que serve o treino. As erradas voltam no simulado final.";
    const sq = SEQ.findIndex((s) => s.id === "q" + r.q); const prox = SEQ[sq + 1];
    setHTML('<section class="cartao destaque"><p class="trilha-topo">Quinzena ' + Q.n + " concluída</p><h1>Fechamento</h1>" +
      '<div class="placar"><div><b>' + ac + "/" + ids.length + "</b><span>questões</span></div><div><b>" + sei + "/" + Q.cartas.length + "</b><span>cartas</span></div></div><p>" + msg + "</p>" +
      '<button class="grande" data-a="fechaBloco" data-q="' + r.q + '">' + (prox && prox.tipo === "pausa" ? "Marcar como feito e ir para a pausa de " + prox.min + " min" : "Marcar como feito e continuar") + "</button></section>");
  }

  /* ------------------------------------------------------------------ pausa */
  const DICAS = ["Levante e ande pelo cômodo.", "Beba água.", "Olhe para longe, pela janela, por 20 segundos.", "Alongue ombros e pescoço.", "Respire fundo 5 vezes (4 s entrando, 6 s saindo).", "Evite redes sociais e vídeos: a pausa tem hora marcada para acabar, e você volta sozinho.", "Coma algo leve se estiver com fome."];
  function pausa(r) {
    const s = SEQ.find((x) => x.id === r.id);
    if (!pausaFim || pausaFim.id !== r.id) pausaFim = { id: r.id, fim: Date.now() + s.min * 60000, bipou: false };
    setHTML('<section class="cartao destaque pausaTela"><p class="trilha-topo">Pausa planejada</p><h1>Descanse. Isso faz parte do método.</h1>' +
      '<div class="relogioGrande" id="pausaRel">--:--</div><p id="pausaSub" class="sub"></p>' +
      '<ul class="lista">' + shuffle(DICAS).slice(0, 4).map((d) => "<li>" + d + "</li>").join("") + "</ul>" +
      '<button class="grande" id="pausaBtn" data-a="fimPausa" data-id="' + r.id + '" disabled>Voltar ao estudo</button>' +
      '<p><button class="link" data-a="fimPausa" data-id="' + r.id + '">Pular a pausa (não recomendo)</button></p></section>');
    tickPausa();
  }
  function tickPausa() {
    if (!pausaFim) return; const resta = pausaFim.fim - Date.now(); const rel = $("#pausaRel"); if (!rel) return;
    if (resta > 0) { const t = Math.ceil(resta / 1000); rel.textContent = pad(Math.floor(t / 60)) + ":" + pad(t % 60); $("#pausaSub").textContent = "Volta às " + hhmm(pausaFim.fim) + ". Eu aviso."; }
    else { rel.textContent = "00:00"; $("#pausaSub").textContent = "Pausa terminada. Quando estiver pronto, volte."; const b = $("#pausaBtn"); if (b) b.disabled = false; if (!pausaFim.bipou) { pausaFim.bipou = true; bip(); } }
  }
  function bip() { try { const c = new (window.AudioContext || window.webkitAudioContext)(); const o = c.createOscillator(), g = c.createGain(); o.connect(g); g.connect(c.destination); o.frequency.value = 660; g.gain.value = 0.08; o.start(); setTimeout(() => { o.stop(); c.close(); }, 450); } catch (e) { /* sem áudio */ } }

  /* ------------------------------------------------------------------ final */
  function montarFinal() {
    const erros = new Set(errosAtuais()); const ids = [];
    for (let q = 1; q <= 7; q++) {
      const todos = qsDe(q); const prio = shuffle(todos.filter((i) => erros.has(i))); const resto = shuffle(todos.filter((i) => !erros.has(i)));
      ids.push.apply(ids, prio.concat(resto).slice(0, 2));
    }
    return { ids: shuffle(ids), i: 0, ans: {}, fim: false };
  }
  function final(r) {
    if (!S.final) { S.final = montarFinal(); save(); }
    const F = S.final;
    if (F.fim || F.i >= F.ids.length) return finalResultado(F);
    const idx = F.ids[F.i];
    const cab = '<p class="trilha-topo">Simulado final • modo prova: sem dicas durante, correção no fim</p>';
    const q = QUESTOES[idx]; const alts = altsDe(idx); const marcada = F.ans[idx];
    setHTML('<section class="cartao">' + cab + '<p class="contador">Questão ' + (F.i + 1) + " de " + F.ids.length + "</p><div class=\"enunciado\"><p>" + esc(q.e) + '</p></div><div class="alts">' +
      alts.map((a, j) => '<button class="alt ' + (marcada === j ? "escolhida" : "") + '" data-a="respFinal" data-j="' + j + '"><span class="letra">' + LETRAS[j] + "</span><span>" + esc(a.texto) + "</span></button>").join("") + "</div>" +
      '<div class="duplo"><button class="sec" data-a="finalVolta" ' + (F.i === 0 ? "disabled" : "") + '>← Anterior</button><button class="grande" data-a="finalProx">' + (F.i === F.ids.length - 1 ? "Terminar e corrigir" : "Próxima →") + "</button></div></section>");
    window.__ctx = { passo: "final" };
  }
  function finalResultado(F) {
    F.fim = true; save();
    let ac = 0; const porQ = {}; const lista = [];
    F.ids.forEach((idx) => { const alts = altsDe(idx); const m = F.ans[idx]; const ok = m !== undefined && alts[m].certa; if (ok) ac++; const q = QUESTOES[idx].q; porQ[q] = porQ[q] || [0, 0]; porQ[q][1]++; if (ok) porQ[q][0]++; if (!ok) lista.push(idx);
      S.quiz[idx] = { ok: ok, t: Date.now() }; });
    save();
    const pior = Object.keys(porQ).filter((q) => porQ[q][0] < porQ[q][1]).map((q) => "Q" + q);
    setHTML('<section class="cartao destaque"><h1>Resultado do simulado final</h1><div class="placar"><div><b>' + ac + "/" + F.ids.length + "</b><span>acertos</span></div></div>" +
      '<div class="heat">' + Object.keys(porQ).map((q) => '<div class="cel ' + (porQ[q][0] === porQ[q][1] ? "ok" : porQ[q][0] === 0 ? "ruim" : "meio") + '"><b>Q' + q + "</b><span>" + porQ[q][0] + "/" + porQ[q][1] + "</span></div>").join("") + "</div>" +
      (pior.length ? "<p>Reveja com carinho: <b>" + pior.join(", ") + "</b>.</p>" : "<p>Gabaritou. Vá para a folha final.</p>") +
      (lista.length ? "<h2>Para rever agora</h2>" + lista.map((idx) => { const q = QUESTOES[idx]; const alts = altsDe(idx); const m = F.ans[idx]; return '<details class="rev"><summary>Q' + q.q + " • " + esc(q.tema) + (m === undefined ? " (em branco)" : "") + "</summary><p>" + esc(q.e) + '</p><p class="certa-txt">✅ ' + esc(q.certa[0]) + "</p><p>" + esc(q.certa[1]) + "</p>" + (m !== undefined && !alts[m].certa ? '<p class="errada-txt">❌ Você marcou: ' + esc(alts[m].texto) + "</p><p>" + esc(alts[m].porque) + "</p>" : "") + "</details>"; }).join("") : "") +
      '<button class="grande" data-a="fimFinal">Ir para a folha final</button><p><button class="link" data-a="refazFinal">Refazer simulado com outras questões</button></p></section>');
  }

  /* ------------------------------------------------------------------ folha */
  function folha() {
    setHTML('<section class="cartao folha"><p class="trilha-topo">Folha final • leia no caminho, sem pressa</p><h1>Se o enunciado diz… pense…</h1>' +
      '<table class="tab"><thead><tr><th>Se o caso fala de…</th><th>Pense em…</th></tr></thead><tbody>' + GATILHOS.map((g) => "<tr><td>" + esc(g[0]) + "</td><td><b>" + esc(g[1]) + "</b></td></tr>").join("") + "</tbody></table>" +
      "<h2>Táticas na hora da prova</h2><ul class=\"lista\">" + VISAO_GERAL.taticas.map((t) => "<li>" + esc(t) + "</li>").join("") + "</ul>" +
      '<div class="linhaBtns noprint"><button class="sec" data-a="imprimir">Imprimir / salvar em PDF</button><button class="grande" data-a="fimFolha">Concluir revisão</button></div></section>');
  }

  /* ----------------------------------------------------------------- reforço */
  function reforco() {
    const cs = cartasNao(); const es = errosAtuais();
    let h = '<section class="cartao"><p class="trilha-topo">Caderno de reforço</p><h1>O que ainda está frágil</h1>';
    if (!cs.length && !es.length) h += "<p>Nada pendente por enquanto. Quando algo escapar, aparece aqui.</p>";
    if (cs.length) {
      h += "<h2>Cartas que não lembrei (" + cs.length + ")</h2>";
      cs.forEach((k) => { const [q, i] = k.split("-").map(Number); const c = QUINZENAS[q - 1].cartas[i]; h += '<details class="rev"><summary>Q' + q + " • " + esc(c.f) + '</summary><div class="texto">' + c.b + (c.x ? '<div class="armadilha"><b>⚠ Armadilha:</b> ' + c.x + "</div>" : "") + '</div><button class="sec" data-a="jaSei" data-k="' + k + '">Já sei</button></details>'; });
    }
    if (es.length) {
      h += "<h2>Questões que errei (" + es.length + ")</h2>";
      es.forEach((idx) => { const q = QUESTOES[idx]; h += '<details class="rev"><summary>Q' + q.q + " • " + esc(q.tema) + "</summary><p>" + esc(q.e) + '</p><p class="certa-txt">✅ ' + esc(q.certa[0]) + "</p><p>" + esc(q.certa[1]) + "</p></details>"; });
    }
    setHTML(h + '<button class="grande" data-a="irHome">Voltar à trilha</button></section>');
  }

  /* ---------------------------------------------------------------- ações */
  const actions = {
    continuar() { const ni = nextIndex(); if (!S.start) { S.start = Date.now(); save(); } if (ni < 0) return go({ n: "reforco" }); abrirItem(SEQ[ni]); },
    abrir(d) { if (!S.start) { S.start = Date.now(); save(); } abrirItem(SEQ.find((s) => s.id === d.id)); },
    irHome() { go({ n: "home" }); },
    reforco() { go({ n: "reforco" }); },
    fimMapa() { S.done.mapa = true; save(); go({ n: "bloco", q: 1, passo: "mapa" }); },
    passo(d) { const pr = (S.prog[d.q] = S.prog[d.q] || {}); if (d.p === "cartas") pr.mapa = true; if (d.p === "caso" || d.p === "quiz") { pr.mapa = true; pr.cartas = true; } go({ n: "bloco", q: +d.q, passo: d.p, i: 0 }); },
    mostrar() { S.rota.mostra = true; save(); render(); },
    carta(d) { S.cartas[d.q + "-" + d.i] = d.v; save(); go({ n: "bloco", q: +d.q, passo: "cartas", i: +d.i + 1 }); },
    casoRes(d) { S.caso[d.q] = d.v; (S.prog[d.q] = S.prog[d.q] || {}).caso = true; save(); go({ n: "bloco", q: +d.q, passo: "quiz", i: 0 }); },
    resp(d) {
      const r = S.rota; const ids = qsDe(r.q); const idx = ids[r.i || 0]; const j = +d.j; const alts = altsDe(idx);
      S.quiz[idx] = { ok: alts[j].certa, t: Date.now() }; r.resp = j; save();
      render();
    },
    proxima() { const r = S.rota; go({ n: "bloco", q: r.q, passo: "quiz", i: (r.i || 0) + 1 }); },
    fechaBloco(d) { S.done["q" + d.q] = true; save(); const sq = SEQ.findIndex((s) => s.id === "q" + d.q); const prox = SEQ[sq + 1]; if (prox) { if (prox.tipo === "pausa") go({ n: "pausa", id: prox.id }); else go({ n: "home" }); } else go({ n: "home" }); },
    fimPausa(d) { S.done[d.id] = true; pausaFim = null; save(); const ni = nextIndex(); if (ni >= 0) abrirItem(SEQ[ni]); else go({ n: "home" }); },
    respFinal(d) { const F = S.final; F.ans[F.ids[F.i]] = +d.j; save(); render(); },
    finalProx() { const F = S.final; F.i++; if (F.i >= F.ids.length) F.fim = true; save(); render(); window.scrollTo(0, 0); },
    finalVolta() { const F = S.final; if (F.i > 0) F.i--; save(); render(); window.scrollTo(0, 0); },
    fimFinal() { S.done.final = true; save(); go({ n: "folha" }); },
    refazFinal() { S.final = montarFinal(); save(); go({ n: "final" }); },
    fimFolha() { S.done.folha = true; save(); go({ n: "home" }); },
    imprimir() { window.print(); },
    jaSei(d) { S.cartas[d.k] = "s"; save(); render(); },
    tema() { S.tema = S.tema === "claro" ? "escuro" : "claro"; save(); render(); },
    fonte(d) { S.fonte = Math.min(1.5, Math.max(0.85, S.fonte + 0.1 * +d.d)); save(); render(); },
    zerarRelogio() { S.start = Date.now(); save(); render(); },
    reset() { if (confirm("Apagar todo o progresso deste app neste navegador?")) { localStorage.removeItem(KEY); S = defaultState(); save(); render(); } },
    perdido() {
      const ni = nextIndex(); const r = S.rota; let onde = "na trilha";
      if (r.n === "bloco") onde = "na Quinzena " + r.q + ", passo “" + ({ mapa: "Mapa", cartas: "Cartas", caso: "Caso", quiz: "Quiz" }[r.passo] || r.passo) + "”";
      if (r.n === "pausa") onde = "numa pausa";
      if (r.n === "final") onde = "no simulado final";
      $("#perdidoTxt").innerHTML = "Respire. Você está <b>" + onde + "</b>.<br>Próxima etapa do plano: <b>" + (ni >= 0 ? esc(nomeItem(SEQ[ni])) : "concluído") + "</b>.<br>Você não precisa decidir nada. É só apertar o botão grande da tela.";
      $("#perdido").hidden = false;
    },
    fechaPerdido() { $("#perdido").hidden = true; }
  };
  function abrirItem(s) {
    if (s.tipo === "mapa") return go({ n: "mapa" });
    if (s.tipo === "bloco") { const p = S.prog[s.q] || {}; return go({ n: "bloco", q: s.q, passo: p.quiz ? "mapa" : p.caso ? "quiz" : p.cartas ? (S.apertado ? "quiz" : "caso") : "mapa", i: 0 }); }
    if (s.tipo === "pausa") return go({ n: "pausa", id: s.id });
    if (s.tipo === "final") return go({ n: "final" });
    if (s.tipo === "folha") return go({ n: "folha" });
  }

  document.addEventListener("click", (e) => {
    const el = e.target.closest("[data-a]"); if (!el || el.disabled) return;
    const fn = actions[el.dataset.a]; if (fn) fn(el.dataset);
  });
  document.addEventListener("keydown", (e) => {
    if (e.target.matches("input,textarea,select")) return;
    const r = S.rota || {};
    const k = e.key;
    if (k === " " || k === "Enter") {
      const b = document.querySelector("button.grande:not([disabled])"); if (b && !(e.target.matches("button") && k === "Enter")) { e.preventDefault(); b.click(); }
    }
    if (/^[a-eA-E]$/.test(k)) { const j = "abcde".indexOf(k.toLowerCase()); const b = document.querySelectorAll(".alt:not([disabled])")[j]; if (b) b.click(); }
    if (r.n === "bloco" && r.passo === "cartas" && r.mostra) { if (k === "1") document.querySelector("button.bom")?.click(); if (k === "2") document.querySelector("button.ruim")?.click(); }
  });
  $("#btnPerdido").addEventListener("click", () => actions.perdido());
  $("#btnFechaPerdido").addEventListener("click", () => actions.fechaPerdido());
  $("#btnInicio").addEventListener("click", () => go({ n: "home" }));
  setInterval(atualizaTopo, 15000);

  /* ------------------------------------------------------------- selftest */
  function selftest() {
    const log = []; const ok = (c, m) => log.push((c ? "OK   " : "FALHA ") + m);
    try {
      localStorage.removeItem(KEY); S = defaultState(); S.start = Date.now(); render();
      ok(!!$("#app").innerHTML.length, "home renderiza");
      actions.fimMapa(); ok(S.rota.q === 1 && S.rota.passo === "mapa", "mapa geral → Q1");
      for (let q = 1; q <= 7; q++) {
        go({ n: "bloco", q, passo: "mapa" }); ok(/Pergunta-guia/.test($("#app").innerHTML), "Q" + q + " mapa");
        const Q = QUINZENAS[q - 1];
        for (let i = 0; i < Q.cartas.length; i++) { go({ n: "bloco", q, passo: "cartas", i }); actions.mostrar(); ok(/RESPOSTA/.test($("#app").innerHTML), "Q" + q + " carta " + (i + 1)); actions.carta({ q, i, v: i % 3 ? "s" : "n" }); }
        go({ n: "bloco", q, passo: "caso" }); actions.mostrar(); ok(/COMENTADA/.test($("#app").innerHTML), "Q" + q + " caso"); actions.casoRes({ q, v: "s" });
        const ids = qsDe(q); ok(ids.length === 6, "Q" + q + " tem 6 questões");
        ids.forEach((idx, k) => { go({ n: "bloco", q, passo: "quiz", i: k }); const alts = altsDe(idx); ok(alts.filter((a) => a.certa).length === 1 && alts.length === 5, "Q" + q + "." + (k + 1) + " 5 alts, 1 certa"); actions.resp({ j: k % 5 }); ok(/feedback/.test($("#app").innerHTML), "feedback q" + idx); });
        go({ n: "bloco", q, passo: "quiz", i: ids.length }); ok(/Fechamento/.test($("#app").innerHTML), "Q" + q + " fechamento");
        actions.fechaBloco({ q });
        if (SEQ.find((s) => s.id === "p" + q)) { ok(S.rota.n === "pausa", "Q" + q + " → pausa"); actions.fimPausa({ id: "p" + q }); }
      }
      go({ n: "final" }); ok(S.final.ids.length === 14, "final com 14 questões");
      for (let i = 0; i < 14; i++) { actions.respFinal({ j: 0 }); actions.finalProx(); }
      ok(/Resultado do simulado/.test($("#app").innerHTML), "resultado final");
      actions.fimFinal(); ok(/Se o enunciado diz/.test($("#app").innerHTML), "folha final");
      actions.fimFolha(); ok(S.rota.n === "home", "volta ao home"); go({ n: "reforco" }); ok(/reforço/.test($("#app").innerHTML), "reforço renderiza");
      ok(nextIndex() === -1, "todas as etapas concluídas");
    } catch (err) { log.push("EXCEÇÃO " + err.stack); }
    const pre = document.createElement("pre"); pre.id = "selftest"; pre.textContent = log.join("\n") + "\n" + (log.some((l) => /^(FALHA|EXCE)/.test(l)) ? "RESULTADO: FALHOU" : "RESULTADO: TUDO OK") + " (" + log.length + " checagens)";
    document.body.appendChild(pre);
  }

  /* ----------------------------------------------------------------- início */
  window.addEventListener("error", (e) => { const d = document.createElement("pre"); d.id = "erroJS"; d.textContent = "Erro: " + e.message; document.body.appendChild(d); });
  const dbg = /^#r=(\w+)\/?(\d*)\/?(\w*)\/?(\d*)\/?(\w*)/.exec(location.hash); // só para conferência visual: #r=bloco/3/quiz/0
  if (dbg) { S.rota = { n: dbg[1], q: +dbg[2] || undefined, passo: dbg[3] || undefined, i: +dbg[4] || 0, mostra: dbg[5] === "m" }; }
  render();
  if (SELFTEST) selftest();
})();

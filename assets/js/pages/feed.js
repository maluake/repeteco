/* REPETECO — feed no estilo Pinterest (dados de feed_publicacoes)
   - Cartões na proporção real de cada foto, em colunas (masonry).
   - Rolagem contínua: busca lotes de PAGE peças conforme a pessoa desce.
   - "todos" mistura os brechós (ordem estável pelo id, sem repetir peça
     entre lotes); "novidades" mostra as mais recentes primeiro.
   - Filtros: todos · novidades · promoções · salvos · curtidos · tipo de peça.
   - Acessibilidade: depois de AUTO lotes automáticos aparece o botão
     "carregar mais", para quem navega pelo teclado conseguir chegar ao rodapé. */
(function () {
  const R = window.R;
  const PAGE = 24;
  const AUTO = 5;
  const grid = R.$("#feedGrid");
  const tabs = R.$("#feedTabs");
  const more = R.$("#feedMore");
  const moreBtn = R.$("#feedMoreBtn");
  const end = R.$("#feedEnd");
  const sentinel = R.$("#feedSentinel");
  const status = R.$("#feedStatus");
  const params = R.params();
  let tipo = params.get("tipo") || "";
  let lista = ["novidades", "promocoes", "salvos", "curtidos"].includes(params.get("lista")) ? params.get("lista") : "";
  let offset = 0;
  let loading = false;
  let done = false;
  let autoLeft = AUTO;
  let geracao = 0; // descarta respostas de um filtro antigo
  let seen = new Set();

  /* ---------- masonry: cada cartão ocupa linhas de 4px conforme a altura ---------- */
  const ROW = 4;
  function gap() { return parseFloat(getComputedStyle(grid).getPropertyValue("--pin-gap")) || 16; }
  function span(el) {
    if (!el) return;
    // A altura vem dos filhos: o próprio cartão estica até o fim das linhas que ocupa.
    const h = Array.from(el.children).reduce((sum, c) => sum + c.getBoundingClientRect().height, 0);
    el.style.gridRowEnd = `span ${Math.max(1, Math.ceil((h + gap()) / ROW))}`;
  }
  const ro = "ResizeObserver" in window ? new ResizeObserver(entries => entries.forEach(e => span(e.target.closest(".pin")))) : null;
  function layout(nodes) {
    nodes.forEach(el => {
      span(el);
      if (ro) Array.from(el.children).forEach(c => ro.observe(c));
      el.querySelectorAll("img").forEach(img => {
        const ok = () => { el.classList.add("is-loaded"); span(el); };
        img.complete && img.naturalWidth ? ok() : img.addEventListener("load", ok, { once: true });
        img.addEventListener("error", () => { el.classList.add("is-loaded"); requestAnimationFrame(() => span(el)); }, { once: true });
      });
    });
  }
  window.addEventListener("resize", () => R.$$(".pin", grid).forEach(span), { passive: true });

  async function loadTabs() {
    const { data, error } = await R.sb.from("feed_publicacoes").select("tipo").not("tipo", "is", null).limit(2000);
    const tipos = error ? [] : [...new Set(data.map(d => d.tipo))].sort((a, b) => R.label("tipos", a).localeCompare(R.label("tipos", b), "pt-BR"));
    if (tipo && !tipos.includes(tipo)) tipos.unshift(tipo);
    const li = (attrs, label, on) => `<li><button type="button" class="filter-tab" ${attrs} aria-pressed="${on}">${R.esc(label)}</button></li>`;
    tabs.innerHTML =
      li('data-lista=""', "todos", !lista && !tipo) +
      li('data-lista="novidades"', "novidades", lista === "novidades") +
      li('data-lista="promocoes"', "promoções", lista === "promocoes") +
      li('data-lista="salvos"', "salvos", lista === "salvos") +
      li('data-lista="curtidos"', "curtidos", lista === "curtidos") +
      tipos.map(t => li(`data-tipo="${R.esc(t)}"`, R.label("tipos", t).toLowerCase(), t === tipo)).join("");
  }

  // Salvos/curtidos vêm da conta (tabelas salvos/curtidas) e filtram a consulta.
  async function idsDaLista() {
    return R.interactions.mine(lista === "salvos" ? "salvo" : "curtida", "p");
  }

  function emptyState() {
    const msg = lista === "promocoes" ? ["Nenhuma peça em promoção agora.", "Quando os brechós marcarem peças em promoção, elas aparecem aqui."]
      : lista === "salvos" ? ["Você ainda não salvou nenhuma peça.", "Use o marcador nas fotos para guardar as peças que gostar."]
      : lista === "curtidos" ? ["Você ainda não curtiu nenhuma peça.", "Toque no coração das fotos para curtir."]
      : [tipo ? `Ainda não há ${R.label("tipos", tipo).toLowerCase()} publicados.` : "Nenhuma peça publicada ainda.", "Os brechós aprovados publicam peças pelo painel. Enquanto isso, conheça os brechós no mapa."];
    grid.innerHTML = `<div class="pin-wide">${R.render.state("empty", msg[0], msg[1], `<a class="btn" href="${R.url(lista || tipo ? "feed.html" : "brechos.html")}">${lista || tipo ? "ver todo o feed" : "ver o mapa"}</a>`)}</div>`;
    status.textContent = msg[0];
  }

  function setDone(total) {
    done = true;
    more.hidden = true;
    end.hidden = total < PAGE; // poucas peças: não precisa de "chegou ao fim"
    end.querySelector("[data-end-count]").textContent = R.fmt.count(total, "peça", "peças");
    if (io) io.unobserve(sentinel);
  }

  async function load(reset) {
    if (loading && !reset) return;
    const minha = reset ? ++geracao : geracao;
    loading = true;
    if (reset) {
      offset = 0; done = false; autoLeft = AUTO; seen = new Set();
      grid.innerHTML = R.render.skeletonPins(10);
      grid.setAttribute("aria-busy", "true");
      more.hidden = true; end.hidden = true;
      layout(R.$$(".pin", grid));
    } else {
      grid.insertAdjacentHTML("beforeend", R.render.skeletonPins(6));
      layout(R.$$(".pin-skel", grid));
      moreBtn.disabled = true;
      moreBtn.textContent = "carregando…";
    }
    let res;
    try {
      let q = R.sb.from("feed_publicacoes").select("*");
      // "novidades": mais recentes primeiro; nos demais, mistura os brechós.
      q = lista === "novidades" ? q.order("created_at", { ascending: false }) : q.order("id", { ascending: true });
      q = q.range(offset, offset + PAGE - 1);
      if (tipo) q = q.eq("tipo", tipo);
      if (lista === "promocoes") q = q.eq("em_promocao", true);
      else if (lista === "salvos" || lista === "curtidos") {
        const ids = await idsDaLista();
        if (ids === null) {
          if (minha !== geracao) return;
          grid.setAttribute("aria-busy", "false");
          const next = encodeURIComponent(`feed.html?lista=${lista}`);
          grid.innerHTML = `<div class="pin-wide">${R.render.state("empty", `Entre para ver seus ${lista}.`, "Suas peças salvas e curtidas ficam guardadas na sua conta.", `<a class="btn" href="${R.url(`entrar.html?next=${next}`)}">entrar</a>`)}</div>`;
          loading = false;
          return;
        }
        q = q.in("id", ids.length ? ids : ["00000000-0000-0000-0000-000000000000"]);
      }
      res = await q;
    } catch (e) { res = { error: e }; }
    if (minha !== geracao) return; // a pessoa trocou de filtro no meio do caminho
    loading = false;
    R.$$(".pin-skel", grid).forEach(el => el.remove());
    grid.setAttribute("aria-busy", "false");
    moreBtn.disabled = false;
    moreBtn.textContent = "carregar mais peças";

    if (res.error) {
      console.error("[Repeteco] feed:", res.error);
      const box = `<div class="pin-wide" data-feed-error>${R.render.state("error", "Não conseguimos carregar o feed.", R.errorMessage(res.error), '<button class="btn" type="button" data-retry>tentar de novo</button>')}</div>`;
      if (reset) grid.innerHTML = box; else { R.$("[data-feed-error]", grid)?.remove(); grid.insertAdjacentHTML("beforeend", box); }
      return;
    }
    const data = res.data.filter(p => !seen.has(p.id));
    data.forEach(p => seen.add(p.id));
    if (reset && !data.length) { emptyState(); setDone(0); end.hidden = true; return; }

    const first = grid.children.length;
    const html = data.map((p, i) => R.render.pin(p, { eager: reset && i < 4 })).join("");
    if (reset) grid.innerHTML = html; else grid.insertAdjacentHTML("beforeend", html);
    layout(Array.from(grid.children).slice(reset ? 0 : first));
    R.interactions.sync(grid);
    offset += res.data.length;
    status.textContent = reset ? `${R.fmt.count(data.length, "peça carregada", "peças carregadas")}.` : `Mais ${data.length} peças carregadas.`;

    if (res.data.length < PAGE) { setDone(seen.size); return; }
    if (!reset) autoLeft -= 1;
    more.hidden = autoLeft > 0 && !!io;
    // Se a tela ainda não encheu (telas altas), busca o próximo lote já.
    if (!more.hidden) return;
    requestAnimationFrame(() => { if (!done && sentinel.getBoundingClientRect().top < innerHeight + 600) load(false); });
  }

  // Rolagem contínua: quando o fim da lista se aproxima, busca o próximo lote.
  const io = "IntersectionObserver" in window ? new IntersectionObserver(entries => {
    if (entries.some(e => e.isIntersecting) && !loading && !done && autoLeft > 0) load(false);
  }, { rootMargin: "0px 0px 1200px 0px" }) : null;

  function syncUrl() {
    const url = new URL(location.href);
    tipo ? url.searchParams.set("tipo", tipo) : url.searchParams.delete("tipo");
    lista ? url.searchParams.set("lista", lista) : url.searchParams.delete("lista");
    history.replaceState(null, "", url);
    R.seo({ title: lista === "promocoes" ? "Promoções nos brechós" : lista === "novidades" ? "Novidades nos brechós" : lista ? `Meus ${lista}` : tipo ? `${R.label("tipos", tipo)} no feed` : "Feed de peças dos brechós de SP" });
  }

  function restart() {
    if (io) { io.unobserve(sentinel); io.observe(sentinel); }
    load(true);
  }

  tabs.addEventListener("click", e => {
    const b = e.target.closest("[data-lista], [data-tipo]");
    if (!b) return;
    if (b.hasAttribute("data-lista")) { lista = b.dataset.lista; tipo = ""; }
    else { tipo = b.dataset.tipo; lista = ""; }
    R.$$(".filter-tab", tabs).forEach(x => x.setAttribute("aria-pressed", String(x === b)));
    syncUrl();
    restart();
  });
  grid.addEventListener("click", e => {
    if (!e.target.closest("[data-retry]")) return;
    const reset = !R.$(".pin:not(.pin-skel)", grid);
    R.$("[data-feed-error]", grid)?.remove();
    load(reset);
  });
  moreBtn.addEventListener("click", () => { autoLeft = AUTO; more.hidden = true; load(false); });
  // Ao remover dos salvos/curtidos, a lista filtrada é atualizada.
  document.addEventListener("repeteco:toggled", e => {
    const { act, on } = e.detail;
    if (!on && ((lista === "salvos" && act === "save") || (lista === "curtidos" && act === "like"))) setTimeout(() => load(true), 300);
  });

  if (!R.sb) { grid.innerHTML = R.render.state("error", "Não foi possível conectar ao Repeteco."); return; }
  if (tipo || lista) syncUrl();
  loadTabs();
  restart();
})();

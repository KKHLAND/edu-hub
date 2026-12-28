(() => {
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => document.querySelectorAll(sel);

  const grid = $("#grid");
  const empty = $("#empty");
  const searchInput = $("#searchInput");
  const modal = $("#modal");
  const modalBody = $("#modalBody");

  // 관리 페이지(admin.html)에서 고친 임시 저장본이 있으면 그것을 보여줌
  const { apps: BASE_APPS, isDraft } = Store.current();
  // 내 앱: 선생님이 직접 추가한 앱 (이 브라우저에만 저장) — 공용 목록 앞에 붙여 보여줌
  let myApps = Store.loadMine();
  let APP_LIST = [];
  const rebuildList = () => {
    APP_LIST = [...myApps.map((a) => ({ ...a, mine: true })), ...BASE_APPS];
  };
  rebuildList();
  if (isDraft) {
    document.body.insertAdjacentHTML(
      "afterbegin",
      '<div class="draft-bar">✎ 관리 페이지에서 고친 목록을 <b>이 브라우저에서만</b> 미리 보는 중입니다. 모두에게 반영하려면 <a href="admin.html">앱 관리</a>에서 apps.js를 내려받아 교체하세요.</div>'
    );
  }

  const state = { key: "all", filter: "all", query: "" };

  const KEY_LABELS = { all: "", key: "API 키 필요", free: "키 없이 사용" };
  const matchesKey = (app) =>
    state.key === "all" || (state.key === "key" ? app.needsKey : !app.needsKey);
  const catOf = (app) => CATEGORIES[app.category] || { label: app.category || "기타", color: "blue" };

  const escape = (s) =>
    String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const hasUrl = (app) => /^https?:\/\//i.test(app.url || "");
  // 내 컴퓨터에서만 열리는 주소는 받는 사람이 열 수 없으므로 공유 버튼을 숨김
  const canShare = (app) =>
    hasUrl(app) && !/^https?:\/\/(localhost|127\.|0\.0\.0\.0|\[::1\])/i.test(app.url);

  // 분류 버튼 아이콘 (48×48 선 그림)
  const ICONS = {
    all: '<rect x="8" y="8" width="13" height="13" rx="3"/><rect x="27" y="8" width="13" height="13" rx="3"/><rect x="8" y="27" width="13" height="13" rx="3"/><rect x="27" y="27" width="13" height="13" rx="3"/>',
    mine: '<path d="m24 7 5.2 10.6 11.8 1.7-8.5 8.3 2 11.7L24 33.8l-10.5 5.5 2-11.7L7 19.3l11.800-1.700z"/>',
    plan: '<rect x="8" y="12" width="32" height="28" rx="3"/><path d="M8 20h32M16 7v9M32 7v9M15 28h6M27 28h6M15 34h6"/>',
    exam: '<path d="M14 6h14l8 8v28H14z"/><path d="M28 6v8h8M19 23h12M19 29h12M19 35h7"/>',
    review: '<circle cx="21" cy="21" r="12"/><path d="m30 30 10 10M15 21l4 4 8-8"/>',
    cutoff: '<path d="M8 40h32M8 40V8"/><path d="M8 30h32M8 20h32" stroke-dasharray="3 4"/><path d="M14 36c6-2 8-14 14-18s8-6 12-6"/>',
    grading: '<path d="M10 25l9 9 19-20"/><circle cx="24" cy="24" r="19"/>',
    analysis: '<path d="M8 40h32M14 34V24M22 34V14M30 34V20M38 34V10"/>',
    record: '<path d="M32 7l9 9-22 22H10v-9z"/><path d="M27 12l9 9M10 42h30"/>',
    tools: '<rect x="6" y="16" width="36" height="24" rx="4"/><path d="M17 16v-4a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v4M6 27h36M24 24v6"/>',
  };
  const CAT_ORDER = Object.keys(CATEGORIES);
  const catRank = (app) => {
    const i = CAT_ORDER.indexOf(app.category);
    return i < 0 ? CAT_ORDER.length : i;
  };

  // 분류 버튼을 CATEGORIES 순서대로 만들기
  const catEntries = Object.entries(CATEGORIES);
  const catButton = (key, label, title = "") => `
      <button class="cat" data-filter="${key}" title="${escape(title)}" aria-pressed="false">
        <svg viewBox="0 0 48 48" aria-hidden="true">${ICONS[key] || ICONS.tools}</svg>
        <span>${escape(label)}</span>
      </button>`;
  $("#cats").innerHTML =
    catButton("all", "전체") +
    catEntries.map(([k, c]) => catButton(k, c.short || c.label, c.hint)).join("") +
    catButton("mine", "내 앱");

  const textOf = (app) =>
    [app.name, app.desc, app.author, catOf(app).label, ...(app.tags || [])].join(" ").toLowerCase();

  // 이름 → 태그·분류 → 설명 순으로 잘 맞는 앱을 앞에
  const searchRank = (app, q) =>
    app.name.toLowerCase().includes(q)
      ? 0
      : [catOf(app).label, ...(app.tags || [])].some((t) => t.toLowerCase().includes(q))
        ? 1
        : 2;

  function matches(app) {
    if (!matchesKey(app)) return false;
    if (state.filter === "mine") {
      if (!app.mine) return false;
    } else if (state.filter !== "all" && app.category !== state.filter) return false;
    if (!state.query) return true;
    return textOf(app).includes(state.query.toLowerCase());
  }

  const keyTag = (app) =>
    app.needsKey
      ? '<span class="keytag" title="Gemini API 키가 있어야 작동해요">API 키 필요</span>'
      : '<span class="keytag free">바로 사용</span>';

  function cardHtml(app) {
    const cat = catOf(app);
    return `
        <article class="card" data-id="${escape(app.id)}">
          <div class="card__top c-${cat.color}">
            <span class="card__emoji" aria-hidden="true">${escape(app.emoji)}</span>
            <span class="card__cat">${escape(cat.label)}</span>
            ${app.mine ? '<span class="badge badge--mine">내 앱</span>' : ""}
            ${app.isNew ? '<span class="badge">NEW</span>' : ""}
          </div>
          <h3><button class="card__name" title="자세히 보기">${escape(app.name)}</button></h3>
          <p class="card__desc">${escape(app.desc)}</p>
          <div class="card__foot">
            ${keyTag(app)}
            ${
              hasUrl(app)
                ? `<a class="card__open" href="${escape(app.url)}" target="_blank" rel="noopener" aria-label="${escape(app.name)} 열기 (새 창)">열기</a>`
                : '<span class="card__open">준비 중</span>'
            }
          </div>
        </article>`;
  }

  function render() {
    const q = state.query.toLowerCase();
    const list = APP_LIST.filter(matches).sort(
      (a, b) => (q ? searchRank(a, q) - searchRank(b, q) : !!b.mine - !!a.mine) || catRank(a) - catRank(b)
    );
    empty.hidden = list.length > 0;
    renderLabels(list.length);

    grid.innerHTML = list.map(cardHtml).join("");
  }

  // 지금 키 조건에 앱이 없는 분류는 흐리게 표시하고, 무엇을 보고 있는지 알려줌
  function renderLabels(count) {
    const inKey = APP_LIST.filter(matchesKey);
    $$(".cat").forEach((el) => {
      const f = el.dataset.filter;
      const has = f === "mine" ? inKey.some((a) => a.mine) : inKey.some((a) => a.category === f);
      el.classList.toggle("is-empty", f !== "all" && !has);
    });
    $('.cat[data-filter="mine"]').hidden = !myApps.length;
    $("#exportMineBtn").hidden = !myApps.length;

    const conditions = [
      state.query && `‘${state.query}’ 검색`,
      state.filter === "mine" ? "내 앱" : state.filter !== "all" && CATEGORIES[state.filter].label,
      KEY_LABELS[state.key],
    ].filter(Boolean);
    $("#appTitle").innerHTML = `<b>${escape(conditions.join(" · ") || "전체 앱")}</b> ${count}개`;
    $("#resetBtn").hidden = !conditions.length;
  }

  // ---------- 등장 효과: 화면에 들어올 때 한 번 떠오름 ----------
  const watcher =
    "IntersectionObserver" in window
      ? new IntersectionObserver((entries) => {
          entries.filter((e) => e.isIntersecting).forEach((e, i) => {
            e.target.style.setProperty("--delay", `${Math.min(i, 5) * 0.1}s`);
            e.target.classList.add("is-in");
            watcher.unobserve(e.target);
            if (e.target.matches(".stats")) countUp();
          });
        }, { rootMargin: "0px 0px -6% 0px" })
      : null;
  const reveal = (els) =>
    els.forEach((el) => {
      if (!watcher) return el.classList.add("is-in");
      el.classList.add("reveal");
      watcher.observe(el);
    });

  // 수록 현황 숫자
  const STATS = { statAll: BASE_APPS.length, statFree: BASE_APPS.filter((a) => !a.needsKey).length };
  const showStats = (rate) =>
    Object.entries(STATS).forEach(([id, n]) => ($("#" + id).textContent = Math.round(n * rate)));
  function countUp() {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const start = performance.now();
    const tick = (now) => {
      const t = Math.min(Math.max((now - start) / 900, 0), 1);
      showStats(1 - (1 - t) ** 3);
      if (t < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  function setPressed(el, on) {
    el.classList.toggle("is-active", on);
    el.setAttribute("aria-pressed", on);
  }

  function setKey(key) {
    state.key = key;
    $$(".keyseg__btn").forEach((el) => setPressed(el, el.dataset.key === key));
    $("#keyNote").hidden = key !== "key";
    render();
    reveal($$(".card"));
  }

  function setFilter(filter, scroll = false) {
    state.filter = filter;
    $$(".cat").forEach((el) => setPressed(el, el.dataset.filter === filter));
    render();
    reveal($$(".card"));
    if (scroll) scrollToApps();
  }

  const scrollToApps = () => $("#apps").scrollIntoView({ block: "start" });

  function setQuery(query) {
    searchInput.value = query;
    state.query = query;
  }

  function resetAll() {
    setQuery("");
    setKey("all");
    setFilter("all");
  }

  function openModal(id) {
    const app = APP_LIST.find((a) => a.id === id);
    if (!app) return;
    const cat = catOf(app);
    modalBody.innerHTML = `
      <span class="card__emoji lg c-${cat.color}">${escape(app.emoji)}</span>
      <span class="pill t-${cat.color}">${escape(cat.label)}</span>
      ${
        app.needsKey
          ? '<p class="keynote">이 앱은 <b>Gemini API 키</b>가 필요해요. <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">키 발급받기 ↗</a></p>'
          : '<p class="keynote free">API 키 없이 바로 쓸 수 있어요.</p>'
      }
      <h3>${escape(app.name)}</h3>
      <p>${escape(app.desc)}</p>
      <div class="card__tags">${(app.tags || []).map((t) => `<span>#${escape(t)}</span>`).join("")}</div>
      <p class="muted">제작: ${escape(app.author)}</p>
      ${
        hasUrl(app)
          ? `<a class="btn" href="${escape(app.url)}" target="_blank" rel="noopener">앱 열기 ↗</a>`
          : `<span class="btn is-disabled">링크 준비 중</span>`
      }
      ${
        canShare(app)
          ? `<button class="btn btn--ghost" data-share data-share-url="${escape(app.url)}" data-share-title="${escape(app.name)}">이 앱 공유하기</button>`
          : ""
      }
      ${
        app.mine
          ? `<div class="mine-acts">
              <button class="btn btn--ghost btn--sm" data-mine="edit" data-id="${escape(app.id)}">수정</button>
              <button class="btn btn--danger btn--sm" data-mine="del" data-id="${escape(app.id)}">삭제</button>
            </div>`
          : ""
      }`;
    modal.showModal();
  }

  // API 키 필요 여부
  $$(".keyseg__btn").forEach((el) => el.addEventListener("click", () => setKey(el.dataset.key)));

  // 업무 분류 (목록을 내려 보던 중이면 목록 처음으로 올려 줌)
  $$(".cat").forEach((el) =>
    el.addEventListener("click", () => setFilter(el.dataset.filter, $("#apps").getBoundingClientRect().top < 0))
  );
  $$(".stat").forEach((el) =>
    el.addEventListener("click", () => {
      setQuery("");
      setKey(el.dataset.stat);
      setFilter("all", true);
    })
  );
  $("#resetBtn").addEventListener("click", resetAll);
  $("#homeLink").addEventListener("click", (e) => {
    e.preventDefault();
    resetAll();
    window.scrollTo({ top: 0 });
  });

  // ---------- 검색: 입력하는 동안 맞는 앱을 바로 열 수 있게 보여줌 ----------
  const panel = $("#searchPanel");
  const PANEL_MAX = 5;

  // 분류·키 조건과 상관없이 전체 앱에서 찾음
  function renderPanel() {
    const q = state.query.toLowerCase();
    panel.hidden = !q;
    if (!q) return;
    const hits = APP_LIST.filter((a) => textOf(a).includes(q)).sort((a, b) => searchRank(a, q) - searchRank(b, q));
    panel.innerHTML = hits.length
      ? hits
          .slice(0, PANEL_MAX)
          .map((app) => {
            const cat = catOf(app);
            const inner = `<span class="card__emoji c-${cat.color}" aria-hidden="true">${escape(app.emoji)}</span>
              <span><b>${escape(app.name)}</b><small>${escape(cat.label)}${app.needsKey ? " · API 키 필요" : ""}</small></span>`;
            return hasUrl(app)
              ? `<a class="search__item" href="${escape(app.url)}" target="_blank" rel="noopener">${inner}<span class="search__go">열기</span></a>`
              : `<div class="search__item">${inner}</div>`;
          })
          .join("") + `<button class="search__all" type="button">검색 결과 ${hits.length}개 모두 보기</button>`
      : `<p>‘${escape(state.query)}’에 맞는 앱이 없어요. 더 짧은 낱말로 찾아보세요.</p>`;
  }

  // 전체 앱에서 찾은 결과를 목록으로 보여줌
  function showResults(query) {
    setQuery(query);
    panel.hidden = true;
    setKey("all");
    setFilter("all", true);
  }

  searchInput.addEventListener("input", () => {
    state.query = searchInput.value.trim();
    render();
    renderPanel();
  });
  searchInput.addEventListener("focus", renderPanel);
  searchInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.isComposing) {
      searchInput.blur(); // 휴대폰 자판 닫기
      showResults(state.query);
    }
  });
  $("#search").addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      panel.hidden = true;
    } else if ((e.key === "ArrowDown" || e.key === "ArrowUp") && !panel.hidden && !e.isComposing) {
      const items = [searchInput, ...panel.querySelectorAll("a, button")];
      const next = items[items.indexOf(document.activeElement) + (e.key === "ArrowDown" ? 1 : -1)];
      e.preventDefault();
      if (next) next.focus();
    }
  });
  panel.addEventListener("click", (e) => {
    if (e.target.closest(".search__all")) showResults(state.query);
  });
  document.addEventListener("click", (e) => {
    if (!e.target.closest("#search")) panel.hidden = true;
  });
  $("#search").addEventListener("focusout", (e) => {
    if (e.relatedTarget && !e.relatedTarget.closest("#search")) panel.hidden = true;
  });
  $$(".quick button").forEach((el) => el.addEventListener("click", () => showResults(el.dataset.query)));
  $("#navSearchBtn").addEventListener("click", () => {
    window.scrollTo({ top: 0 });
    searchInput.focus({ preventScroll: true });
  });

  // 카드: ‘열기’는 앱으로 바로 이동, 나머지 부분은 자세히 보기
  grid.addEventListener("click", (e) => {
    if (e.target.closest("a.card__open")) return;
    const card = e.target.closest(".card");
    if (card) openModal(card.dataset.id);
  });
  modal.addEventListener("click", (e) => {
    if (e.target === modal) modal.close();
  });

  // 상단 메뉴: 지금 화면에 보이는 구역에 밑줄
  const spies = [...$$("#navMenu a")];
  function markSection() {
    const line = window.innerHeight * 0.5;
    const passed = spies.filter((a) => $("#" + a.dataset.spy).getBoundingClientRect().top <= line);
    const now = passed[passed.length - 1] || spies[0];
    spies.forEach((a) => {
      a.classList.toggle("is-current", a === now);
      if (a === now) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
  }
  markSection();

  // 스크롤 시 헤더 그림자 / 맨 위로 버튼
  const toTop = $("#toTop");
  window.addEventListener("scroll", () => {
    const y = window.scrollY;
    $("#nav").classList.toggle("is-scrolled", y > 10);
    markSection();
    toTop.classList.toggle("is-visible", y > 400);
  });
  toTop.addEventListener("click", () => window.scrollTo({ top: 0 }));

  // ---------- 내 앱 추가·수정·삭제 (심사 없이 이 브라우저에 바로 저장) ----------
  const myEditor = $("#myEditor");
  const myForm = $("#myForm");
  let editingId = null;

  $("#myCatSelect").innerHTML = catEntries
    .map(([k, c]) => `<option value="${k}">${escape(c.label)}</option>`)
    .join("");

  function persistMine() {
    if (!Store.saveMine(myApps)) alert("브라우저 저장소를 쓸 수 없어요. 시크릿 창이거나 저장이 막혀 있는지 확인해 주세요.");
    rebuildList();
    render();
  }

  function openMyEditor(app) {
    editingId = app ? app.id : null;
    $("#myFormTitle").textContent = app ? "내 앱 수정" : "내 앱 추가";
    myForm.reset();
    const v = app || { category: CAT_ORDER[CAT_ORDER.length - 1] };
    myForm.name.value = v.name || "";
    myForm.url.value = v.url || "";
    myForm.category.value = v.category;
    myForm.emoji.value = v.emoji || "";
    myForm.desc.value = v.desc || "";
    myForm.tags.value = (v.tags || []).join(", ");
    myForm.author.value = v.author || (myApps[0] && myApps[0].author) || "";
    myForm.needsKey.checked = !!v.needsKey;
    myEditor.showModal();
    myForm.name.focus();
  }

  myForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const url = myForm.url.value.trim();
    if (!/^https?:\/\//i.test(url)) {
      alert("앱 주소는 http:// 또는 https:// 로 시작해야 해요.");
      return;
    }
    const data = {
      name: myForm.name.value.trim(),
      category: myForm.category.value,
      needsKey: myForm.needsKey.checked,
      emoji: myForm.emoji.value.trim() || "📦",
      desc: myForm.desc.value.trim(),
      tags: myForm.tags.value.split(",").map((t) => t.trim().replace(/^#/, "")).filter(Boolean),
      author: myForm.author.value.trim(),
      url,
    };
    if (editingId) {
      const i = myApps.findIndex((a) => a.id === editingId);
      myApps[i] = { id: editingId, ...data };
    } else {
      myApps.unshift({ id: "my-" + Date.now().toString(36), ...data });
    }
    myEditor.close();
    persistMine();
    setQuery("");
    setKey("all");
    setFilter("mine", true);
  });
  $("#myCancelBtn").addEventListener("click", () => myEditor.close());
  myEditor.addEventListener("click", (e) => {
    if (e.target === myEditor) myEditor.close();
  });
  $("#addMyAppBtn").addEventListener("click", () => openMyEditor(null));

  // 상세 창의 수정/삭제 버튼
  modalBody.addEventListener("click", (e) => {
    const btn = e.target.closest("button[data-mine]");
    if (!btn) return;
    const app = myApps.find((a) => a.id === btn.dataset.id);
    if (!app) return;
    modal.close();
    if (btn.dataset.mine === "edit") {
      openMyEditor(app);
    } else if (confirm(`“${app.name}” 앱을 내 목록에서 삭제할까요?`)) {
      myApps = myApps.filter((a) => a.id !== app.id);
      persistMine();
      if (!myApps.length && state.filter === "mine") setFilter("all");
    }
  });

  // 다른 컴퓨터·브라우저로 옮길 수 있게 파일로 백업/불러오기
  $("#exportMineBtn").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(myApps, null, 2)], { type: "application/json;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "eduhub-my-apps.json";
    a.click();
    URL.revokeObjectURL(a.href);
  });
  $("#importMine").addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    try {
      const incoming = Store.parseFile(await file.text()).apps.filter((a) => a && a.name && a.url);
      const known = new Set(myApps.map((a) => a.id));
      const added = incoming
        .filter((a) => !known.has(a.id))
        .map((a) => ({
          ...a,
          id: String(a.id || "").startsWith("my-") ? a.id : "my-" + Math.random().toString(36).slice(2, 9),
          mine: undefined,
        }));
      myApps = [...added, ...myApps];
      persistMine();
      alert(`${added.length}개 앱을 내 목록에 추가했어요.`);
      if (added.length) setFilter("mine", true);
    } catch (err) {
      alert("불러오지 못했어요: " + err.message);
    } finally {
      e.target.value = "";
    }
  });

  $("#heroCount").textContent = `${BASE_APPS.length}개의 앱을 `;
  showStats(1);
  setFilter("all");
  reveal($$(".reveal:not(.card)"));
  // 처음에만 크게 떠오르고, 분류·검색으로 목록을 바꾼 뒤에는 빠르게
  $$(".cat, .keyseg__btn, .stat, .quick button, .search").forEach((el) =>
    el.addEventListener("pointerdown", () => grid.classList.add("is-quick"))
  );
})();

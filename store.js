// 관리 페이지에서 고친 앱 목록을 브라우저에 임시 저장하고, apps.js 파일로 내보내는 기능
const Store = (() => {
  const KEY = "eduhub-draft-v1";

  function load() {
    try {
      const raw = localStorage.getItem(KEY);
      if (!raw) return null;
      const data = JSON.parse(raw);
      return Array.isArray(data.apps) ? data : null;
    } catch {
      return null;
    }
  }

  // base: 저장할 때 apps.js에 있던 앱 id. 나중에 "그 뒤 새로 추가된 앱"과 "일부러 삭제한 앱"을 구분하는 기준
  function save(apps, owner) {
    try {
      const base = APPS.map((a) => a.id);
      localStorage.setItem(KEY, JSON.stringify({ apps, owner, base, savedAt: Date.now() }));
      return true;
    } catch {
      return false;
    }
  }

  function clear() {
    try {
      localStorage.removeItem(KEY);
    } catch {}
  }

  // base가 없는 옛 저장본용: base를 저장하기 전까지 apps.js에 추가된 앱을 추가된 순서대로 묶은 것.
  // 지난 기록이므로 앞으로 앱을 추가해도 고치지 않아도 됨
  const HISTORY = [
    [
      "teaching-plan", "cross-subject-quiz", "item-check", "cutoff-simulator", "essay-grader", "record-500",
      "record-250", "record-mate", "worksheet-typer", "interview-questions", "material-converter", "slide-script",
      "ocr-it", "examform-gen", "grade5", "report-gen", "textbook-selection", "textbook-certificate",
      "school-calendar", "smart-planner", "voca1800", "voca2500", "markitdown-studio", "slide-cleaner",
    ],
    ["style-polishing"],
    ["handwriting-ocr"],
    ["interview-lab"],
    ["form-revival"],
    ["handwriting-summarizer"],
    ["data-transition"],
    ["multi-inspection"],
    ["twin-item"],
  ];

  // 옛 저장본에 남아 있는 가장 최근 앱까지는 본 적이 있다고 봄 (그중 없는 앱은 삭제한 것).
  // 그보다 뒤에 추가된 앱은 삭제한 것인지 알 수 없으므로, 놓치지 않도록 새 앱으로 봄
  function guessBase(apps) {
    const ids = new Set(apps.map((a) => a.id));
    let newest = 0;
    HISTORY.forEach((group, i) => {
      if (group.some((id) => ids.has(id))) newest = i;
    });
    return HISTORY.slice(0, newest + 1).flat();
  }

  const urlKey = (app) => (/^https?:/i.test(app.url || "") ? app.url.trim().replace(/\/+$/, "").toLowerCase() : "");

  // 저장본의 수정·삭제·순서는 그대로 두고, 저장한 뒤 apps.js에 새로 추가된 앱만 끼워 넣음
  function mergeNew(draft) {
    const seen = new Set([...(Array.isArray(draft.base) ? draft.base : guessBase(draft.apps)), ...draft.apps.map((a) => a.id)]);
    const urls = new Set(draft.apps.map(urlKey).filter(Boolean)); // 관리 페이지에서 직접 추가해 둔 같은 앱
    const apps = [...draft.apps];
    APPS.forEach((app, i) => {
      if (seen.has(app.id) || urls.has(urlKey(app))) return;
      // apps.js에서 바로 앞에 있던 앱 뒤에 넣음
      let at = -1;
      for (let j = i - 1; j >= 0 && at < 0; j--) at = apps.findIndex((a) => a.id === APPS[j].id);
      apps.splice(at + 1, 0, app);
    });
    return apps;
  }

  // 사이트가 실제로 보여줄 목록: 임시 저장본이 있으면 그것(+ 그 뒤 추가된 앱), 없으면 apps.js
  function current() {
    const draft = load();
    return {
      apps: draft ? mergeNew(draft) : APPS,
      owner: draft && draft.owner ? draft.owner : MY_NAME,
      isDraft: !!draft,
    };
  }

  function toAppsJs(apps, owner) {
    const head = `// eduhub 앱 데이터 (관리 페이지에서 내보냄: ${new Date().toLocaleString("ko-KR")})
// 이 파일은 admin.html(앱 관리)에서 고친 뒤 내려받아 교체하는 것을 권장합니다.
// needsKey: true = Gemini API 키가 있어야 쓸 수 있는 앱 / false = 키 없이 바로 쓰는 앱
// category: ${Object.entries(CATEGORIES).map(([k, v]) => `${k}(${v.label})`).join(" | ")}
// url: 실제 앱 주소 ("#"이면 아직 연결 전)
`;
    return (
      head +
      `const MY_NAME = ${JSON.stringify(owner)};\n\n` +
      `const APPS = ${JSON.stringify(apps, null, 2)};\n\n` +
      `const CATEGORIES = ${JSON.stringify(CATEGORIES, null, 2)};\n`
    );
  }

  // 내보낸 apps.js 또는 JSON 파일에서 앱 목록 읽기
  function parseFile(text) {
    const trimmed = text.trim();
    if (trimmed.startsWith("[")) return { apps: JSON.parse(trimmed) };
    if (trimmed.startsWith("{")) return JSON.parse(trimmed);
    const apps = text.match(/const APPS = (\[[\s\S]*?\n\]);/);
    const owner = text.match(/const MY_NAME = (".*?");/);
    if (!apps) throw new Error("앱 목록을 찾지 못했어요. 관리 페이지에서 내보낸 파일인지 확인해 주세요.");
    return { apps: JSON.parse(apps[1]), owner: owner ? JSON.parse(owner[1]) : undefined };
  }

  // ---------- 내 앱: 선생님이 메인 화면에서 직접 추가한 앱 (심사 없이 이 브라우저에만 저장) ----------
  const MY_KEY = "eduhub-my-apps-v1";

  function loadMine() {
    try {
      const data = JSON.parse(localStorage.getItem(MY_KEY) || "[]");
      return Array.isArray(data) ? data : [];
    } catch {
      return [];
    }
  }

  function saveMine(apps) {
    try {
      localStorage.setItem(MY_KEY, JSON.stringify(apps));
      return true;
    } catch {
      return false;
    }
  }

  return { load, save, clear, current, toAppsJs, parseFile, loadMine, saveMine };
})();

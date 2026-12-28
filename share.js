// 공유: 휴대폰에서는 카카오톡·문자 등을 고르는 공유 창을 띄우고, PC에서는 링크를 복사
(() => {
  // 설치한 앱이나 미리보기 주소에서 눌러도 항상 정식 주소를 보냄 (index.html의 canonical)
  const SITE = { title: document.title, url: document.querySelector('link[rel="canonical"]').href };

  const toast = document.createElement("p");
  toast.className = "toast";
  toast.setAttribute("role", "status");
  document.body.append(toast);
  let timer;
  function notify(message) {
    // 상세 창이 열려 있으면 그 안에 넣어야 창 뒤로 가려지지 않음
    (document.querySelector("dialog[open]") || document.body).append(toast);
    toast.textContent = message;
    toast.classList.add("is-visible");
    clearTimeout(timer);
    timer = setTimeout(() => toast.classList.remove("is-visible"), 3500);
  }

  async function copy(url) {
    try {
      await navigator.clipboard.writeText(url);
      notify("링크를 복사했어요. 카카오톡 대화창에 붙여넣으세요.");
    } catch {
      prompt("아래 주소를 복사해 보내 주세요.", url);
    }
  }

  async function share(data) {
    // PC의 공유 창에는 카카오톡이 없는 경우가 많아 링크 복사가 더 확실함
    const touch = matchMedia("(pointer: coarse)").matches;
    if (!touch || !navigator.share) return copy(data.url);
    try {
      await navigator.share(data);
    } catch (err) {
      if (err.name !== "AbortError") copy(data.url); // 사용자가 닫은 경우는 그대로 둠
    }
  }

  // data-share-url이 있으면 그 앱을, 없으면 eduhub를 공유
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-share]");
    if (!btn) return;
    const { shareUrl, shareTitle } = btn.dataset;
    share(shareUrl ? { title: shareTitle, url: shareUrl } : SITE);
  });
})();

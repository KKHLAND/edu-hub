// 공유: 휴대폰에서는 카카오톡·문자 등을 고르는 공유 창을 띄우고, PC에서는 링크를 복사하고 안내 창을 띄움
(() => {
  // 설치한 앱이나 미리보기 주소에서 눌러도 항상 정식 주소를 보냄 (index.html의 canonical)
  const SITE = { title: document.title, url: document.querySelector('link[rel="canonical"]').href };

  const canSend = !!navigator.share;
  const dialog = document.createElement("dialog");
  dialog.className = "modal modal--share";
  dialog.setAttribute("aria-labelledby", "shareTitle");
  dialog.innerHTML = `
    <form method="dialog" class="modal__close-wrap"><button class="modal__close" aria-label="닫기">✕</button></form>
    <div class="modal__body">
      <h3 id="shareTitle">링크로 공유하기</h3>
      <p class="muted" id="shareName"></p>
      <input id="shareLink" readonly aria-label="공유할 링크" />
      <p id="shareStatus" role="status"></p>
      <button class="btn" type="button" id="shareCopy">링크 복사</button>
      ${canSend ? '<button class="btn btn--ghost" type="button" id="shareMore">다른 앱으로 보내기</button>' : ""}
    </div>`;
  document.body.append(dialog);
  const $ = (id) => dialog.querySelector("#" + id);
  const link = $("shareLink");
  let current = SITE;

  async function copy() {
    const { url } = current;
    let ok = false;
    try {
      await navigator.clipboard.writeText(url);
      ok = true;
    } catch {
      // 복사 권한이 막힌 브라우저: 예전 방식으로 한 번 더 시도
      link.select();
      ok = document.execCommand("copy");
    }
    if (url !== current.url) return; // 그사이 다른 앱을 공유하려고 다시 연 경우
    $("shareStatus").textContent = ok
      ? "링크를 복사했어요. 카카오톡 대화창에 붙여넣으세요."
      : "자동으로 복사하지 못했어요. 위 링크를 선택해 직접 복사해 주세요.";
    if (!ok) link.select();
  }

  // PC: 링크를 바로 복사하고, 무엇을 하면 되는지 창으로 계속 보여줌
  function openDialog() {
    $("shareName").textContent = current.title;
    $("shareStatus").textContent = "";
    link.value = current.url;
    if (!dialog.open) dialog.showModal();
    $("shareCopy").focus();
    copy();
  }

  async function send() {
    try {
      await navigator.share(current);
    } catch (err) {
      if (err.name !== "AbortError") openDialog(); // 사용자가 닫은 경우는 그대로 둠
    }
  }

  function share(data) {
    current = data;
    // 윈도우의 공유 창에는 카카오톡이 없는 경우가 많아, 터치 노트북이라도 링크 창을 보여줌
    const phone = matchMedia("(pointer: coarse)").matches && !/windows/i.test(navigator.userAgent);
    if (phone && canSend) send();
    else openDialog();
  }

  $("shareCopy").addEventListener("click", copy);
  if (canSend) $("shareMore").addEventListener("click", send);
  link.addEventListener("click", () => link.select());
  dialog.addEventListener("click", (e) => {
    if (e.target === dialog) dialog.close();
  });

  // data-share-url이 있으면 그 앱을, 없으면 eduhub를 공유
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-share]");
    if (!btn) return;
    const { shareUrl, shareTitle } = btn.dataset;
    share(shareUrl ? { title: shareTitle, url: shareUrl } : SITE);
  });
})();

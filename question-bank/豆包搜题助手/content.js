/* 豆包搜题助手：在 doubao.com 页面里读剪贴板，找到刷题页写入的提示词，
 * 自动填入豆包输入框并回车发送。
 *
 * 判据：文本以「请回答下面这道」开头、且包含「逐项解析」（由刷题页 questionText 生成）。
 * 只认这个格式，避免把无关剪贴板内容误发出去。
 *
 * 调试：页面里按 F12 → Console 看 [豆包搜题助手] 开头的日志；
 * 或粘贴内容后点页面右下角的「↻ 再试一次」按钮。 */
(() => {
  "use strict";

  const TAG = "[豆包搜题助手]";
  const MARK_HEAD = "请回答下面这道";
  const MARK_TAIL = "逐项解析";

  const log = (...a) => { try { console.log(TAG, ...a); } catch (e) {} };
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  function isPrompt(text) {
    return !!text && text.startsWith(MARK_HEAD) && text.includes(MARK_TAIL);
  }

  function isVisible(el) {
    if (!el || !el.isConnected) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 16 || r.height < 8) return false;
    const cs = getComputedStyle(el);
    return cs.visibility !== "hidden" && cs.display !== "none" && cs.opacity !== "0";
  }

  const EDITOR_SELECTOR = 'textarea, [contenteditable="true"], [contenteditable=""], [contenteditable="plaintext-only"], [role="textbox"], [role="combobox"], [data-testid="chat_input_input"]';

  function editorScore(el) {
    let s = 0;
    const cls = (el.className && String(el.className)) || "";
    if (/editor|input|textarea|chat-input|prompt|ask/i.test(cls)) s += 4;
    if (/textarea|textbox/i.test(el.id || "")) s += 2;
    if (/^(TEXTAREA)$/.test(el.tagName)) s += 3;
    if (el.isContentEditable) s += 2;
    if (el.getAttribute("aria-label") || el.getAttribute("placeholder")) s += 1;
    return s;
  }

  function findEditor() {
    const cands = [...document.querySelectorAll(EDITOR_SELECTOR)];
    let best = null, bestScore = 0;
    for (const el of cands) {
      if (!isVisible(el)) continue;
      const sc = editorScore(el);
      if (sc > bestScore) { bestScore = sc; best = el; }
    }
    return best;
  }

  async function waitForEditor(timeoutMs) {
    const t0 = performance.now();
    while (performance.now() - t0 < timeoutMs) {
      const el = findEditor();
      if (el) return el;
      await sleep(200);
    }
    return null;
  }

  function setNativeValue(el, value) {
    const proto = el instanceof HTMLTextAreaElement ? HTMLTextAreaElement.prototype
      : el instanceof HTMLInputElement ? HTMLInputElement.prototype
      : HTMLDivElement.prototype;
    const desc = Object.getOwnPropertyDescriptor(proto, "value");
    if (desc && desc.set) desc.set.call(el, value);
    else el.value = value;
    el.dispatchEvent(new Event("input", { bubbles: true }));
  }

  function sendEnter(el) {
    const ev = new KeyboardEvent("keydown", {
      key: "Enter", code: "Enter", keyCode: 13, which: 13,
      bubbles: true, cancelable: true, view: window
    });
    el.dispatchEvent(ev);
    const ev2 = new KeyboardEvent("keypress", {
      key: "Enter", code: "Enter", keyCode: 13, which: 13,
      bubbles: true, cancelable: true, view: window
    });
    el.dispatchEvent(ev2);
  }

  async function fillAndSend(editor, text) {
    editor.focus();
    editor.scrollIntoView({ block: "center" });
    await sleep(60);

    if (editor.isContentEditable) {
      // contenteditable：优先用 insertText，让富文本编辑器正常收稿
      try {
        document.execCommand("selectAll", false);
        document.execCommand("insertText", false, text);
      } catch (e) {}
      if (!editor.textContent || !editor.textContent.includes(MARK_TAIL)) {
        editor.textContent = text;
        editor.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
      }
    } else {
      setNativeValue(editor, text);
    }

    await sleep(150);
    sendEnter(editor);
    log("已发送；若没发出去，请把输入框里剩下没发的内容告诉我，我换一种发送方式");
  }

  /* 右下角小按钮：手动重试（粘贴完题目后点一下，或自动流程没跑起来时点一下） */
  let retryBtn = null;
  function showRetryHint(msg) {
    if (retryBtn) retryBtn.remove();
    retryBtn = document.createElement("div");
    retryBtn.id = "dbst-retry";
    retryBtn.textContent = "↻ 再试一次" + (msg ? "：" + msg : "");
    retryBtn.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:2147483647;background:#4f5bd5;color:#fff;font-size:12.5px;font-family:inherit;padding:8px 14px;border-radius:10px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.25);user-select:none";
    retryBtn.title = "把剪贴板里的题目再填一次并发送";
    retryBtn.addEventListener("click", () => { tryPaste(true); }, true);
    document.body.appendChild(retryBtn);
  }

  let busy = false;

  async function tryPaste(manual) {
    if (busy) return;
    busy = true;
    log("开始：读取剪贴板" + (manual ? "（手动重试）" : ""));
    try {
      if (!navigator.clipboard || !navigator.clipboard.readText) {
        log("浏览器不支持 navigator.clipboard.readText");
        showRetryHint("浏览器不支持读剪贴板");
        return;
      }
      let text = "";
      try {
        text = await navigator.clipboard.readText();
      } catch (e) {
        log("读剪贴板被拒:", e && e.name, e && e.message);
        showRetryHint("读剪贴板被拒，点一下页面再试");
        return;
      }
      if (!isPrompt(text)) {
        log("剪贴板内容不是刷题页的题目（开头 40 字：", text.slice(0, 40), "）");
        showRetryHint("剪贴板内容不是题目");
        return;
      }
      log("剪贴板 OK，开始找输入框");
      const editor = await waitForEditor(10000);
      if (!editor) {
        log("10 秒内没找到输入框");
        showRetryHint("没找到输入框，等页面加载完点一下");
        return;
      }
      log("找到输入框:", editor.tagName, editor.className, editor.getAttribute("data-testid") || "");
      await fillAndSend(editor, text);
      if (retryBtn) { retryBtn.remove(); retryBtn = null; }
    } finally {
      busy = false;
    }
  }

  /* 挂一个全局 API，方便在控制台手动排查 / 重试 */
  window.__doubaoQuizHelper = {
    tryPaste: () => tryPaste(true),
    version: "1.0.1",
  };
  window.addEventListener("load", () => setTimeout(() => tryPaste(false), 800));
  if (document.readyState === "complete") setTimeout(() => tryPaste(false), 800);
})();

/* DeepSeek 搜题助手：在 chat.deepseek.com 页面里读剪贴板，找到刷题页写入的提示词，
 * 自动填入 DeepSeek 输入框并点击发送按钮。
 *
 * 判据：文本以「请回答下面这道」开头、且包含「逐项解析」（由刷题页 questionText 生成）。
 * 只认这个格式，避免把无关剪贴板内容误发出去。
 *
 * 实测（2026-12-18，已登录 chat.deepseek.com）：
 *   - 输入框是 <textarea placeholder="给 DeepSeek 发送消息 ">（不是 contenteditable）
 *   - 发送按钮是输入框表单里最靠右的 div[role="button"].ds-button--primary（圆形，无 aria-label）
 *   - 用 HTMLTextAreaElement 原生 setter 赋值 + input 事件可被 React 接收；点击后 URL 变成 /a/chat/s/... 且输入框清空
 *
 * 调试：页面里按 F12 → Console 看 [DeepSeek搜题助手] 开头的日志；
 * 或点页面右下角的「↻ 再试一次」按钮。 */
(() => {
  "use strict";

  const TAG = "[DeepSeek搜题助手]";
  const MARK_HEAD = "请回答下面这道";
  const MARK_TAIL = "逐项解析";
  const VERSION = "1.0.0";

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

  /* 输入框：DeepSeek 是 textarea（placeholder 含「DeepSeek」）；兜底也认 contenteditable 形态（改版时） */
  const EDITOR_SELECTOR = [
    "textarea[placeholder*=\"DeepSeek\"]",
    "textarea",
    "form [contenteditable=\"true\"]",
    "[contenteditable=\"true\"][role=\"textbox\"]",
    "[contenteditable=\"true\"]",
  ].join(", ");

  function editorScore(el) {
    let s = 0;
    if (/^TEXTAREA$/.test(el.tagName)) s += 4;
    if (/DeepSeek/i.test(el.getAttribute("placeholder") || "")) s += 4;
    if (/textarea|input|prompt|chat/i.test(String(el.className || "") + (el.id || ""))) s += 3;
    if (el.isContentEditable) s += 2;
    if (el.getAttribute("aria-label")) s += 1;
    return s;
  }

  function findEditor() {
    let best = null, bestScore = 0;
    for (const el of document.querySelectorAll(EDITOR_SELECTOR)) {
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
      await sleep(150);
    }
    return null;
  }

  /* 发送按钮：输入框附近最靠右的 primary 圆形按钮。
   * 实测 DOM（2026-12-18，登录态）：页面没有 <form>，按钮是
   * <div role="button" class="ds-button ds-button--primary ds-button--filled ds-button--circle ...">，无 aria-label，
   * 位置在 textarea 右下角（截图里是圆形上箭头）。 */
  const SEND_SELECTOR = [
    "div[role=\"button\"].ds-button--primary",
    "button[type=\"submit\"]",
    "button[aria-label*=\"发送\"]",
    "button[aria-label*=\"send\" i]",
    "[role=\"button\"][aria-label*=\"发送\"]",
  ].join(", ");

  /* 在输入框附近找发送按钮：从 editor 往上爬若干层，直到能找到一个 maxHeight <= 240 的容器（输入区卡片），
   * 找不到就退回整个 document。 */
  function editorContainer(editor) {
    let p = editor && editor.parentElement;
    for (let i = 0; i < 10 && p; i++) {
      if (p.querySelector && p.querySelector(SEND_SELECTOR)) return p;
      p = p.parentElement;
    }
    return document;
  }

  function findSendButton(editor) {
    const scope = editorContainer(editor);
    const cands = [...scope.querySelectorAll(SEND_SELECTOR)].filter(isVisible);
    if (!cands.length) return null;
    // 多个 primary 时取直线距离输入框右下角最近的（发送按钮在输入框右下角）
    const er = editor ? editor.getBoundingClientRect() : null;
    if (er) {
      const tx = er.right, ty = er.bottom;
      cands.sort((a, b) => {
        const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        const da = Math.hypot((ra.x + ra.width / 2) - tx, (ra.y + ra.height / 2) - ty);
        const db = Math.hypot((rb.x + rb.width / 2) - tx, (rb.y + rb.height / 2) - ty);
        return da - db;
      });
    }
    return cands[0];
  }

  function isDisabled(el) {
    if (!el) return true;
    if (el.disabled) return true;
    if (el.getAttribute("aria-disabled") === "true") return true;
    // ds-button 的禁用态在 class 上：ds-button--disabled
    if (/ds-button--disabled|disabled/i.test(String(el.className || ""))) return true;
    return false;
  }

  /* 填入：textarea 用原生 value setter + input 事件（React 受控组件能接收）；
   * contenteditable 用 execCommand insertText。 */
  function fillEditor(editor, text) {
    editor.focus();
    try { editor.scrollIntoView({ block: "center" }); } catch (e) {}

    if (editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement) {
      const proto = editor instanceof HTMLTextAreaElement ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
      const desc = Object.getOwnPropertyDescriptor(proto, "value");
      if (desc && desc.set) desc.set.call(editor, text);
      else editor.value = text;
      editor.dispatchEvent(new Event("input", { bubbles: true }));
    } else {
      try {
        document.execCommand("selectAll", false);
        document.execCommand("insertText", false, text);
      } catch (e) {}
      if (!(editor.textContent || "").includes(MARK_TAIL)) {
        editor.textContent = text;
        editor.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
      }
    }
    const val = editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement ? editor.value : (editor.textContent || "");
    return val.includes(MARK_TAIL);
  }

  function clickElement(el) {
    try { el.scrollIntoView({ block: "center" }); } catch (e) {}
    const r = el.getBoundingClientRect();
    const opts = { bubbles: true, cancelable: true, view: window, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 };
    try { el.dispatchEvent(new PointerEvent("pointerdown", { ...opts, bubbles: true })); } catch (e) {}
    try { el.dispatchEvent(new MouseEvent("mousedown", opts)); } catch (e) {}
    try { el.dispatchEvent(new PointerEvent("pointerup", { ...opts })); } catch (e) {}
    try { el.dispatchEvent(new MouseEvent("mouseup", opts)); } catch (e) {}
    try { el.click(); } catch (e) {}
  }

  function keyEnter(el) {
    const ev = new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true, view: window });
    el.dispatchEvent(ev);
  }

  function valOf(editor) {
    if (!editor || !editor.isConnected) return "";
    return (editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement ? editor.value : editor.textContent) || "";
  }

  /* 发送是否成功：输入框清空（内容被提走）或 URL 变成 /a/chat/s/<id> */
  function sentOk(editor, hrefBefore) {
    const v = valOf(editor).trim();
    if (!v) return true;
    if (location.href !== hrefBefore && /\/a\/chat\/s\//.test(location.href)) return true;
    return !v.includes(MARK_TAIL);
  }

  function isEditorEmpty(editor) {
    return !valOf(editor).trim();
  }

  async function fillAndSend(text, quiet) {
    let editor = await waitForEditor(10000);
    if (!editor) {
      log("10 秒内没找到输入框");
      if (!quiet) showRetryHint("没找到输入框，等页面加载完点一下");
      return false;
    }
    log("找到输入框:", editor.tagName, String(editor.className || "").slice(0, 60), editor.getAttribute("placeholder") || "");
    await sleep(250);

    let filled = fillEditor(editor, text);
    if (!filled) {
      await sleep(300);
      editor = findEditor() || editor;
      filled = fillEditor(editor, text);
    }
    if (!filled) {
      log("输入框没有接收文本");
      if (!quiet) showRetryHint("输入框没吃进内容，点一下重试");
      return false;
    }
    log("已填入，等发送按钮可用");

    let btn = null;
    const t0 = performance.now();
    while (performance.now() - t0 < 5000) {
      btn = findSendButton(editor);
      if (btn && !isDisabled(btn)) break;
      await sleep(120);
    }
    if (!btn) {
      log("找不到发送按钮，尝试 Enter");
      keyEnter(editor);
      await sleep(1500);
      if (sentOk(editor, location.href)) { log("Enter 发送成功"); return true; }
      if (!quiet) showRetryHint("找不到发送按钮，点一下重试");
      return false;
    }

    const hrefBefore = location.href;
    log("点击发送按钮:", String(btn.className || "").slice(0, 60));
    clickElement(btn);

    for (let i = 0; i < 25; i++) {
      await sleep(200);
      if (sentOk(editor, hrefBefore)) { log("发送成功，URL:", location.href.slice(0, 80)); return true; }
      const cur = findEditor();
      if (cur && cur !== editor) editor = cur;
    }
    // 发送按钮点了没反应 → 点一次没生效时兜底 Enter
    log("发送按钮点击后输入框没清空，尝试 Enter");
    keyEnter(editor);
    await sleep(1500);
    if (sentOk(editor, hrefBefore)) { log("Enter 发送成功"); return true; }
    log("发送失败");
    if (!quiet) showRetryHint("内容已填入但发送失败，点一下重试");
    return false;
  }

  /* 右下角小按钮：手动重试 */
  let retryBtn = null;
  function showRetryHint(msg) {
    if (retryBtn) retryBtn.remove();
    retryBtn = document.createElement("div");
    retryBtn.id = "dsts-retry";
    retryBtn.textContent = "↻ 再试一次" + (msg ? "：" + msg : "");
    retryBtn.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:2147483647;background:#4d6bfe;color:#fff;font-size:12.5px;font-family:inherit;padding:8px 14px;border-radius:10px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.25);user-select:none";
    retryBtn.title = "把剪贴板里的题目再填一次并发送";
    retryBtn.addEventListener("click", () => { tryPaste(true); }, true);
    document.body.appendChild(retryBtn);
  }

  let busy = false;
  let autoDone = false;

  async function readClip() {
    if (!navigator.clipboard || !navigator.clipboard.readText) return null;
    try {
      return await navigator.clipboard.readText();
    } catch (e) {
      log("读剪贴板被拒:", e && e.name, e && e.message);
      return null;
    }
  }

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
      const text = await readClip();
      if (text === null) { showRetryHint("读剪贴板被拒，点一下页面再试"); return; }
      if (!isPrompt(text)) {
        log("剪贴板内容不是刷题页的题目（开头 40 字：", text.slice(0, 40), "）");
        showRetryHint("剪贴板内容不是题目");
        return;
      }
      log("剪贴板 OK，开始找输入框");
      const ok = await fillAndSend(text);
      if (ok) {
        autoDone = true;
        if (retryBtn) { retryBtn.remove(); retryBtn = null; }
      }
    } finally {
      busy = false;
    }
  }

  /* 自动流程：新标签页打开时内容脚本可能抢跑（剪贴板还没写进去/页面还没渲染完），
   * 轮询 30 秒：剪贴板是题目 + 输入框在 → 填入并发送。 */
  async function autoLoop() {
    log("自动流程启动，轮询 30 秒");
    const start = performance.now();
    let announced = false;
    while (performance.now() - start < 30000) {
      if (autoDone || busy) { await sleep(400); continue; }
      const text = await readClip();
      if (text !== null && isPrompt(text)) {
        if (!announced) { announced = true; log("自动流程：检测到剪贴板里的题目"); }
        const ed = findEditor();
        if (ed) {
          busy = true;
          try {
            const ok = await fillAndSend(text, true);
            if (ok) { autoDone = true; log("自动流程完成"); if (retryBtn) { retryBtn.remove(); retryBtn = null; } return; }
          } finally { busy = false; }
        }
      }
      await sleep(400);
    }
    log("自动流程超时（30 秒）");
  }

  window.__deepseekQuizHelper = {
    tryPaste: () => tryPaste(true),
    findEditor,
    findSendButton,
    version: VERSION,
  };
  window.addEventListener("load", () => setTimeout(() => autoLoop(), 800));
  if (document.readyState === "complete") setTimeout(() => autoLoop(), 800);
})();

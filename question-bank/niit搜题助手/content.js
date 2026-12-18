/* NIIT 搜题助手（合并版）：在豆包 / DeepSeek 页面里读剪贴板，找到刷题页写入的提示词，
 * 自动填入输入框并点击发送。一个扩展同时管两个站点。
 *
 * 判据：文本以「请回答下面这道」开头、且包含「逐项解析」（由刷题页 questionText 生成）。
 * 只认这个格式，避免把无关剪贴板内容误发出去。
 *
 * 每站点实现差异：
 *   豆包  www.doubao.com/chat/ —— 输入框是 tiptap ProseMirror(contenteditable)，
 *        发送按钮 [data-testid="chat_input_send_button"]，Enter 只换行不发送。
 *   DeepSeek chat.deepseek.com —— 输入框是 <textarea placeholder="给 DeepSeek 发送消息 ">，
 *        发送按钮是 div[role=button].ds-button--primary（无 form，无 aria-label），URL 变 /a/chat/s/ 即已发。
 *
 * 调试：页面里按 F12 → Console 看 [NIIT搜题助手] 开头的日志；
 * 或点页面右下角的「↻ 再试一次」按钮。 */
(() => {
  "use strict";

  const TAG = "[NIIT搜题助手]";
  const MARK_HEAD = "请回答下面这道";
  const MARK_TAIL = "逐项解析";
  const VERSION = "1.0.0";
  /* 没装扩展时刷题页会用 DeepSeek 的兜底 URL（?q=…&autosend=1）自动发送；那种页面如果剪贴板里
   * 还是同一道题，内容脚本再自动填一次就会重复发送 → 这种 URL 进来的页面跳过剪贴板自动流程
   * （手动点「↻ 再试一次」仍可用）。正常装扩展的路径用的是不带参数的聊天首页，不受影响。 */
  const URL_AUTOSEND = /[?&]autosend=1(&|$)/.test(location.search);

  const log = (...a) => { try { console.log(TAG, ...a); } catch (e) {} };
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  const IS_DEEPSEEK = /(^|\.)deepseek\.com$/i.test(location.hostname);
  const IS_DOUBAO = /(^|\.)doubao\.com$/i.test(location.hostname);
  const SITE = IS_DEEPSEEK ? "deepseek" : (IS_DOUBAO ? "doubao" : "unknown");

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

  /* ===================== 站点适配 ===================== */

  /* 输入框候选（豆包把 ProseMirror 放前；DeepSeek 是 textarea） */
  const EDITOR_SELECTOR = [
    ".tiptap.ProseMirror[contenteditable]",
    ".ProseMirror[contenteditable]",
    "textarea[placeholder*=\"DeepSeek\"]",
    "textarea",
    "[contenteditable=\"true\"][role=\"textbox\"]",
    "[contenteditable=\"true\"]",
    "[contenteditable=\"\"]",
    "[contenteditable=\"plaintext-only\"]",
    "[role=\"textbox\"]",
    "[role=\"combobox\"]",
    "[data-testid=\"chat_input_input\"]",
  ].join(", ");

  /* 发送按钮候选 */
  const SEND_SELECTOR = [
    // 豆包
    "[data-testid=\"chat_input_send_button\"]",
    "button[aria-label=\"发送\"]",
    "[role=\"button\"][aria-label=\"发送\"]",
    "button[aria-label=\"Send\"]",
    // DeepSeek
    "div[role=\"button\"].ds-button--primary",
    "form button[type=\"submit\"]",
    "form button[aria-label*=\"发送\"]",
  ].join(", ");

  function editorScore(el) {
    let s = 0;
    const cls = (el.className && String(el.className)) || "";
    if (/tiptap|ProseMirror/i.test(cls)) s += 6;
    if (/^TEXTAREA$/.test(el.tagName)) s += 5;
    if (/DeepSeek/i.test(el.getAttribute("placeholder") || "")) s += 4;
    if (/editor|input|textarea|chat-input|prompt|ask/i.test(cls)) s += 3;
    if (el.isContentEditable) s += 2;
    if (el.getAttribute("aria-label") || el.getAttribute("placeholder")) s += 1;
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

  function findSendButton(editor) {
    let cands = [...document.querySelectorAll(SEND_SELECTOR)].filter(isVisible);
    if (!cands.length) return null;
    if (IS_DEEPSEEK) {
      // DeepSeek：取距离输入框右下角最近的 primary（页面没有 form，靠距离）
      const er = editor ? editor.getBoundingClientRect() : null;
      if (er) {
        const tx = er.right, ty = er.bottom;
        cands.sort((a, b) => {
          const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
          return Math.hypot(ra.x + ra.width / 2 - tx, ra.y + ra.height / 2 - ty) - Math.hypot(rb.x + rb.width / 2 - tx, rb.y + rb.height / 2 - ty);
        });
      }
      return cands[0];
    }
    return cands[0];
  }

  function isSendDisabled(el) {
    if (!el) return true;
    if (el.disabled || el.getAttribute("aria-disabled") === "true") return true;
    if (/ds-button--disabled|disabled/i.test(String(el.className || ""))) return true;
    return false;
  }

  /* ===================== 填 / 发 通用动作 ===================== */

  function valOf(editor) {
    if (!editor || !editor.isConnected) return "";
    return (editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement ? editor.value : editor.textContent) || "";
  }

  function fillEditor(editor, text) {
    editor.focus();
    try { editor.scrollIntoView({ block: "center" }); } catch (e) {}
    if (editor.isContentEditable) {
      try {
        document.execCommand("selectAll", false);
        document.execCommand("insertText", false, text);
      } catch (e) {}
      if (!(editor.textContent || "").includes(MARK_TAIL)) setNativeValue(editor, text);
    } else {
      setNativeValue(editor, text);
    }
    return valOf(editor).includes(MARK_TAIL);
  }

  function setNativeValue(el, value) {
    const proto = el instanceof HTMLTextAreaElement ? HTMLTextAreaElement.prototype
      : el instanceof HTMLInputElement ? HTMLInputElement.prototype : null;
    if (proto) {
      const desc = Object.getOwnPropertyDescriptor(proto, "value");
      if (desc && desc.set) desc.set.call(el, value);
      else el.value = value;
      el.dispatchEvent(new Event("input", { bubbles: true }));
      return;
    }
    el.textContent = value;
    el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: value }));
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

  /* 发送成功的判定：输入框里的内容被提走（清空），或 DeepSeek URL 变成 /a/chat/s/<id> */
  function isSent(editor, hrefBefore) {
    const v = valOf(editor).trim();
    if (!v) return true;
    if (IS_DEEPSEEK && location.href !== hrefBefore && /\/a\/chat\/s\//.test(location.href)) return true;
    return !v.includes(MARK_TAIL);
  }

  /* ===================== 主流程 ===================== */

  async function fillAndSend(text, quiet) {
    let editor = await waitForEditor(10000);
    if (!editor) {
      log("10 秒内没找到输入框");
      if (!quiet) showRetryHint("没找到输入框，等页面加载完点一下");
      return false;
    }
    log("找到输入框:", editor.tagName, String(editor.className || "").slice(0, 60), editor.getAttribute("placeholder") || editor.getAttribute("data-testid") || "");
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
    log("已填入，等发送按钮出现");

    let btn = null;
    const t0 = performance.now();
    while (performance.now() - t0 < 5000) {
      btn = findSendButton(editor);
      if (btn && !isSendDisabled(btn)) break;
      await sleep(120);
    }
    if (!btn || isSendDisabled(btn)) {
      log("发送按钮不可用，尝试 Enter");
      keyEnter(editor);
      await sleep(1200);
      if (isSent(editor, location.href)) { log("Enter 发送成功"); return true; }
      if (!quiet) showRetryHint("发送按钮不可用，点一下重试");
      return false;
    }

    const hrefBefore = location.href;
    log("点击发送按钮:", (btn.getAttribute("data-testid") || btn.getAttribute("aria-label") || "") + " " + String(btn.className || "").slice(0, 60));
    clickElement(btn);

    for (let i = 0; i < 30; i++) {
      await sleep(200);
      if (isSent(editor, hrefBefore)) { log("发送成功"); return true; }
      const cur = findEditor();
      if (cur && cur !== editor) editor = cur;
    }
    log("发送按钮点击后输入框没清空，尝试 Enter");
    keyEnter(editor);
    await sleep(1500);
    if (isSent(editor, hrefBefore)) { log("Enter 发送成功"); return true; }
    log("发送失败");
    if (!quiet) showRetryHint("内容已填入但发送失败，点一下重试");
    return false;
  }

  /* 右下角小按钮：手动重试 */
  let retryBtn = null;
  function showRetryHint(msg) {
    if (retryBtn) retryBtn.remove();
    retryBtn = document.createElement("div");
    retryBtn.id = "niitst-retry";
    retryBtn.textContent = "↻ 再试一次" + (msg ? "：" + msg : "");
    retryBtn.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:2147483647;background:#4f5bd5;color:#fff;font-size:12.5px;font-family:inherit;padding:8px 14px;border-radius:10px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.25);user-select:none";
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

  /* 发完通知后台记一下（后台按站点记「最近题目微信/内容」，刷题页靠它判断要不要新开标签） */
  function reportDone(text) {
    try {
      if (typeof chrome !== "undefined" && chrome.runtime && chrome.runtime.sendMessage) {
        chrome.runtime.sendMessage({ type: "niit-answered", site: SITE, text: text.slice(0, 200), at: Date.now() }, () => { void chrome.runtime.lastError; });
      }
    } catch (e) {}
  }

  async function tryPaste(manual) {
    if (busy) return;
    busy = true;
    log("开始：读取剪贴板" + (manual ? "（手动重试）" : "") + " [" + SITE + "]");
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
        reportDone(text);
      }
    } finally {
      busy = false;
    }
  }

  /* 自动流程：新开的标签页内容脚本可能抢跑（剪贴板还没写进去 / 页面还没渲染完），
   * 轮询 30 秒：剪贴板是题目 + 输入框在 → 填入并发送。 */
  async function autoLoop() {
    log("自动流程启动，轮询 30 秒 [" + SITE + "] " + location.href.slice(0, 60));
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
            if (ok) {
              autoDone = true;
              reportDone(text);
              log("自动流程完成");
              if (retryBtn) { retryBtn.remove(); retryBtn = null; }
              return;
            }
          } finally { busy = false; }
        }
      }
      await sleep(400);
    }
    log("自动流程超时（30 秒）");
  }

  window.__niitQuizHelper = {
    tryPaste: () => tryPaste(true),
    findEditor,
    findSendButton,
    site: SITE,
    version: VERSION,
  };
  let autoStarted = false;
  function startAuto() {
    if (autoStarted) return;
    autoStarted = true;
    if (URL_AUTOSEND) { log("URL 自带 autosend → 跳过剪贴板自动流程（避免重复发送）"); return; }
    autoLoop();
  }
  window.addEventListener("load", () => setTimeout(startAuto, 800));
  if (document.readyState === "complete") setTimeout(startAuto, 800);
})();

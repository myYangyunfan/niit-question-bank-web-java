/* 豆包搜题助手：在 doubao.com 页面里读剪贴板，找到刷题页写入的提示词，
 * 自动填入豆包输入框并点击发送。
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
  const VERSION = "1.0.2";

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

  /* 豆包真实输入框是 tiptap ProseMirror：<div contenteditable="true" class="tiptap ProseMirror">
   * 页面上没有 textarea。选择器把 ProseMirror 放前面，再兼容其它形态。 */
  const EDITOR_SELECTOR = [
    ".tiptap.ProseMirror[contenteditable]",
    ".ProseMirror[contenteditable]",
    "[contenteditable=\"true\"][role=\"textbox\"]",
    "[contenteditable=\"true\"]",
    "[contenteditable=\"\"]",
    "[contenteditable=\"plaintext-only\"]",
    "textarea",
    "[role=\"textbox\"]",
    "[role=\"combobox\"]",
    "[data-testid=\"chat_input_input\"]",
  ].join(", ");

  /* 发送按钮：真实按钮带 data-testid="chat_input_send_button" + aria-label="发送"。
   * 注意：键盘 Enter 在 ProseMirror 上会被落成换行（defaultPrevented=true 但不会发），
   * 所以必须点发送按钮，不能只派发 Enter。 */
  const SEND_SELECTOR = [
    "[data-testid=\"chat_input_send_button\"]",
    "button[aria-label=\"发送\"]",
    "[role=\"button\"][aria-label=\"发送\"]",
    "button[aria-label=\"Send\"]",
  ].join(", ");

  function editorScore(el) {
    let s = 0;
    const cls = (el.className && String(el.className)) || "";
    if (/tiptap|ProseMirror/i.test(cls)) s += 6;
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
      : null;
    if (proto) {
      const desc = Object.getOwnPropertyDescriptor(proto, "value");
      if (desc && desc.set) desc.set.call(el, value);
      else el.value = value;
      el.dispatchEvent(new Event("input", { bubbles: true }));
      return;
    }
    // 兜底：contenteditable
    el.textContent = value;
    el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: value }));
  }

  /* 把文本填进输入框。返回 { editor, filled }，filled 表示输入框里确实有了识别标记。
   * 注意：ProseMirror 在 Vue/React 受控组件里，直接改 textContent 不会同步状态，
   * 必须走 execCommand("insertText") 触发行内输入管线。 */
  function fillEditor(editor, text) {
    editor.focus();
    try { editor.scrollIntoView({ block: "center" }); } catch (e) {}

    if (editor.isContentEditable) {
      try {
        document.execCommand("selectAll", false);
        document.execCommand("insertText", false, text);
      } catch (e) {}
      // 校验并兜底
      if (!editor.textContent || !editor.textContent.includes(MARK_TAIL)) {
        setNativeValue(editor, text);
      }
    } else {
      setNativeValue(editor, text);
    }
    return editor.textContent.includes(MARK_TAIL) || (editor.value || "").includes(MARK_TAIL);
  }

  function findSendButton() {
    for (const el of document.querySelectorAll(SEND_SELECTOR)) {
      if (isVisible(el)) return el;
    }
    return null;
  }

  /* 点击发送：用 PointerEvent/click 组合，React 合成事件能收到。
   * 发出去的特征：输入框清空。 */
  function clickSend(btn) {
    try { btn.scrollIntoView({ block: "center" }); } catch (e) {}
    const r = btn.getBoundingClientRect();
    const opts = { bubbles: true, cancelable: true, view: window, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 };
    try { btn.dispatchEvent(new PointerEvent("pointerdown", { ...opts, bubbles: true })); } catch (e) {}
    try { btn.dispatchEvent(new MouseEvent("mousedown", opts)); } catch (e) {}
    try { btn.dispatchEvent(new PointerEvent("pointerup", { ...opts })); } catch (e) {}
    try { btn.dispatchEvent(new MouseEvent("mouseup", opts)); } catch (e) {}
    try { btn.click(); } catch (e) {}
  }

  function keyEnter(el) {
    const ev = new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, which: 13, bubbles: true, cancelable: true, view: window });
    el.dispatchEvent(ev);
  }

  function isEditorEmpty(editor) {
    if (!editor || !editor.isConnected) return true;
    const t = (editor.textContent || "").trim();
    return t === "" || !t.includes(MARK_TAIL);
  }

  async function fillAndSend(text, quiet) {
    let editor = await waitForEditor(10000);
    if (!editor) {
      log("10 秒内没找到输入框");
      if (!quiet) showRetryHint("没找到输入框，等页面加载完点一下");
      return false;
    }
    log("找到输入框:", editor.tagName, String(editor.className || "").slice(0, 60), editor.getAttribute("data-testid") || "");
    await sleep(300); // 等页面把编辑器和发送按钮都渲染出来

    let filled = fillEditor(editor, text);
    if (!filled) {
      // 输入框可能被重渲染过，重新找一次再填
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

    // 等发送按钮出现并变得可点（有内容后按钮才启用）
    let btn = null;
    const t0 = performance.now();
    while (performance.now() - t0 < 5000) {
      btn = findSendButton();
      if (btn && !btn.disabled && btn.getAttribute("aria-disabled") !== "true") break;
      await sleep(120);
    }
    if (!btn || btn.disabled || btn.getAttribute("aria-disabled") === "true") {
      log("发送按钮不可用，尝试 Enter");
      keyEnter(editor);
      await sleep(1200);
      if (isEditorEmpty(editor)) { log("Enter 发送成功"); return true; }
      if (!quiet) showRetryHint("发送按钮不可用，点一下重试");
      return false;
    }

    log("点击发送按钮:", btn.getAttribute("data-testid"), btn.getAttribute("aria-label"));
    clickSend(btn);

    // 验证：输入框清空 = 消息已发出
    for (let i = 0; i < 30; i++) {
      await sleep(200);
      if (isEditorEmpty(editor)) { log("发送成功"); return true; }
      // 编辑器节点可能被替换
      const cur = findEditor();
      if (cur && cur !== editor) { editor = cur; }
    }
    // 按钮点一次没反应 → Enter 兜底
    log("发送按钮点击后输入框没清空，尝试 Enter");
    keyEnter(editor);
    await sleep(1500);
    if (isEditorEmpty(editor)) { log("Enter 发送成功"); return true; }
    log("发送失败");
    if (!quiet) showRetryHint("内容已填入但发送失败，点一下重试");
    return false;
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
  /* 读剪贴板。headless 下 readText 可能抛 NotAllowedError；
   * 返回 null 表示被拒（不是「内容不是题目」）。 */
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
      if (text === null) {
        showRetryHint("读剪贴板被拒，点一下页面再试");
        return;
      }
      if (!isPrompt(text)) {
        log("剪贴板内容不是刷题页的题目（开头 40 字：", text.slice(0, 40), "）");
        showRetryHint("剪贴板内容不是题目");
        return;
      }
      log("剪贴板 OK，开始找输入框");
      const ok = await fillAndSend(text);
      if (ok && retryBtn) { retryBtn.remove(); retryBtn = null; }
    } finally {
      busy = false;
    }
  }

  /* 自动流程：豆包标签页是刚打开的，内容脚本可能在页面渲染完成前就跑了。
   * 这里按「剪贴板 → 输入框 → 发送」轮询 30 秒，避免只试一次就放弃。 */
  async function autoLoop() {
    log("自动流程启动，轮询 30 秒");
    const start = performance.now();
    let announced = false;
    while (performance.now() - start < 30000) {
      if (isAutoDone || busy) { await sleep(400); continue; }
      const text = await readClip();
      if (text !== null && isPrompt(text)) {
        if (!announced) { announced = true; log("自动流程：检测到剪贴板里的题目"); }
        const ed = findEditor();
        if (ed) {
          busy = true;
          try {
            const ok = await fillAndSend(text, true);
            if (ok) {
              isAutoDone = true;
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

  let isAutoDone = false;

  /* 挂一个全局 API，方便在控制台手动排查 / 重试 */
  window.__doubaoQuizHelper = {
    tryPaste: () => tryPaste(true),
    findEditor,
    findSendButton,
    version: VERSION,
  };
  window.addEventListener("load", () => setTimeout(() => autoLoop(), 800));
  if (document.readyState === "complete") setTimeout(() => autoLoop(), 800);
})();

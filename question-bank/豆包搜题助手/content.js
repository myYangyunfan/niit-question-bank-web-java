/* 豆包搜题助手：在 doubao.com 页面里读剪贴板，找到刷题页写入的提示词，
 * 自动填入豆包输入框并回车发送。
 *
 * 判据：文本以「请回答下面这道」开头、且包含「逐项解析」（由刷题页 questionText 生成）。
 * 只认这个格式，避免把无关剪贴板内容误发出去。 */
(() => {
  "use strict";

  const MARK_HEAD = "请回答下面这道";
  const MARK_TAIL = "逐项解析";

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

    await sleep(120);
    sendEnter(editor);
  }

  let prompted = false;

  async function tryPaste() {
    if (prompted) return;
    if (!navigator.clipboard || !navigator.clipboard.readText) return;
    let text = "";
    try { text = await navigator.clipboard.readText(); } catch (e) {
      if (e && e.name === "NotAllowedError" && !prompted) {
        // 浏览器要求用户手势授权读剪贴板：给个提示，用户点一下页面后再试
        prompted = true;
        const tip = document.createElement("div");
        tip.textContent = "豆包搜题助手：点一下页面任意位置，自动填入剪贴板里的题目";
        tip.style.cssText = "position:fixed;left:50%;top:16px;transform:translateX(-50%);z-index:2147483647;background:#4f5bd5;color:#fff;font-size:13px;padding:8px 14px;border-radius:10px;box-shadow:0 6px 20px rgba(0,0,0,.2);";
        document.body.appendChild(tip);
        const once = () => {
          tip.remove();
          document.removeEventListener("pointerdown", once, true);
          prompted = false;
          tryPaste();
        };
        document.addEventListener("pointerdown", once, true);
      }
      return;
    }
    if (!isPrompt(text)) return;
    const editor = await waitForEditor(8000);
    if (!editor) return;
    await fillAndSend(editor, text);
  }

  window.addEventListener("load", () => setTimeout(tryPaste, 800));
  if (document.readyState === "complete") setTimeout(tryPaste, 800);
})();

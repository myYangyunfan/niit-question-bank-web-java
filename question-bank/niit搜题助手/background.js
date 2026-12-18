/* NIIT 搜题助手 · 后台：
 * 1) 刷题页点「豆包搜题 / DeepSeek」时调它：已经在同站点的标签 → 直接在那个标签里打开题目，
 *    不新开标签；没有同站点标签 → created:false，让刷题页自己 window.open 新标签。
 * 2) 记录每个站点最近一次成功发送的题目（chrome.storage.session）用于去重/兜底。
 *
 * 「不新开标签」的实现：
 *   - DeepSeek：chrome.tabs.update(tabId, { url: 'https://chat.deepseek.com/?q=…&autosend=1&source=landing' })
 *     → 该标签刷新后网页自己读 ?q= 自动发送（登录态）。
 *   - 豆包：chrome.tabs.update(tabId, { url: 'https://www.doubao.com/chat/' })
 *     → 刷新后 content.js 在页面里读剪贴板 → 自动填入并点击发送。 */

const sites = {
  doubao: { match: /^https:\/\/(www\.)?doubao\.com\//i, url: "https://www.doubao.com/chat/" },
  deepseek: { match: /^https:\/\/chat\.deepseek\.com\//i, base: "https://chat.deepseek.com/" },
};

function deepseekUrl(text) {
  return "https://chat.deepseek.com/?q=" + encodeURIComponent(text || "") + "&autosend=1&source=landing";
}

/* 找到同站点标签（优先已激活的、次之最近访问的）；没有返回 null。 */
async function findSiteTab(site) {
  const s = sites[site];
  if (!s) return null;
  let tabs = [];
  try { tabs = await chrome.tabs.query({}); } catch (e) { return null; }
  const hits = tabs.filter(t => s.match.test(t.url || "") && !t.discarded);
  if (!hits.length) return null;
  hits.sort((a, b) => (b.active ? 1 : 0) - (a.active ? 1 : 0) || (b.lastAccessed || 0) - (a.lastAccessed || 0));
  return hits[0];
}

async function setRecent(site, text, at) {
  try {
    const key = "niit:recent:" + site;
    await chrome.storage.session.set({ [key]: { text: (text || "").slice(0, 200), at: at || Date.now() } });
  } catch (e) {}
}

async function getRecent(site) {
  try {
    const key = "niit:recent:" + site;
    const r = await chrome.storage.session.get(key);
    return r[key] || null;
  } catch (e) { return null; }
}

/* 复用同站点标签：激活它 → 在它里面打开题目地址 → 返回 {tabId, windowId}。 */
async function reuseTab(site, text) {
  const tab = await findSiteTab(site);
  if (!tab) return null;
  try { await chrome.tabs.update(tab.id, { active: true }); } catch (e) {}
  try { if (tab.windowId != null) await chrome.windows.update(tab.windowId, { focused: true }); } catch (e) {}
  const target = site === "deepseek" ? deepseekUrl(text) : sites.doubao.url;
  try {
    // 同一 URL 刷新也能触发 content.js 重新读剪贴板；用 {url} 会整页重新加载
    await chrome.tabs.update(tab.id, { url: target });
  } catch (e) {}
  return { tabId: tab.id, windowId: tab.windowId, url: target };
}

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  (async () => {
    if (!msg || !msg.type) { sendResponse({ ok: false }); return; }
    if (msg.type === "niit-open") {
      const site = msg.site;
      if (!sites[site]) { sendResponse({ ok: false, error: "unknown site" }); return; }
      if (msg.text) await setRecent(site, msg.text, Date.now());
      const hit = await reuseTab(site, msg.text || "");
      sendResponse(hit ? { ok: true, reused: true, ...hit } : { ok: true, reused: false });
      return;
    }
    if (msg.type === "niit-answered") {
      if (sites[msg.site] && msg.text) await setRecent(msg.site, msg.text, msg.at || Date.now());
      sendResponse({ ok: true });
      return;
    }
    if (msg.type === "niit-recent") {
      sendResponse({ ok: true, recent: await getRecent(msg.site) });
      return;
    }
    sendResponse({ ok: false, error: "unknown message" });
  })().catch(e => sendResponse({ ok: false, error: String((e && e.message) || e) }));
  return true; // 异步响应
});

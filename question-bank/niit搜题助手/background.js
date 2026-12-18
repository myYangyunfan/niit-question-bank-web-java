/* NIIT 搜题助手 · 后台：
 * 1) 刷题页（或页面内的按钮）发 {type:"niit-open", site, text}：
 *    已经在同站点的标签 → 复用并刷新到聊天首页（不新开窗口）→ 内容脚本读剪贴板填入发送；
 *    没有 → chrome.tabs.create 新开一个（扩展开标签不受弹窗拦截，页面不必先开后关）。
 * 2) 记录每个站点最近一次成功发送的题目（chrome.storage.session）用于去重/兜底。
 *
 * 两个站点统一走「内容脚本读剪贴板 → 填入输入框 → 点发送」一条通道，避免重复发送：
 *   - 豆包：https://www.doubao.com/chat/
 *   - DeepSeek：https://chat.deepseek.com/（不用 ?q= 自动发送；那条路只在没装扩展时的网页兜底 URL 用） */

const sites = {
  doubao: { match: /^https:\/\/(www\.)?doubao\.com\//i, url: "https://www.doubao.com/chat/" },
  deepseek: { match: /^https:\/\/chat\.deepseek\.com\//i, url: "https://chat.deepseek.com/" },
};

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

/* 复用同站点标签：激活它 → 在它里面重新打开聊天首页（整页刷新）→ 内容脚本读剪贴板填入发送。 */
async function reuseTab(site) {
  const tab = await findSiteTab(site);
  if (!tab) return null;
  try { await chrome.tabs.update(tab.id, { active: true }); } catch (e) {}
  try { if (tab.windowId != null) await chrome.windows.update(tab.windowId, { focused: true }); } catch (e) {}
  const target = sites[site].url;
  try {
    // 传 {url} 会整页重新加载：旧页面内容失效，新内容脚本从剪贴板重新取题并发送
    await chrome.tabs.update(tab.id, { url: target });
  } catch (e) {}
  return { tabId: tab.id, windowId: tab.windowId, url: target };
}

/* 没有已开的同站点标签：扩展自己新开（chrome.tabs.create 不受弹窗拦截，页面不用先开再关）。 */
async function createSiteTab(site) {
  const target = sites[site].url;
  const tab = await chrome.tabs.create({ url: target, active: true });
  return { tabId: tab.id, windowId: tab.windowId, url: target };
}

function onExtMessage(msg, sender, sendResponse) {
  (async () => {
    if (!msg || !msg.type) { sendResponse({ ok: false }); return; }
    if (msg.type === "niit-open") {
      const site = msg.site;
      if (!sites[site]) { sendResponse({ ok: false, error: "unknown site" }); return; }
      if (msg.text) await setRecent(site, msg.text, Date.now());
      const hit = await reuseTab(site);
      if (hit) { sendResponse({ ok: true, reused: true, ...hit }); return; }
      const tab = await createSiteTab(site);
      sendResponse({ ok: true, reused: false, created: true, ...tab });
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
}

// 扩展内部（content script 等）的消息
chrome.runtime.onMessage.addListener(onExtMessage);
// 网页（externally_connectable 匹配的刷题站点，如 myyangyunfan.github.io）通过
// chrome.runtime.sendMessage(EXTENSION_ID, …) 发来的消息走 onMessageExternal，不走 onMessage
chrome.runtime.onMessageExternal.addListener(onExtMessage);

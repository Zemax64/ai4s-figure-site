// 通过 CDP 量真实布局：横向溢出、hero 两栏、卡片高度、字体是否加载
const { spawn } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const repo = path.join(__dirname, '..');
const base = 'file:///' + repo.replace(/\\/g, '/') + '/index.html';
const PORT = 9333;
const KEYS = ['nature', 'science', 'springer', 'mdpi', 'acs', 'plos'];

const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function cdp(ws, method, params = {}) {
  const id = ++cdp.n;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((resolve, reject) => {
    const onMsg = (ev) => {
      const m = JSON.parse(ev.data);
      if (m.id === id) {
        ws.removeEventListener('message', onMsg);
        m.error ? reject(new Error(m.error.message)) : resolve(m.result);
      }
    };
    ws.addEventListener('message', onMsg);
  });
}
cdp.n = 0;

(async () => {
  const profile = path.join(require('node:os').tmpdir(), 'cdp-profile-' + Date.now());
  const chrome = spawn(CHROME, [
    '--headless=new', '--disable-gpu', '--hide-scrollbars',
    `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
    '--window-size=1280,1000', 'about:blank',
  ], { stdio: 'ignore' });

  try {
    // 等端口就绪
    let version;
    for (let i = 0; i < 40; i++) {
      try {
        version = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json();
        break;
      } catch { await sleep(250); }
    }
    if (!version) throw new Error('Chrome 未就绪');

    const target = await (await fetch(
      `http://127.0.0.1:${PORT}/json/new?${encodeURIComponent(base)}`,
      { method: 'PUT' })).json();

    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((res, rej) => {
      ws.addEventListener('open', res, { once: true });
      ws.addEventListener('error', rej, { once: true });
    });
    await cdp(ws, 'Page.enable');
    await cdp(ws, 'Runtime.enable');

    let bad = 0;
    for (const key of KEYS) {
      await cdp(ws, 'Page.navigate', { url: `${base}#/${key}` });
      await sleep(900);

      const expr = `(() => {
        const de = document.documentElement;
        const out = {
          hash: location.hash,
          h1: (document.querySelector('h1')||{}).textContent || '',
          overflowX: de.scrollWidth - de.clientWidth,
          pageH: de.scrollHeight,
          heroCols: getComputedStyle(document.querySelector('.hero-grid')).gridTemplateColumns,
          vizW: Math.round((document.querySelector('.viz svg')||{getBoundingClientRect:()=>({width:0})}).getBoundingClientRect().width),
          webcardH: Math.round((document.querySelector('.webcard')||{getBoundingClientRect:()=>({height:0})}).getBoundingClientRect().height),
          notesCols: getComputedStyle(document.querySelector('.notes')).gridTemplateColumns.split(' ').length,
          specRows: document.querySelectorAll('.tablecard td.k').length,
          accItems: document.querySelectorAll('.acc-item').length,
          faqItems: document.querySelectorAll('.faq-wrap details').length,
          footLinks: document.querySelectorAll('#foot-links a').length,
          menuLinks: document.querySelectorAll('#jmenu a').length,
          menuDisabled: document.querySelectorAll('#jmenu a.disabled').length,
          fontLoaded: document.fonts.check('15px "Noto Sans SC"'),
          // 元素是否超出视口右边界
          wideEls: [...document.querySelectorAll('main *')].filter(el => {
            const r = el.getBoundingClientRect();
            return r.width > 0 && r.right > de.clientWidth + 1;
          }).slice(0, 3).map(el => el.className || el.tagName),
        };
        return JSON.stringify(out);
      })()`;

      const res = await cdp(ws, 'Runtime.evaluate', { expression: expr, returnByValue: true });
      const m = JSON.parse(res.result.value);
      const issues = [];
      if (m.overflowX > 1) issues.push(`横向溢出 ${m.overflowX}px`);
      if (m.wideEls.length) issues.push(`超宽元素 ${m.wideEls.join(',')}`);
      if (!m.h1.includes('投稿图片要求')) issues.push(`h1=${m.h1}`);
      if (m.specRows < 10) issues.push(`规格行 ${m.specRows}`);
      if (m.accItems !== 5) issues.push(`退图 ${m.accItems}`);
      if (m.faqItems !== 5) issues.push(`FAQ ${m.faqItems}`);
      if (m.footLinks !== 12) issues.push(`页脚 ${m.footLinks}`);
      if (m.menuLinks !== 12) issues.push(`菜单 ${m.menuLinks}`);
      if (m.menuDisabled !== 0) issues.push(`菜单禁用 ${m.menuDisabled}`);
      if (m.vizW < 200) issues.push(`可视化宽 ${m.vizW}`);
      if (m.webcardH < 60) issues.push(`指南卡片高 ${m.webcardH}`);
      if (m.notesCols !== 4) issues.push(`注意事项列数 ${m.notesCols}`);
      if (issues.length) bad++;

      console.log(
        `${issues.length ? 'FAIL' : 'OK  '}  ${key.padEnd(10)} ` +
        `溢出=${m.overflowX} 页高=${m.pageH} 可视化=${m.vizW}px ` +
        `卡片=${m.webcardH}px 栏=${m.heroCols.split(' ').length} ` +
        `字体=${m.fontLoaded ? 'yes' : 'no'}` +
        (issues.length ? `  ← ${issues.join(' | ')}` : '')
      );
    }

    ws.close();
    console.log(bad ? `\n${bad} 个期刊有布局问题` : '\n布局检查全部通过');
    process.exitCode = bad ? 1 : 0;
  } finally {
    chrome.kill();
    await sleep(300);
    fs.rmSync(profile, { recursive: true, force: true });
  }
})().catch(e => { console.error('ERR', e.message); process.exit(1); });

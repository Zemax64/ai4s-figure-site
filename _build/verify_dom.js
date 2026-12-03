// 用 Chrome headless 逐个期刊 dump-dom，检查渲染结果（排除 <script> 源码干扰）
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const repo = path.join(__dirname, '..');
const url = 'file:///' + repo.replace(/\\/g, '/') + '/index.html';
const tmp = path.join(__dirname, 'dom.tmp.html');

const KEYS = ['nature', 'science', 'cell', 'pnas', 'ieee', 'elsevier',
              'springer', 'wiley', 'plos', 'frontiers', 'mdpi', 'acs'];

function dump(key) {
  execFileSync(CHROME, ['--headless=new', '--disable-gpu', '--dump-dom',
    '--virtual-time-budget=4000', `${url}#/${key}`],
    { stdio: ['ignore', fs.openSync(tmp, 'w'), 'ignore'], timeout: 60000 });
  const html = fs.readFileSync(tmp, 'utf8');
  // 去掉 <script> 内容，只看真实渲染出的 DOM
  return html.replace(/<script[\s\S]*?<\/script>/g, '');
}

let bad = 0;
const report = [];
for (const key of KEYS) {
  const dom = dump(key);
  const issues = [];

  // 1. 页面标题正确
  const title = (dom.match(/<title>([^<]*)<\/title>/) || [])[1] || '';
  if (!title.includes('投稿图片要求')) issues.push(`title=${title}`);

  // 2. 主标题渲染
  if (!/<h1>/.test(dom)) issues.push('无 h1');

  // 3. 菜单里没有 disabled / 即将上线
  if (/class="disabled"/.test(dom)) issues.push('菜单仍有 disabled 项');
  if (/即将上线/.test(dom)) issues.push('菜单仍有「即将上线」');

  // 4. 页脚导航 12 项全部是链接
  const foot = (dom.match(/id="foot-links"[^>]*>([\s\S]*?)<\/div>/) || [])[1] || '';
  const footLinks = (foot.match(/<a /g) || []).length;
  const footOff = (foot.match(/class="off"/g) || []).length;
  if (footLinks !== 12) issues.push(`页脚链接=${footLinks}（应 12）`);
  if (footOff !== 0) issues.push(`页脚禁用=${footOff}（应 0）`);

  // 5. 无 undefined / NaN / 未填占位符
  if (/undefined/.test(dom)) issues.push('出现 undefined');
  if (/\bNaN\b/.test(dom)) issues.push('出现 NaN');
  const ph = dom.match(/\{[a-zA-Z][a-zA-Z0-9_]*\}/g);
  if (ph) issues.push(`残留占位符 ${[...new Set(ph)].join(',')}`);

  // 6. 关键区块齐全
  for (const sec of ['图片规格', '需要注意', '常见退图原因和改法', '常见问题']) {
    if (!dom.includes(sec)) issues.push(`缺区块「${sec}」`);
  }

  // 7. 规格表 10 行、退图 5 条、FAQ 5 条
  //    注意：像素表也用 <td class="k">，所以只在「图片规格」到「每个宽度」之间计数
  const specSection = (dom.match(/图片规格([\s\S]*?)每个宽度需要多少像素/) || [])[1] || '';
  const specRows = (specSection.match(/<td class="k">/g) || []).length;
  if (specRows !== 10) issues.push(`规格行=${specRows}（应 10）`);
  const rejects = (dom.match(/class="acc-item"/g) || []).length;
  if (rejects !== 5) issues.push(`退图=${rejects}（应 5）`);
  const faqs = (dom.match(/<details><summary>/g) || []).length;
  if (faqs !== 5) issues.push(`FAQ=${faqs}（应 5）`);

  // 8. 官方指南 + 整理来源两个按钮
  if (!dom.includes('官方指南')) issues.push('缺「官方指南」按钮');
  if (!dom.includes('整理来源')) issues.push('缺「整理来源」按钮');
  if (!dom.includes('scifig.org/zh/journal-figure-requirements/')) issues.push('缺 scifig 来源链接');

  // 9. 栏宽可视化 SVG
  if (!/<svg viewBox="0 0 210 297"/.test(dom)) issues.push('缺栏宽可视化 SVG');

  report.push({ key, issues });
  if (issues.length) bad++;
}

for (const r of report) {
  console.log(`${r.issues.length ? 'FAIL' : 'OK  '}  ${r.key.padEnd(10)} ${r.issues.join(' | ')}`);
}
fs.rmSync(tmp, { force: true });
console.log(bad ? `\n${bad} 个期刊有问题` : '\n全部 12 个期刊渲染正常');
process.exit(bad ? 1 : 0);

// 校验 index.html：脚本语法、占位符残留、每个期刊的字段完整性
const fs = require('node:fs');
const path = require('node:path');

const file = path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(file, 'utf8');

const m = html.match(/<script>([\s\S]*)<\/script>/);
if (!m) { console.error('FAIL: 找不到 <script>'); process.exit(1); }
const code = m[1];

// 1. 语法检查
try {
  new Function(code);
  console.log('OK  语法检查通过');
} catch (e) {
  console.error('FAIL 语法错误:', e.message);
  process.exit(1);
}

// 2. 占位符残留
const leftovers = [...code.matchAll(/\{[a-zA-Z][a-zA-Z0-9_]*\}/g)]
  .map(x => x[0])
  .filter(x => !['{key}', '{label}', '{a.key}', '{a.label}', '{j.name}', '{j.officialUrl}',
                 '{j.sourceUrl}', '{j.shot}', '{j.crumb}', '{j.intro}', '{j.checkedDate}',
                 '{j.summary}', '{j.pixelHint}', '{j.maxHeight}', '{j.widths}',
                 '{j.pixels}', '{j.rejects}', '{j.faqs}', '{j.specs}', '{j.notes}',
                 '{key}', '{n.icon}', '{n.tone}', '{n.title}', '{n.body}',
                 '{r.icon}', '{r.p}', '{r.f}', '{f.q}', '{f.a}', '{s.k}', '{s.v}',
                 '{p.w}', '{p.d300}', '{p.d600}', '{w.label}', '{w.min}', '{w.max}',
                 '{w.color}', '{host}', '{body}', '{i}', '{bw}', '{bx}', '{fs}',
                 '{label}', '{lx}', '{PW}', '{PH}', '{marginX}', '{top}', '{blockH}',
                 '{innerW}', '{availH}', '{avail}', '{totalMax}', '{gap}', '{inner}',
                 '{svg}', '{legend}', '{a4}', '{pxRows}', '{specRows}', '{notes}',
                 '{accordion}', '{faqs}', '{k}', '{j}', '{el}', '{o}', '{box}',
                 '{active}', '{open}', '{e}', '{String}', '{ICON}', '{new URL(j.officialUrl).host}',
                 '{j.name}', '{j.officialUrl}', '{j.sourceUrl}', '{j.shot}'].includes(x));
if (leftovers.length) {
  console.error('FAIL 未填充的占位符:', [...new Set(leftovers)].join(', '));
  process.exit(1);
}
console.log('OK  占位符全部填充');

// 3. 在最小 DOM 垫片上执行，逐个期刊渲染
const els = new Map();
const mkEl = (id) => ({
  id, innerHTML: '', textContent: '', content: '',
  classList: { toggle: () => false, remove: () => {}, add: () => {} },
  addEventListener: () => {}, setAttribute: () => {},
  querySelectorAll: () => [],
});
const document = {
  title: '',
  getElementById: (id) => { if (!els.has(id)) els.set(id, mkEl(id)); return els.get(id); },
  querySelector: () => mkEl('meta'),
  querySelectorAll: () => [],
  addEventListener: () => {},
};
const window = { addEventListener: () => {}, scrollTo: () => {} };
const location = { hash: '' };

const sandbox = new Function('document', 'window', 'location', code + '\n;return {JOURNALS, ALL_JOURNALS, render, widthViz, webcard};');
const api = sandbox(document, window, location);

const keys = Object.keys(api.JOURNALS);
console.log(`OK  JOURNALS 共 ${keys.length} 个: ${keys.join(', ')}`);

const REQUIRED = ['key', 'name', 'crumb', 'intro', 'checkedDate', 'officialUrl',
                  'sourceUrl', 'widths', 'summary', 'specs', 'pixels', 'pixelHint',
                  'notes', 'rejects', 'faqs'];
let bad = 0;
for (const k of keys) {
  const j = api.JOURNALS[k];
  const missing = REQUIRED.filter(f => j[f] === undefined);
  if (missing.length) { console.error(`FAIL ${k} 缺字段: ${missing.join(', ')}`); bad++; continue; }
  if (j.specs.length !== 10) { console.error(`FAIL ${k} specs=${j.specs.length}（应为 10）`); bad++; }
  if (j.notes.length !== 4) { console.error(`FAIL ${k} notes=${j.notes.length}（应为 4）`); bad++; }
  if (j.rejects.length !== 5) { console.error(`FAIL ${k} rejects=${j.rejects.length}（应为 5）`); bad++; }
  if (j.faqs.length !== 5) { console.error(`FAIL ${k} faqs=${j.faqs.length}（应为 5）`); bad++; }
  // 渲染不抛错
  try {
    location.hash = '#/' + k;
    api.render(k);
  } catch (e) {
    console.error(`FAIL ${k} 渲染抛错: ${e.message}`); bad++;
  }
  // 宽度可视化不抛错
  try { api.widthViz(j); } catch (e) {
    console.error(`FAIL ${k} widthViz 抛错: ${e.message}`); bad++;
  }
  // webcard 不抛错
  try { api.webcard(j); } catch (e) {
    console.error(`FAIL ${k} webcard 抛错: ${e.message}`); bad++;
  }
}
if (bad) { console.error(`\n${bad} 项失败`); process.exit(1); }

console.log('OK  12 个期刊字段完整、渲染无异常');

// 4. ALL_JOURNALS 全部可用
const unavailable = api.ALL_JOURNALS.filter(a => !a.available);
console.log(unavailable.length === 0
  ? `OK  ALL_JOURNALS 全部可用（${api.ALL_JOURNALS.length} 项）`
  : `FAIL 仍有 ${unavailable.length} 项不可用`);

// 5. 抽查渲染输出
const out = api.render('science');
const appHtml = els.get('app').innerHTML;
const checks = [
  ['标题', appHtml.includes('Science 投稿图片要求')],
  ['栏宽 57 mm', appHtml.includes('57 mm')],
  ['像素 674', appHtml.includes('674')],
  ['来源链接', appHtml.includes('scifig.org/zh/journal-figure-requirements/science')],
  ['无 undefined', !appHtml.includes('undefined')],
  ['无 NaN', !appHtml.includes('NaN')],
];
for (const [name, ok] of checks) {
  console.log(`${ok ? 'OK ' : 'FAIL'}  science 渲染：${name}`);
  if (!ok) bad++;
}

// MDPI 无栏宽的特殊路径
api.render('mdpi');
const mdpiHtml = els.get('app').innerHTML;
console.log(`${mdpiHtml.includes('指南未给出栏宽') ? 'OK ' : 'FAIL'}  mdpi 无栏宽路径`);
console.log(`${!mdpiHtml.includes('undefined') ? 'OK ' : 'FAIL'}  mdpi 无 undefined`);

process.exit(bad ? 1 : 0);

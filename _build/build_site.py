"""把 journals.json + prose.py 合成为站点的 JOURNALS 数据，并改写 index.html。

用法：python build_site.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
SITE = ROOT / "index.html"

sys.path.insert(0, str(HERE))
from prose import ANCHOR, PROSE  # noqa: E402

JOURNALS = json.loads((HERE / "journals.json").read_text(encoding="utf-8"))

# 栏宽配色：4 档蓝色渐变
COLORS = ["#3b5bf6", "#5f7bf7", "#8399f9", "#a7b7fb"]

# 展示名（顶部下拉 / 页脚导航）
LABEL = {
    "nature": "Nature", "science": "Science", "cell": "Cell", "pnas": "PNAS",
    "ieee": "IEEE", "elsevier": "Elsevier", "springer": "Springer",
    "wiley": "Wiley", "plos": "PLOS", "frontiers": "Frontiers",
    "mdpi": "MDPI", "acs": "ACS",
}

# 面包屑
CRUMB = {
    "nature": "Nature", "science": "Science", "cell": "Cell Press",
    "pnas": "PNAS", "ieee": "IEEE", "elsevier": "Elsevier",
    "springer": "Springer Nature", "wiley": "Wiley", "plos": "PLOS ONE",
    "frontiers": "Frontiers", "mdpi": "MDPI", "acs": "ACS（JACS）",
}

CHECKED = "2026-11-20"

# 各期刊官方图片 / 作者指南（主按钮）。数据整理来源另见 sourceUrl（SciFig 详情页）。
OFFICIAL = {
    "nature": "https://research-figure-guide.nature.com/",
    "science": "https://www.science.org/content/page/science-information-authors",
    "cell": "https://www.cell.com/figureguidelines",
    "pnas": "https://www.pnas.org/author-center/submitting-your-manuscript",
    "ieee": "https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/"
            "create-graphics-for-your-article/",
    "elsevier": "https://www.elsevier.com/about/policies-and-standards/author/"
                "artwork-and-media-instructions",
    "springer": "https://www.springer.com/gp/authors-editors/book-authors-editors/"
                "your-publication-journey/manuscript-preparation",
    "wiley": "https://authorservices.wiley.com/author-resources/Journal-Authors/"
             "Prepare/manuscript-preparation.html",
    "plos": "https://journals.plos.org/plosone/s/figures",
    "frontiers": "https://www.frontiersin.org/guidelines/author-guidelines",
    "mdpi": "https://www.mdpi.com/authors/layout",
    "acs": "https://pubs.acs.org/page/policy/authorguide/graphics.html",
}


def required_pixels(width_mm: float, dpi: int) -> int:
    return int(round(width_mm / 25.4 * dpi + 0.5))


def fmt_mm(v: float) -> str:
    return f"{v:g}"


def width_text(w: dict) -> str:
    if w["min"] == w["max"]:
        return f"{fmt_mm(w['min'])} mm"
    return f"{fmt_mm(w['min'])}–{fmt_mm(w['max'])} mm"


def dpi_text(d: dict | None) -> str | None:
    if d is None:
        return None
    if d["max"] is None:
        return f"≥ {d['min']}"
    return f"{d['min']}–{d['max']}"


def resolution_html(j: dict) -> str:
    r = j["resolution"]
    parts = []
    if r["halftone"]:
        parts.append(f"照片 / 半色调 {dpi_text(r['halftone'])} dpi")
    if r["grayscale"]:
        parts.append(f"黑白位图 {dpi_text(r['grayscale'])} dpi")
    if r["combination"]:
        parts.append(f"混合图 {dpi_text(r['combination'])} dpi")
    if r["line_art"]:
        parts.append(f"线稿 {dpi_text(r['line_art'])} ppi")
    if r["vector_preferred"]:
        parts.append("线稿优先交矢量")
    body = "；".join(parts) if parts else '<span class="na">未写明</span>'
    if r["note"]:
        body += f'<div class="hint">{r["note"]}</div>'
    return body


def font_size_text(fs: dict | None) -> str:
    if fs is None:
        return '<span class="na">未写明</span>'
    if fs["max"] is None:
        return f"<b>≥ {fmt_mm(fs['min'])} pt</b>"
    return f"<b>{fmt_mm(fs['min'])}–{fmt_mm(fs['max'])} pt</b>"


def panel_text(p: dict | None) -> str:
    if p is None:
        return '<span class="na">未写明</span>'
    case = {"lower": "小写 a、b、c", "upper": "大写 A、B、C",
            "either": "大写或小写均可"}.get(p["case"], p["case"])
    bits = [case]
    if p["bold"]:
        bits.append("<b>粗体</b>")
    if p["parenthesized"]:
        bits.append("带括号")
    out = "，".join(bits)
    if p["note"]:
        out += f'<div class="hint">{p["note"]}</div>'
    return out


def build_specs(j: dict) -> list[dict]:
    specs = []

    if j["widths"]:
        items = "".join(
            f"<li>{w['label']}：<b>{width_text(w)}</b></li>" for w in j["widths"]
        )
        specs.append({"k": "图片宽度", "v": f"<ul>{items}</ul>"})
    else:
        specs.append({
            "k": "图片宽度",
            "v": '<span class="na">指南未写明</span>'
                 '<div class="hint">按目标期刊的版面要求设置画布。</div>',
        })

    if j["maxHeight"]:
        specs.append({"k": "最大高度", "v": f"<b>{fmt_mm(j['maxHeight'])} mm</b>"})
    else:
        specs.append({"k": "最大高度", "v": '<span class="na">未写明</span>'})

    specs.append({"k": "分辨率（最低）", "v": resolution_html(j)})

    if j["file_formats"]:
        tags = "".join(f'<span class="tag">{f}</span>' for f in j["file_formats"])
        specs.append({"k": "文件格式", "v": tags})
    else:
        specs.append({"k": "文件格式", "v": '<span class="na">未写明</span>'})

    specs.append({
        "k": "颜色模式",
        "v": j["color_mode"] or '<span class="na">未写明</span>',
    })

    if j["fonts"]:
        specs.append({"k": "字体", "v": "、".join(j["fonts"])})
    else:
        specs.append({"k": "字体", "v": '<span class="na">未写明</span>'})

    specs.append({"k": "字号", "v": font_size_text(j["font_size"])})

    if j["min_line_width_pt"] is not None:
        specs.append({"k": "最小线宽", "v": f"<b>{fmt_mm(j['min_line_width_pt'])} pt</b>"})
    else:
        specs.append({"k": "最小线宽", "v": '<span class="na">未写明</span>'})

    if j["max_file_size_mb"] is not None:
        specs.append({"k": "文件大小上限", "v": f"<b>{fmt_mm(j['max_file_size_mb'])} MB</b>"})
    else:
        specs.append({"k": "文件大小上限", "v": '<span class="na">未写明</span>'})

    specs.append({"k": "面板字母", "v": panel_text(j["panel_label"])})
    return specs


def build_pixels(j: dict) -> list[dict]:
    return [{"w": p["w"], "d300": p["d300"], "d600": p["d600"]} for p in j["pixels"]]


def build_pixel_hint(j: dict) -> str:
    if j["maxHeight"] and j["widths"]:
        px = required_pixels(j["maxHeight"], 300)
        return (f"整页高度 {fmt_mm(j['maxHeight'])} mm 在 300 dpi 下"
                f"纵向约需 {px:,} px。")
    if j["widths"]:
        w = j["widths"][0]
        return (f"按最窄的 {w['label']} {width_text(w)} 计算，"
                f"300 dpi 下横向至少 {required_pixels(w['max'], 300):,} px。")
    return "该期刊指南未给出栏宽，按目标期刊的版面宽度用同一公式换算即可。"


def placeholders(j: dict) -> dict:
    """文案占位符：w0..w3 为栏宽（按列出顺序），px* 为锚定栏宽的像素数。"""
    vals = {}
    for i, w in enumerate(j["widths"][:4]):
        vals[f"w{i}"] = width_text(w)
    if j["widths"]:
        vals["wmax"] = width_text(j["widths"][-1])
    anchor = ANCHOR.get(j["key"], 0)
    if j["widths"]:
        aw = j["widths"][min(anchor, len(j["widths"]) - 1)]["max"]
        vals["px0"] = f"{required_pixels(aw, 300):,}"
        vals["px600"] = f"{required_pixels(aw, 600):,}"
        vals["px1000"] = f"{required_pixels(aw, 1000):,}"
        vals["px1200"] = f"{required_pixels(aw, 1200):,}"
    else:
        for k in ("px0", "px600", "px1000", "px1200"):
            vals[k] = "—"
    vals["maxh"] = fmt_mm(j["maxHeight"]) if j["maxHeight"] else "—"
    return vals


def fill(text: str, vals: dict) -> str:
    """只替换已知占位符，未知的保持原样（避免 str.format 因花括号报错）。"""
    def sub(m):
        k = m.group(1)
        return vals.get(k, m.group(0))
    return re.sub(r"\{([a-zA-Z0-9_]+)\}", sub, text)


def build_journal(key: str) -> dict:
    j = JOURNALS[key]
    vals = placeholders(j)
    p = PROSE.get(key)

    if p is None:
        # Nature 沿用页面里已有的手写内容，这里只补结构化字段
        return {}

    return {
        "key": key,
        "name": LABEL[key],
        "crumb": CRUMB[key],
        "intro": fill(p["intro"], vals),
        "checkedDate": CHECKED,
        "officialUrl": OFFICIAL.get(key, j["source_url"]),
        "sourceUrl": j["source_url"],
        "widths": [
            {"label": w["label"], "min": w["min"], "max": w["max"],
             "color": COLORS[i % len(COLORS)]}
            for i, w in enumerate(j["widths"])
        ],
        "maxHeight": j["maxHeight"],
        "summary": fill(p["summary"], vals),
        "specs": build_specs(j),
        "pixels": build_pixels(j),
        "pixelHint": build_pixel_hint(j),
        "notes": [
            {"icon": n["icon"], "tone": n["tone"], "title": n["title"],
             "body": fill(n["body"], vals)}
            for n in p["notes"]
        ],
        "rejects": [
            {"icon": r["icon"], "p": fill(r["p"], vals), "f": fill(r["f"], vals)}
            for r in p["rejects"]
        ],
        "faqs": [{"q": fill(f["q"], vals), "a": fill(f["a"], vals)} for f in p["faqs"]],
    }


def js(obj, indent: int = 0) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


NEW_VIZ_JS = r"""/* ---------- 栏宽可视化：块画在 A4 纸框内，标注内置 ---------- */
function widthViz(j){
  // 以 A4 mm 为坐标单位，1 单位 = 1mm
  const PW=210, PH=297;
  const marginX=12, top=20, bottom=30, gap=4;
  const innerW=PW-marginX*2;                       // 纸内可用宽 186
  const availH=PH-top-bottom;                      // 纸内可用高 247

  // 指南未写栏宽：只画纸框，说明按期刊版面设置
  if(!j.widths || !j.widths.length){
    const svg=`<svg viewBox="0 0 ${PW} ${PH}" role="img" aria-label="${j.name} 未给出栏宽，示意 A4 版面">
      <defs><filter id="paperShadow" x="-12%" y="-6%" width="124%" height="116%">
        <feDropShadow dx="0" dy="1.2" stdDeviation="2" flood-color="#0f1830" flood-opacity=".14"/>
      </filter></defs>
      <rect x="2" y="2" width="${PW-4}" height="${PH-4}" rx="3" fill="#fff" stroke="#d9dee9" stroke-width=".8" filter="url(#paperShadow)"/>
      <rect x="${marginX}" y="${top}" width="${innerW}" height="${availH}" rx="2" fill="none" stroke="#c3cbdd" stroke-width=".9" stroke-dasharray="4 3"/>
      <text x="${PW/2}" y="${top+availH/2-4}" fill="#7b8499" font-size="8" font-weight="700" text-anchor="middle">指南未给出栏宽</text>
      <text x="${PW/2}" y="${top+availH/2+8}" fill="#9aa3b5" font-size="6.4" text-anchor="middle">按目标期刊版面宽度设置画布</text>
    </svg>`;
    return `<div class="viz">${svg}
      <div class="a4">A4 纸 210 × 297 mm · 该期刊指南未写明栏宽</div>
    </div>`;
  }

  // 最大高度未写明时，用纸内可用高做示意
  const blockH=j.maxHeight||availH;
  const totalMax=j.widths.reduce((s,w)=>s+w.max,0);
  const avail=innerW-gap*(j.widths.length-1);

  let bx=marginX, inner='';
  j.widths.forEach(w=>{
    const bw=avail*w.max/totalMax;
    inner+=`<rect x="${bx.toFixed(2)}" y="${top}" width="${bw.toFixed(2)}" height="${blockH}" rx="2" fill="${w.color}"/>`;
    if(w.min!==w.max){
      const lx=bx+bw*(w.min/w.max);
      inner+=`<line x1="${lx.toFixed(2)}" y1="${top+5}" x2="${lx.toFixed(2)}" y2="${top+blockH-5}" stroke="#fff" stroke-width=".9" stroke-dasharray="3 3" opacity=".9"/>`;
    }
    const label=w.min===w.max?`${w.min} mm`:`${w.min}–${w.max} mm`;
    const fs=bw<60?6.2:7;
    inner+=`<text x="${(bx+bw/2).toFixed(2)}" y="${top+10.5}" fill="#fff" font-size="${fs}" font-weight="700" text-anchor="middle">${label}</text>`;
    bx+=bw+gap;
  });
  // 高度标注：第一个块内左下角
  inner+=`<text x="${marginX+2.5}" y="${top+blockH-6}" fill="#fff" font-size="6.2" font-weight="700">${j.maxHeight?j.maxHeight+' mm':'高度未写明'}</text>`;

  const svg=`<svg viewBox="0 0 ${PW} ${PH}" role="img" aria-label="${j.name} 栏宽相对 A4 比例示意">
    <defs><filter id="paperShadow" x="-12%" y="-6%" width="124%" height="116%">
      <feDropShadow dx="0" dy="1.2" stdDeviation="2" flood-color="#0f1830" flood-opacity=".14"/>
    </filter></defs>
    <rect x="2" y="2" width="${PW-4}" height="${PH-4}" rx="3" fill="#fff" stroke="#d9dee9" stroke-width=".8" filter="url(#paperShadow)"/>
    ${inner}
  </svg>`;

  const legend=j.widths.map(w=>`<span><i class="dot" style="background:${w.color}"></i>${w.label} · ${w.min===w.max?w.min+' mm':w.min+'–'+w.max+' mm'}</span>`).join("");
  const a4=j.maxHeight
    ? `A4 纸 210 × 297 mm · 整页图高 ${j.maxHeight} mm`
    : `A4 纸 210 × 297 mm · 该期刊指南未写明最大高度`;
  return `<div class="viz">${svg}
    <div class="legend">${legend}</div>
    <div class="a4">${a4}</div>
  </div>`;
}

/* ---------- 官方指南：浏览器窗口预览卡片（有截图用截图，没有则用占位） ---------- */
function webcard(j){
  const host=new URL(j.officialUrl).host;
  const body=j.shot
    ? `<img class="web-shot" src="${j.shot}" alt="${j.name} 官方指南页面截图">`
    : `<div class="web-ph"><b>${j.name}</b><span>官方作者指南 · ${host}</span></div>`;
  return `<a class="webcard" href="${j.officialUrl}" target="_blank" rel="noopener" aria-label="在新标签打开 ${j.name} 官方作者指南">
    <span class="webbar">
      <span class="web-dots"><i></i><i></i><i></i></span>
      <span class="web-url"><span class="lk">${ICON.lock}</span><span class="host">${host}</span></span>
      <span class="web-go">${ICON.external}</span>
    </span>
    ${body}
  </a>`;
}

"""


def main() -> None:
    html = SITE.read_text(encoding="utf-8")

    # ---- 0. 替换 widthViz，并插入 webcard() ----
    html, n_viz = re.subn(
        r"/\* ---------- 栏宽可视化：块画在 A4 纸框内，标注内置 ---------- \*/"
        r"[\s\S]*?(?=/\* ---------- 主渲染 ---------- \*/)",
        lambda _: NEW_VIZ_JS,
        html,
        count=1,
    )
    if n_viz == 0:
        raise SystemExit("找不到 widthViz 区块")

    # ---- 1. 抽出 Nature 已有的手写对象与 base64 截图 ----
    m = re.search(r"const JOURNALS = \{\n(.*?)\n\};\n", html, re.S)
    if not m:
        raise SystemExit("找不到 JOURNALS 定义")
    nature_block = m.group(1)

    shot = re.search(r'src="(data:image/jpeg;base64,[^"]+)"', html)
    if not shot:
        raise SystemExit("找不到 Nature 截图 base64")
    nature_shot = shot.group(1)

    # ---- 2. 生成 11 个新期刊对象 ----
    new_objs = []
    for key in JOURNALS:
        if key == "nature":
            continue
        obj = build_journal(key)
        if not obj:
            continue
        new_objs.append((key, obj))

    # Nature 对象：补 officialUrl 已存在，加 shot 字段
    nature_body = nature_block.rstrip()
    if not nature_body.endswith(","):
        nature_body += ","
    nature_body = nature_body.replace(
        'officialUrl:"https://research-figure-guide.nature.com/",',
        'officialUrl:"https://research-figure-guide.nature.com/",\n'
        '    sourceUrl:"https://scifig.org/zh/journal-figure-requirements/nature",\n'
        '    shot:NATURE_SHOT,',
    )

    parts = [nature_body]
    for key, obj in new_objs:
        body = js(obj, 2)
        # 键名去掉引号，与手写风格一致（只处理行首的简单标识符键）
        body = re.sub(r'^(\s*)"([A-Za-z_]\w*)":', r"\1\2:", body, flags=re.M)
        # 缩进对齐到 2 空格
        body = "\n".join("  " + line for line in body.splitlines())
        parts.append(f"  {key}: {body.lstrip()},")

    journals_js = "\n".join(parts)

    # ---- 3. 替换 JOURNALS 定义 ----
    html = html[:m.start()] + (
        "const NATURE_SHOT = " + json.dumps(nature_shot) + ";\n\n"
        "const JOURNALS = {\n" + journals_js + "\n};\n"
    ) + html[m.end():]

    # ---- 4. 替换 ALL_JOURNALS：全部可用 ----
    all_js = "const ALL_JOURNALS = [\n" + "\n".join(
        f'  {{key:"{k}", label:"{LABEL[k]}", available:true}},'
        for k in JOURNALS
    ) + "\n];"
    html = re.sub(
        r"const ALL_JOURNALS = \[.*?\n\];",
        lambda _: all_js,
        html,
        count=1,
        flags=re.S,
    )

    # ---- 5. 标题与描述改为通用 ----
    html = html.replace(
        "<title>Nature 投稿图片要求 · AI4S Figure</title>",
        "<title>期刊投稿图片要求 · AI4S Figure</title>",
    )
    html = re.sub(
        r'<meta name="description" content="[^"]*" />',
        '<meta name="description" content="Nature、Science、Cell、PNAS、IEEE、'
        'Elsevier、Springer、Wiley、PLOS、Frontiers、MDPI、ACS 投稿图片要求：'
        '栏宽、最大高度、分辨率、字体、格式与像素换算。" />',
        html,
        count=1,
    )

    # ---- 6. render() 里的内联 webcard 换成 webcard(j)（有截图才显示截图） ----
    # 只匹配 render() 里那份：用其独有的 aria-label 定位，避免误伤 webcard() 函数体
    html, n_web = re.subn(
        r"\n[ \t]*<a class=\"webcard\"(?=[^>]*aria-label=\"在新标签打开 Nature 官方研究图片指南\")"
        r"[\s\S]*?</a>",
        "\n          ${webcard(j)}",
        html,
        count=1,
    )
    if n_web == 0:
        raise SystemExit("找不到 render() 里的内联 webcard")
    if "function webcard(j){" not in html:
        raise SystemExit("webcard() 函数被误改，请从基线重新开始")

    # ---- 7. 像素表：没有栏宽时改成说明卡片 ----
    old_px = """    <section class="block">
      <h2 class="sec-title">每个宽度需要多少像素</h2>
      <p class="sec-sub">像素 = 宽度（mm）÷ 25.4 × dpi，向上取整。按要放的栏宽，导出时横向至少要有这么多像素。</p>
      <div class="tablecard"><table>
        <thead><tr><th>宽度</th><th>300 dpi</th><th>600 dpi</th></tr></thead>
        <tbody>${pxRows}</tbody>
      </table></div>
      <p class="sec-sub" style="margin-top:10px">${j.pixelHint}</p>
    </section>"""
    new_px = """    <section class="block">
      <h2 class="sec-title">每个宽度需要多少像素</h2>
      ${j.pixels.length ? `<p class="sec-sub">像素 = 宽度 ÷ 25.4 × dpi，向上取整。按要放的栏宽，导出时横向至少要有这么多像素。</p>
      <div class="tablecard"><table>
        <thead><tr><th>宽度</th><th>300 dpi</th><th>600 dpi</th></tr></thead>
        <tbody>${pxRows}</tbody>
      </table></div>
      <p class="sec-sub" style="margin-top:10px">${j.pixelHint}</p>` : `<div class="callout"><b class="t">像素换算</b>${j.pixelHint}</div>`}
    </section>"""
    if old_px not in html:
        raise SystemExit("找不到像素表区块")
    html = html.replace(old_px, new_px, 1)

    # ---- 8. render() 里同步 meta description + 数据来源链接 ----
    old_title = '  document.title=`${j.name} 投稿图片要求 · AI4S Figure`;'
    new_title = (
        '  document.title=`${j.name} 投稿图片要求 · AI4S Figure`;\n'
        '  document.querySelector(\'meta[name="description"]\').content='
        '`${j.name} 投稿图片要求：栏宽、最大高度、分辨率、字体、格式与像素换算。`;'
    )
    if old_title in html and "meta[name=\"description\"]').content" not in html:
        html = html.replace(old_title, new_title, 1)

    html = html.replace(
        '<a class="btn" href="${j.officialUrl}" target="_blank" rel="noopener">官方指南 ${ICON.external}</a>',
        '<a class="btn" href="${j.officialUrl}" target="_blank" rel="noopener">官方指南 ${ICON.external}</a>\n'
        '          <a class="btn ghost" href="${j.sourceUrl}" target="_blank" rel="noopener">整理来源 ${ICON.external}</a>',
        1,
    )

    # ---- 9. web 占位卡片样式 ----
    if ".web-ph{" not in html:
        html = html.replace(
            "  .web-shot{display:block; width:100%; height:auto;}",
            "  .web-shot{display:block; width:100%; height:auto;}\n"
            "  .web-ph{display:flex; flex-direction:column; align-items:flex-start; gap:5px;"
            " padding:26px 20px 30px; background:linear-gradient(135deg,#eef2ff,#f7f9fc);}\n"
            "  .web-ph b{font-size:17px; font-weight:800; color:var(--ink); letter-spacing:-.2px;}\n"
            "  .web-ph span{font-size:12.5px; color:var(--muted);}",
            1,
        )

    # ---- 10. 页脚免责声明补数据来源 ----
    old_disc = ("作者指南会更新，<b>投稿前请以目标期刊当前官方作者指南为准</b>。"
                "像素按“像素 = 宽度(mm) ÷ 25.4 × dpi”向上取整计算。")
    new_disc = ("作者指南会更新，<b>投稿前请以目标期刊当前官方作者指南为准</b>。"
                "像素按“像素 = 宽度(mm) ÷ 25.4 × dpi”向上取整计算。"
                "数据整理参考 <a href=\"https://scifig.org/zh/journal-figure-requirements\" "
                "target=\"_blank\" rel=\"noopener\">SciFig 期刊投稿图片要求汇总</a>。")
    if old_disc in html:
        html = html.replace(old_disc, new_disc, 1)

    SITE.write_text(html, encoding="utf-8")
    print(f"index.html 已更新：{SITE.stat().st_size:,} bytes")
    print(f"  期刊数：{len(JOURNALS)}（新增 {len(new_objs)}）")
    for key, obj in new_objs:
        print(f"    {key:10s} widths={len(obj['widths'])} "
              f"specs={len(obj['specs'])} pixels={len(obj['pixels'])} "
              f"rejects={len(obj['rejects'])} faqs={len(obj['faqs'])}")


if __name__ == "__main__":
    main()

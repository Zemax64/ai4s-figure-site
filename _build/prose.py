"""11 个期刊的文案（intro / summary / notes / rejects / faqs）。

结构化数值（栏宽、分辨率、格式、字号、线宽、体积、面板规则）一律由
journals.json 机械派生，这里只写需要人判断的说明性文字。
文案里的像素数字用占位符，由 build_site.py 按同一公式计算后填入，
避免文案与表格对不上。
"""

PROSE = {
    # ------------------------------------------------------------------ Science
    "science": {
        "intro": "Science 只有三档图宽，没有 1.5 栏；修改稿不收 Word 里的图，"
                 "矢量和位图要分开交。",
        "summary": "Science 的图宽只有三档：单栏 {w0}、双栏 {w1}、最大 {wmax}。"
                   "照片类在最终尺寸下至少 300 dpi，线稿最好交矢量。文字用 Helvetica、"
                   "不小于 5 pt，符号至少 6 pt。修改稿只收矢量 PDF / EPS / AI 和位图 TIFF，"
                   "不收 Word / PowerPoint 里嵌的图。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "三栏版式，没有 1.5 栏",
             "body": "只有 {w0}、{w1}、{wmax} 三档，画布直接按这三档之一设置，"
                     "不要自己取中间值。"},
            {"icon": "file", "tone": "violet", "title": "修改稿不收 Office 图",
             "body": "修改稿阶段矢量交 PDF、EPS 或 AI，位图交 TIFF，混合图合成一个 "
                     "PDF 或 EPS；Word / PowerPoint 里嵌的图会被退回。"},
            {"icon": "type", "tone": "cyan", "title": "字号与符号下限",
             "body": "最终尺寸下文字不小于 5 pt，符号至少 6 pt；字体用 Helvetica。"},
            {"icon": "alert", "tone": "amber", "title": "禁止插值放大",
             "body": "位图像素不够时从原始数据重新导出。插值放大不会增加细节，"
                     "Science 明确禁止。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "照片、显微图在印刷尺寸下不到 300 dpi，出来全是马赛克。",
             "f": "先看像素：{w0} 宽按 300 dpi 至少要 {px0} 像素。像素够只改 dpi "
                  "数值即可；不够就从原始数据重新导出。"},
            {"icon": "file",
             "p": "修改稿把图嵌在 Word 或 PowerPoint 文件里交上去。",
             "f": "矢量改交 PDF、EPS 或 AI，位图改交 TIFF，混合图合成一个 PDF 或 EPS。"},
            {"icon": "font",
             "p": "缩到 {w0} 或 {w1} 后，文字小于 5 pt、符号小于 6 pt。",
             "f": "把画布改成正好的栏宽（毫米），再逐个确认最小的文字不小于 5 pt、"
                  "符号不小于 6 pt。"},
            {"icon": "palette",
             "p": "线稿交成了 300 dpi 的位图，放大后线条发虚。",
             "f": "线稿交矢量（PDF / EPS / AI）；确实只能交位图时按 ≥300 dpi，"
                  "并且越高越好。"},
            {"icon": "layers",
             "p": "自己定了一个中间宽度，排版时只能整体缩放。",
             "f": "改成 {w0} / {w1} / {wmax} 三档之一——缩放会连带改变字号和线宽。"},
        ],
        "faqs": [
            {"q": "Science 的图有 1.5 栏吗？",
             "a": "没有。Science 是三栏版式，只有单栏 {w0}、双栏 {w1}，"
                  "最大 {wmax}。"},
            {"q": "Science 修改稿能交 Word 里的图吗？",
             "a": "不能。修改稿不收 Word / PowerPoint 内嵌的图：矢量交 PDF、EPS 或 AI，"
                  "位图交 TIFF。"},
            {"q": "Science 对图片分辨率的要求是多少？",
             "a": "照片类在最终尺寸下至少 300 dpi；位图线稿同样按 300 dpi 且越高越好，"
                  "线稿最好直接交矢量。"},
            {"q": "Science 图里字号最小多少？",
             "a": "最终尺寸下文字不小于 5 pt，符号至少 6 pt，字体用 Helvetica。"},
            {"q": "Science 接受哪些文件格式？",
             "a": "矢量收 PDF、EPS、AI；位图收 TIFF。混合图交 PDF 或 EPS。"},
        ],
    },

    # -------------------------------------------------------------- Cell Press
    "cell": {
        "intro": "Cell Press 的分辨率分三档，线稿要 1000 dpi；这套要求是终稿要求，"
                 "初投稿和审稿阶段不适用。",
        "summary": "Cell Press 图宽三档：单栏 {w0}、1.5 栏 {w1}、双栏 {w2}，"
                   "最大高 {maxh} mm。彩色 / 灰度图 ≥300 dpi、黑白位图 ≥500 dpi、"
                   "线稿 ≥1000 dpi。字体 Arial、6–8 pt，线宽 0.5–1.5 pt，单文件 ≤20 MB。"
                   "面板用大写 A、B、C 标注。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "只适用于终稿",
             "body": "以上是终稿要求，初投稿和审稿阶段不适用；那一阶段按投稿系统"
                     "给出的说明准备即可。"},
            {"icon": "frame", "tone": "violet", "title": "最大尺寸与拼合",
             "body": "单张图最大 6.5 × 8 英寸（165 × 203 mm）；各面板不要拆成单独"
                     "文件，一个图就是一个文件。"},
            {"icon": "pen", "tone": "cyan", "title": "字体与图像都要嵌入",
             "body": "字体必须嵌入文件；线宽 0.5–1.5 pt，细线印刷后可能断掉。"},
            {"icon": "archive", "tone": "amber", "title": "单文件体积上限",
             "body": "每个文件不超过 20 MB。TIFF 用无损压缩，不要靠降分辨率减体积。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "黑白位图只做到 300 dpi，Cell Press 要求 500 dpi。",
             "f": "按图类型分别导出：彩色 / 灰度 ≥300、黑白位图 ≥500、线稿 ≥1000 dpi。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 1000 dpi 要 {px1000} 像素。"},
            {"icon": "file",
             "p": "把多面板拆成了十几个单独文件分别上传。",
             "f": "在排版软件里拼合成一个文件再导出；各面板的相对位置就是最终位置。"},
            {"icon": "font",
             "p": "文字只有 4–5 pt，或者字体没有嵌入，换台机器打开就变形。",
             "f": "字号提到 6–8 pt，导出时勾选嵌入字体（或把文字转曲）。"},
            {"icon": "archive",
             "p": "TIFF 没压缩，单张超过 20 MB 传不上去。",
             "f": "给 TIFF 加无损的 LZW 压缩；仍然超限就检查是否有多余图层和 alpha 通道。"},
            {"icon": "layers",
             "p": "照初投稿的宽松标准准备，接收后才发现线稿不够 1000 dpi。",
             "f": "终稿按三档分辨率重新导出；线稿从原始矢量文件导出，不要从位图放大。"},
        ],
        "faqs": [
            {"q": "Cell Press 的图宽是多少？",
             "a": "单栏 {w0}、1.5 栏 {w1}、双栏 {w2}，最大高度 {maxh} mm，"
                  "单张图不超过 6.5 × 8 英寸。"},
            {"q": "Cell Press 对分辨率的要求是多少？",
             "a": "分三档：彩色 / 灰度图 ≥300 dpi，黑白位图 ≥500 dpi，线稿 ≥1000 dpi。"},
            {"q": "初投稿也要满足这些要求吗？",
             "a": "不用。这套是终稿要求，初投稿和审稿阶段按投稿系统的说明准备即可。"},
            {"q": "Cell Press 图里用什么字体、多大字号？",
             "a": "Arial，最终尺寸下 6–8 pt；线宽 0.5–1.5 pt；字体必须嵌入。"},
            {"q": "多个面板要分开交吗？",
             "a": "不要。各面板拼合成一个文件，单张图最大 6.5 × 8 英寸、≤20 MB。"},
        ],
    },

    # --------------------------------------------------------------------- PNAS
    "pnas": {
        "intro": "PNAS 的分辨率按图类型分成三档，线稿要 1000–1200 ppi；"
                 "初投稿不限格式，接收后才需要满足。",
        "summary": "PNAS 图宽三档：单栏 {w0}、1.5 栏 {w1}、双栏 {w2}，"
                   "最大高 {maxh} mm。照片 300 dpi、混合图 600–900、线稿 1000–1200 ppi。"
                   "收 TIFF / EPS / PDF，保留原始 RGB，所有字体嵌入。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "初投稿不限格式",
             "body": "初投稿阶段不限格式，上面这些是接收后才需要满足的要求。"},
            {"icon": "archive", "tone": "violet", "title": "TIFF 压缩方式",
             "body": "TIFF 用 LZW 无损压缩，不要用 JPEG 压缩——有损压缩会在图上"
                     "留下块状痕迹。"},
            {"icon": "type", "tone": "cyan", "title": "字体必须嵌入",
             "body": "接受 Arial、Helvetica、Times New Roman、Symbol，6–12 pt，"
                     "全部嵌入文件。"},
            {"icon": "palette", "tone": "amber", "title": "保留原始 RGB",
             "body": "不要提前转成 CMYK 或灰度，按原始 RGB 提交，由出版社处理。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "混合图（线条加照片）只做到 300 dpi，PNAS 要求 600–900。",
             "f": "按图类型分别导出：照片 300、混合 600–900、线稿 1000–1200 ppi。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 1200 dpi 要 {px1200} 像素。"},
            {"icon": "archive",
             "p": "TIFF 用了 JPEG 压缩，图边上出现块状痕迹。",
             "f": "重新导出为 LZW 无损压缩的 TIFF；不要用「最小文件」这类有损预设。"},
            {"icon": "palette",
             "p": "提前把图转成了 CMYK，颜色 And 原图对不上。",
             "f": "保留原始 RGB 提交；确实需要 CMYK 时只转一次并与 RGB 原图并排比对。"},
            {"icon": "font",
             "p": "字体没有嵌入，编辑部打开时替换成别的字体。",
             "f": "导出时嵌入全部字体（Arial / Helvetica / Times New Roman / Symbol）。"},
            {"icon": "layers",
             "p": "按终稿标准反复折腾，其实初投稿根本不要求。",
             "f": "初投稿不限格式，先把内容定稿；接收后再按三档分辨率统一导出。"},
        ],
        "faqs": [
            {"q": "PNAS 的图宽是多少？",
             "a": "单栏 {w0}、1.5 栏 {w1}、双栏 {w2}，最大高度 {maxh} mm。"},
            {"q": "PNAS 对分辨率的要求是多少？",
             "a": "照片 300 dpi，混合图 600–900，线稿 1000–1200 ppi。"},
            {"q": "PNAS 初投稿有格式要求吗？",
             "a": "没有。初投稿不限格式，接收后才需要满足上面的分辨率与格式要求。"},
            {"q": "PNAS 接受哪些文件格式？",
             "a": "TIFF、EPS、PDF。TIFF 用 LZW 压缩，不要用 JPEG 压缩。"},
            {"q": "PNAS 的图要转成 CMYK 吗？",
             "a": "不用，保留原始 RGB 提交即可。"},
        ],
    },

    # --------------------------------------------------------------------- IEEE
    "ieee": {
        "intro": "IEEE 只分单栏和双栏两档，黑白线稿要 600 dpi 以上；"
                 "不收 VSD、GIF、BMP，JPEG 只能用于作者照片。",
        "summary": "IEEE 图宽两档：单栏 {w0}、双栏 {w1}，最大 182 × {maxh} mm。"
                   "彩色 / 灰度图 >300 dpi，黑白线稿 >600 dpi。收 PS / EPS / PDF / "
                   "PNG / TIFF，字号 9–10 pt，字体嵌入或转曲。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "只有单栏和双栏",
             "body": "没有 1.5 栏，画布按 {w0} 或 {w1} 设置，最大不超过 "
                     "182 × {maxh} mm。"},
            {"icon": "file", "tone": "violet", "title": "格式黑名单",
             "body": "不收 VSD、GIF、BMP；JPEG 只能用于作者照片，不要用来交数据图。"},
            {"icon": "type", "tone": "cyan", "title": "字体嵌入或转曲",
             "body": "接受 Helvetica、Times New Roman、Arial、Cambria、Symbol，"
                     "9–10 pt；嵌入字体或把文字转曲。"},
            {"icon": "grid", "tone": "amber", "title": "线稿要 600 dpi",
             "body": "彩色 / 灰度图 >300 dpi，黑白线稿 >600 dpi；线稿优先交矢量。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "黑白线稿只有 300 dpi，IEEE 要求 600 dpi 以上。",
             "f": "线稿按 >600 dpi 重新导出，或直接交矢量。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 600 dpi 要 {px600} 像素。"},
            {"icon": "file",
             "p": "交了 GIF、BMP 或 VSD 文件，系统直接拒收。",
             "f": "位图改交 PNG 或 TIFF，矢量改交 PS / EPS / PDF。"},
            {"icon": "type",
             "p": "字体没嵌入也没转曲，对方打开后 layout 全乱。",
             "f": "导出时嵌入字体；用不常见的字体时直接把文字转曲。"},
            {"icon": "frame",
             "p": "图超过了 182 × {maxh} mm，放不进版面。",
             "f": "把画布收到 182 × {maxh} mm 以内，再确认字号仍不小于 9 pt。"},
            {"icon": "palette",
             "p": "用 JPEG 交数据图，线条和文字周围出现压缩噪点。",
             "f": "数据图改交 PNG 或 TIFF；JPEG 只留给作者照片。"},
        ],
        "faqs": [
            {"q": "IEEE 的图宽是多少？",
             "a": "只有单栏 {w0} 和双栏 {w1} 两档，最大不超过 182 × {maxh} mm。"},
            {"q": "IEEE 对分辨率的要求是多少？",
             "a": "彩色 / 灰度图 >300 dpi，黑白线稿 >600 dpi。"},
            {"q": "IEEE 接受哪些文件格式？",
             "a": "PS、EPS、PDF、PNG、TIFF。不收 VSD、GIF、BMP，JPEG 仅用于作者照片。"},
            {"q": "IEEE 图里字号最小多少？",
             "a": "9–10 pt，字体嵌入或转曲；可用 Helvetica、Times New Roman、Arial、"
                  "Cambria、Symbol。"},
            {"q": "IEEE 有 1.5 栏吗？",
             "a": "没有。IEEE 只有单栏 {w0} 和双栏 {w1}。"},
        ],
    },

    # ----------------------------------------------------------------- Elsevier
    "elsevier": {
        "intro": "Elsevier 给出的是通用指南，具体期刊另有规定时以期刊为准；"
                 "不接受 PNG，图多时每张不超过 7 MB。",
        "summary": "Elsevier 通用图宽：单栏 {w0}、1.5 栏 {w1}、双栏 {w2}。"
                   "照片 300 dpi、混合图 500 dpi、线稿 1000 dpi。收 EPS / PDF / TIFF / "
                   "JPEG，正文约 7 pt，线宽 0.25 pt，单张 ≤10 MB（图多时 ≤7 MB）。",
        "notes": [
            {"icon": "info", "tone": "blue", "title": "通用指南，不是终稿",
             "body": "这是 Elsevier 的通用要求；具体期刊另有规定时以该期刊的作者"
                     "指南为准。"},
            {"icon": "file", "tone": "violet", "title": "不接受 PNG",
             "body": "收 EPS、PDF、TIFF、JPEG，也收 Office 文件；PNG 不在列表里。"},
            {"icon": "type", "tone": "cyan", "title": "字号与上下标",
             "body": "正文约 7 pt，上下标不小于 6 pt；线宽 0.25 pt，绝对最小 0.1 pt。"},
            {"icon": "archive", "tone": "amber", "title": "体积与最小图宽",
             "body": "单张 ≤10 MB，图多时每张 ≤7 MB；最小图宽 30 mm。"},
        ],
        "rejects": [
            {"icon": "file",
             "p": "交了 PNG 文件，投稿系统提示格式不支持。",
             "f": "位图改交 TIFF 或 JPEG，矢量改交 EPS 或 PDF。"},
            {"icon": "grid",
             "p": "混合图只有 300 dpi，Elsevier 通用要求是 500 dpi。",
             "f": "按图类型分别导出：照片 300、混合 500、线稿 1000 dpi。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 1000 dpi 要 {px1000} 像素。"},
            {"icon": "pen",
             "p": "线宽 0.1 pt 以下，印刷出来直接消失。",
             "f": "线宽提到 0.25 pt；确实需要更细时不要低于 0.1 pt。"},
            {"icon": "archive",
             "p": "每张图都顶到 10 MB，图多的时候整包传不上去。",
             "f": "图多时把每张压到 7 MB 以内，用无损压缩而不是降分辨率。"},
            {"icon": "layers",
             "p": "照通用指南做完，忽略了目标期刊自己的更严格要求。",
             "f": "定稿前再读一遍目标期刊的作者指南，冲突时以期刊为准。"},
        ],
        "faqs": [
            {"q": "Elsevier 的图宽是多少？",
             "a": "通用指南给单栏 {w0}、1.5 栏 {w1}、双栏 {w2}；"
                  "具体期刊另有规定时以期刊为准。"},
            {"q": "Elsevier 对分辨率的要求是多少？",
             "a": "照片 300 dpi，混合图 500 dpi，线稿 1000 dpi。"},
            {"q": "Elsevier 接受 PNG 吗？",
             "a": "不接受。收 EPS、PDF、TIFF、JPEG，也收 Office 文件。"},
            {"q": "Elsevier 图里字号和线宽有下限吗？",
             "a": "正文约 7 pt、上下标 ≥6 pt；线宽 0.25 pt，绝对最小 0.1 pt。"},
            {"q": "Elsevier 对文件大小有限制吗？",
             "a": "单张 ≤10 MB；图多时每张 ≤7 MB，最小图宽 30 mm。"},
        ],
    },

    # ----------------------------------------------------------------- Springer
    "springer": {
        "intro": "Springer Nature 的分辨率分三档，线稿要 1200 dpi；"
                 "矢量首选 EPS、照片用 TIFF，图内不放标题和图注。",
        "summary": "Springer 图宽四档：最小 {w0}、单栏 {w1}、1.5 栏 {w2}、"
                   "双栏 {w3}，最大高 {maxh} mm。照片 300 dpi、混合图 600 dpi、"
                   "线稿 1200 dpi。矢量交 EPS、照片交 TIFF，字号统一 8–12 pt，"
                   "线宽至少 0.3 pt。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "四档宽度，含最小宽度",
             "body": "最小 {w0}、单栏 {w1}、1.5 栏 {w2}、双栏 {w3}；"
                     "书型期刊用 80 / 122 mm。"},
            {"icon": "file", "tone": "violet", "title": "EPS 与 TIFF 分工",
             "body": "矢量首选 EPS，照片用 TIFF，也接受 Office 文件。"
                     "颜色为 RGB、每通道 8 位。"},
            {"icon": "type", "tone": "cyan", "title": "图内不放标题和图注",
             "body": "全图字号统一 8–12 pt；图内不要写标题，图注放到正文里。"},
            {"icon": "pen", "tone": "amber", "title": "线宽下限",
             "body": "线宽至少 0.1 mm（约 0.3 pt）；面板用小写 a、b、c 标注。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "线稿只有 600 dpi，Springer 要求 1200 dpi。",
             "f": "线稿按 1200 dpi 重新导出或直接交矢量 EPS。"
                  "{w1} 宽按 300 dpi 是 {px0} 像素，按 1200 dpi 要 {px1200} 像素。"},
            {"icon": "type",
             "p": "把标题和图注一起画进了图里。",
             "f": "图内只留面板字母，标题和图注移到正文；全图字号统一 8–12 pt。"},
            {"icon": "pen",
             "p": "线宽不到 0.1 mm，印刷后线条断掉。",
             "f": "线宽提到至少 0.1 mm（0.3 pt）。"},
            {"icon": "frame",
             "p": "图高超过 {maxh} mm，放不进版面。",
             "f": "把高度收到 {maxh} mm 以内，宽度按四档之一设置。"},
            {"icon": "palette",
             "p": "交的是 16 位或带 alpha 的 TIFF。",
             "f": "改成 RGB、每通道 8 位，去掉 alpha 通道后重新导出。"},
        ],
        "faqs": [
            {"q": "Springer 的图宽是多少？",
             "a": "最小 {w0}、单栏 {w1}、1.5 栏 {w2}、双栏 {w3}，"
                  "最大高度 {maxh} mm；书型期刊用 80 / 122 mm。"},
            {"q": "Springer 对分辨率的要求是多少？",
             "a": "照片 300 dpi，混合图 600 dpi，线稿 1200 dpi。"},
            {"q": "Springer 接受哪些文件格式？",
             "a": "矢量首选 EPS，照片用 TIFF，也接受 Office 文件；RGB、每通道 8 位。"},
            {"q": "Springer 图里字号和线宽有要求吗？",
             "a": "全图字号统一 8–12 pt，线宽至少 0.1 mm（0.3 pt）；图内不放标题和图注。"},
            {"q": "Springer 的面板字母怎么写？",
             "a": "小写 a、b、c，不要写「左图 / 右图」这类位置描述。"},
        ],
    },

    # -------------------------------------------------------------------- Wiley
    "wiley": {
        "intro": "Wiley 给的是宽度区间而不是单 / 双栏，线稿和混合图都按 600 dpi；"
                 "每张图不超过 10 MB，整包不超过 500 MB。",
        "summary": "Wiley 图宽是区间：最小 {w0}、最大 {w1}。照片 300 dpi，"
                   "线稿和混合图都是 600 dpi。收 PDF / PNG / TIFF，线稿首选 PDF，"
                   "画布至少 80 mm 或 1800 px，每张 <10 MB、整包 <500 MB。",
        "notes": [
            {"icon": "frame", "tone": "blue", "title": "给的是宽度区间",
             "body": "不是单 / 双栏，而是 {w0}–{w1}；按目标栏宽在区间内取值。"},
            {"icon": "file", "tone": "violet", "title": "线稿首选 PDF",
             "body": "收 PDF、PNG、TIFF；线稿交 PDF，图像交 PNG 或 TIFF。"},
            {"icon": "grid", "tone": "cyan", "title": "线稿与混合图都按 600",
             "body": "照片 300 dpi，线稿和混合图统一 600 dpi；画布至少 80 mm "
                     "或 1800 px。"},
            {"icon": "archive", "tone": "amber", "title": "体积上限",
             "body": "每张 <10 MB，整包 <500 MB；期刊的具体规定优先。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "混合图只做到 300 dpi，Wiley 对混合图要求 600 dpi。",
             "f": "照片按 300、线稿和混合图按 600 dpi 分别导出。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 600 dpi 要 {px600} 像素。"},
            {"icon": "frame",
             "p": "画布只有 60 mm 宽、不到 1800 px，放大后发虚。",
             "f": "画布至少 80 mm 或 1800 px，并在 {w0}–{w1} 区间内取目标栏宽。"},
            {"icon": "archive",
             "p": "单张图超过 10 MB，或者整包超过 500 MB。",
             "f": "用无损压缩把每张压到 10 MB 以内；仍然超限时拆分图组。"},
            {"icon": "layers",
             "p": "以为有固定的单 / 双栏宽度，自己找了个中间值。",
             "f": "Wiley 给的是 {w0}–{w1} 区间，按目标栏宽在区间内取值即可。"},
            {"icon": "info",
             "p": "照通用要求做完，忽略了期刊自己的更严格规定。",
             "f": "定稿前对照目标期刊的作者指南；期刊的具体规定优先。"},
        ],
        "faqs": [
            {"q": "Wiley 的图宽是多少？",
             "a": "不是单 / 双栏，而是 {w0}–{w1} 的区间；画布至少 80 mm 或 1800 px。"},
            {"q": "Wiley 对分辨率的要求是多少？",
             "a": "照片 300 dpi，线稿和混合图都是 600 dpi。"},
            {"q": "Wiley 接受哪些文件格式？",
             "a": "PDF、PNG、TIFF；线稿首选 PDF，图像用 PNG 或 TIFF。"},
            {"q": "Wiley 对文件大小有限制吗？",
             "a": "每张 <10 MB，整包 <500 MB。"},
            {"q": "Wiley 有 1.5 栏吗？",
             "a": "没有。Wiley 给的是 {w0}–{w1} 的宽度区间，不区分单 / 双栏。"},
        ],
    },

    # ----------------------------------------------------------------- PLOS ONE
    "plos": {
        "intro": "PLOS ONE 只收 TIFF 和 EPS，所有图 300–600 dpi；"
                 "宽度超过正文栏宽就放不进正文，高度不含图注。",
        "summary": "PLOS ONE 图宽三档：最小 {w0}、正文栏宽 {w1}、最大 {w2}，"
                   "最大高 {maxh} mm。所有图 300–600 dpi，只收 TIFF 或 EPS，"
                   "RGB 或灰度、每通道 8 位，字号 8–12 pt，单张 ≤10 MB。",
        "notes": [
            {"icon": "file", "tone": "blue", "title": "只收 TIFF 或 EPS",
             "body": "不收其他格式，也不收 LaTeX 生成的 EPS；TIFF 要拼合图层、"
                     "LZW 压缩、去掉 alpha。"},
            {"icon": "frame", "tone": "violet", "title": "正文栏宽是硬上限",
             "body": "宽度超过 {w1} 就放不进正文栏；最大 {w2}，"
                     "最大高 {maxh} mm（不含图注）。"},
            {"icon": "grid", "tone": "cyan", "title": "300–600 dpi 区间",
             "body": "所有图 300–600 dpi；小字多的多面板建议直接做到 600。"},
            {"icon": "type", "tone": "amber", "title": "字号与面板",
             "body": "字号 8–12 pt，可用 Arial、Times New Roman、Symbol；"
                     "面板写 (A) 或 (a)，带括号。"},
        ],
        "rejects": [
            {"icon": "file",
             "p": "交了 PNG、JPEG 或 LaTeX 生成的 EPS，格式不在接受列表里。",
             "f": "改交 TIFF（拼合图层、LZW 压缩、去 alpha）或标准 EPS。"},
            {"icon": "grid",
             "p": "小字多的多面板只做到 300 dpi，缩放后文字发虚。",
             "f": "多面板和小字图直接做到 600 dpi。"
                  "{w1} 宽按 300 dpi 是 {px0} 像素，按 600 dpi 要 {px600} 像素。"},
            {"icon": "frame",
             "p": "宽度超过 {w1}，排版时只能缩小，字号跟着变小。",
             "f": "把宽度收到正文栏宽 {w1} 以内，高度不超过 {maxh} mm（不含图注）。"},
            {"icon": "layers",
             "p": "TIFF 带着图层和 alpha 通道交上去。",
             "f": "拼合图层、去掉 alpha、加 LZW 无损压缩后重新导出。"},
            {"icon": "type",
             "p": "面板字母写成「左图 / 右图」或者没带括号。",
             "f": "改成 (A)、(B)、(C) 或 (a)、(b)、(c)，不要压在图像上。"},
        ],
        "faqs": [
            {"q": "PLOS ONE 的图宽是多少？",
             "a": "最小 {w0}、正文栏宽 {w1}、最大 {w2}，最大高度 {maxh} mm"
                  "（不含图注）。"},
            {"q": "PLOS ONE 对分辨率的要求是多少？",
             "a": "所有图 300–600 dpi；小字多的多面板建议 600 dpi。"},
            {"q": "PLOS ONE 接受哪些文件格式？",
             "a": "只收 TIFF 或 EPS，不收 LaTeX 生成的 EPS。TIFF 要拼合图层、"
                  "LZW 压缩、去掉 alpha。"},
            {"q": "PLOS ONE 图里字号最小多少？",
             "a": "8–12 pt，可用 Arial、Times New Roman、Symbol。"},
            {"q": "PLOS ONE 的面板字母怎么写？",
             "a": "(A) 或 (a)，带括号，不要压在图像上。"},
        ],
    },

    # ---------------------------------------------------------------- Frontiers
    "frontiers": {
        "intro": "Frontiers 所有图按最终尺寸 300 dpi，单张图不超过一页；"
                 "EPS 要等接收后再提交。",
        "summary": "Frontiers 图宽两档：单栏 {w0}、双栏 {w1}。所有图按最终尺寸 "
                   "300 dpi，收 TIFF / JPEG / EPS，RGB，字号 8 pt 以上，"
                   "单张图不超过一页。",
        "notes": [
            {"icon": "layers", "tone": "blue", "title": "只有单栏和双栏",
             "body": "画布按 {w0} 或 {w1} 设置，没有 1.5 栏。"},
            {"icon": "file", "tone": "violet", "title": "EPS 等接收后再交",
             "body": "收 TIFF、JPEG、EPS；EPS 在稿件被接收后再提交。"},
            {"icon": "grid", "tone": "cyan", "title": "统一 300 dpi",
             "body": "不区分图类型，所有图按最终尺寸 300 dpi；颜色为 RGB。"},
            {"icon": "frame", "tone": "amber", "title": "单张不超过一页",
             "body": "一张图的内容不要超过一页；建议放大到 150% 检查发虚和锯齿。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "图是按 72 dpi 做的，放到 {w1} 后严重发虚。",
             "f": "按最终尺寸重新导出到 300 dpi。"
                  "{w1} 宽按 300 dpi 至少要 {px0} 像素。"},
            {"icon": "type",
             "p": "字号只有 6 pt，Frontiers 要求 8 pt 以上。",
             "f": "字号提到 8 pt 以上；面板写成 (A)、(B)、(C)，不要压在图像上。"},
            {"icon": "frame",
             "p": "一张图塞了太多面板，超过一页放不下。",
             "f": "拆成多张图，每张不超过一页，宽度按 {w0} / {w1} 设置。"},
            {"icon": "palette",
             "p": "交的是 CMYK 或带 alpha 的图。",
             "f": "改成 RGB 后重新导出；TIFF / JPEG 不要带 alpha 通道。"},
            {"icon": "alert",
             "p": "肉眼看还行，放大到 150% 全是锯齿。",
             "f": "导出后放大到 150% 自查一遍，有锯齿就从原始数据按 300 dpi 重新导出。"},
        ],
        "faqs": [
            {"q": "Frontiers 的图宽是多少？",
             "a": "单栏 {w0}、双栏 {w1}，没有 1.5 栏。"},
            {"q": "Frontiers 对分辨率的要求是多少？",
             "a": "不区分图类型，所有图按最终尺寸 300 dpi。"},
            {"q": "Frontiers 接受哪些文件格式？",
             "a": "TIFF、JPEG、EPS；EPS 在稿件接收后再提交。"},
            {"q": "Frontiers 图里字号最小多少？",
             "a": "8 pt 以上；面板写 (A)、(B)、(C)，不要压在图像上。"},
            {"q": "Frontiers 对图的大小有限制吗？",
             "a": "单张图不超过一页；建议放大到 150% 检查发虚和锯齿。"},
        ],
    },

    # --------------------------------------------------------------------- MDPI
    "mdpi": {
        "intro": "MDPI 的指南没有写栏宽，也不区分图类型，建议最低 600 dpi；"
                 "常见格式都收，最终统一以 TIFF 发表。",
        "summary": "MDPI 未写明栏宽，也不区分图类型，建议所有图最低 600 dpi。"
                   "收 TIFF / JPEG / PNG，RGB、每通道 8 位，所有字体必须嵌入。"
                   "数字写成 3.7×10⁵ 而不是 3.7e5，图内不放水印和引用编号。",
        "notes": [
            {"icon": "info", "tone": "blue", "title": "指南未写栏宽",
             "body": "MDPI 没有给出栏宽，按目标期刊的版面要求设置画布，"
                     "不要套用别家的 89 / 183 mm。"},
            {"icon": "grid", "tone": "violet", "title": "统一按 600 dpi",
             "body": "不区分图类型，建议所有图最低 600 dpi。"},
            {"icon": "type", "tone": "cyan", "title": "字体必须嵌入",
             "body": "常见格式均可，最终统一以 TIFF 发表；所有字体必须嵌入。"},
            {"icon": "pen", "tone": "amber", "title": "数字与图内文字",
             "body": "数字用 3.7×10⁵ 而非 3.7e5，小数点用点；图内不放水印或引用编号。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "按 300 dpi 导出，MDPI 建议最低 600 dpi。",
             "f": "统一按 600 dpi 重新导出；MDPI 不区分图类型，所有图一个标准。"},
            {"icon": "layers",
             "p": "面板字母写成「左图 / 右图」这类位置描述。",
             "f": "改成 a/b/c/d 或 A/B/C，不要写位置。"},
            {"icon": "type",
             "p": "数字写成 3.7e5，小数点用了逗号。",
             "f": "改成 3.7×10⁵ 这种科学计数写法，小数点用点。"},
            {"icon": "file",
             "p": "字体没有嵌入，换台机器打开就变形。",
             "f": "导出时嵌入全部字体；最终统一交 TIFF。"},
            {"icon": "alert",
             "p": "图里带了水印或者引用编号。",
             "f": "去掉水印和正文引用编号，图内只保留必要标注。"},
        ],
        "faqs": [
            {"q": "MDPI 的图宽是多少？",
             "a": "指南没有写明栏宽，按目标期刊的版面要求设置画布。"},
            {"q": "MDPI 对分辨率的要求是多少？",
             "a": "指南不区分图类型，建议所有图最低 600 dpi。"},
            {"q": "MDPI 接受哪些文件格式？",
             "a": "常见格式均可，收 TIFF、JPEG、PNG；最终统一以 TIFF 发表。"},
            {"q": "MDPI 对图内数字写法有要求吗？",
             "a": "有。数字用 3.7×10⁵ 而非 3.7e5，小数点用点。"},
            {"q": "MDPI 的面板字母怎么写？",
             "a": "a/b/c/d 或 A/B/C，不要写「左图 / 右图」这类位置描述。"},
        ],
    },

    # ---------------------------------------------------------------------- ACS
    "acs": {
        "intro": "ACS 的线稿要 1200 dpi，字号下限只有 4.5 pt；"
                 "不能只用颜色区分信息，计划黑白印刷的图不要交彩色文件。",
        "summary": "ACS 图宽两档：单栏 {w0}、双栏 {w1}，最大高 {maxh} mm"
                   "（含图注）。彩图 300 dpi、灰度 600 dpi、黑白线稿 1200 dpi。"
                   "收 TIFF / JPEG / PNG / EPS，字号 ≥4.5 pt，线宽 ≥0.5 pt。",
        "notes": [
            {"icon": "info", "tone": "blue", "title": "数字来自 JACS 须知",
             "body": "这套数值来自 JACS 的作者须知，多数 ACS 期刊参照执行；"
                     "具体期刊另有规定时以期刊为准。"},
            {"icon": "frame", "tone": "violet", "title": "最大高度含图注",
             "body": "最大高度 {maxh} mm（约 660 pt）是含图注的，"
                     "画图时要给图注留位置。"},
            {"icon": "grid", "tone": "cyan", "title": "三档分辨率",
             "body": "彩图 300 dpi、灰度 600 dpi、黑白线稿 1200 dpi。"},
            {"icon": "palette", "tone": "amber", "title": "不能只靠颜色区分",
             "body": "不能只用颜色区分信息；计划黑白印刷的图不要交彩色文件。"},
        ],
        "rejects": [
            {"icon": "grid",
             "p": "黑白线稿只有 600 dpi，ACS 要求 1200 dpi。",
             "f": "线稿按 1200 dpi 重新导出或直接交矢量。"
                  "{w0} 宽按 300 dpi 是 {px0} 像素，按 1200 dpi 要 {px1200} 像素。"},
            {"icon": "palette",
             "p": "只用颜色区分数据系列，黑白印刷后全都一样。",
             "f": "同时用线型、标记或纹理区分；计划黑白印刷的图直接交灰度文件。"},
            {"icon": "pen",
             "p": "线宽 0.3 pt，印刷后几乎看不见。",
             "f": "线宽提到 ≥0.5 pt。"},
            {"icon": "type",
             "p": "字号 4 pt，低于 ACS 的 4.5 pt 下限。",
             "f": "字号提到 ≥4.5 pt，再确认缩到 {w0} 后仍达标。"},
            {"icon": "frame",
             "p": "图加图注超过了 {maxh} mm。",
             "f": "把图高收到 {maxh} mm 以内（含图注），宽度按 {w0} / {w1} 设置。"},
        ],
        "faqs": [
            {"q": "ACS 的图宽是多少？",
             "a": "单栏 {w0}、双栏 {w1}，最大高度 {maxh} mm（含图注）。"},
            {"q": "ACS 对分辨率的要求是多少？",
             "a": "彩图 300 dpi，灰度 600 dpi，黑白线稿 1200 dpi。"},
            {"q": "ACS 接受哪些文件格式？",
             "a": "TIFF、JPEG、PNG、EPS。"},
            {"q": "ACS 图里字号和线宽有下限吗？",
             "a": "字号 ≥4.5 pt，线宽 ≥0.5 pt。"},
            {"q": "ACS 能用颜色区分数据系列吗？",
             "a": "不能只用颜色。要同时用线型、标记或纹理；计划黑白印刷的图交灰度文件。"},
        ],
    },
}

# 每个期刊在文案里作为「代表宽度」的那一档（用于占位符 {w0}/{px0} 等）
ANCHOR = {
    "science": 0, "cell": 0, "pnas": 0, "ieee": 0, "elsevier": 0,
    "springer": 1, "wiley": 0, "plos": 1, "frontiers": 1, "acs": 0,
}
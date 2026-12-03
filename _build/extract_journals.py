"""把 journal_requirements.py 的 12 个期刊导出为 JSON，供站点生成器使用。"""
import json
import sys
from pathlib import Path

SRC = Path(r"C:\Users\Jiang\.codex\skills\yuankong-plot\scripts")
sys.path.insert(0, str(SRC))

from journal_requirements import JOURNALS, required_pixels  # noqa: E402


def width_value(v):
    if v is None:
        return None
    if isinstance(v, tuple):
        return {"min": v[0], "max": v[1]}
    return {"min": v, "max": v}


def dpi_value(v):
    if v is None:
        return None
    if isinstance(v, tuple):
        return {"min": v[0], "max": v[1]}
    return {"min": v, "max": None}


out = {}
for key, j in JOURNALS.items():
    widths = []
    for w in j.widths:
        wv = width_value(w.width_mm)
        if wv is None:
            continue
        widths.append({"label": w.label, **wv})

    # 像素表：每个宽度在 300 / 600 dpi 下的横向像素
    pixels = []
    for w in j.widths:
        wv = width_value(w.width_mm)
        if wv is None:
            continue
        if wv["min"] == wv["max"]:
            label = f"{w.label} · {wv['min']:g} mm"
            px_w = wv["min"]
            pixels.append({
                "w": label,
                "d300": required_pixels(px_w, 300),
                "d600": required_pixels(px_w, 600),
            })
        else:
            for edge in (wv["min"], wv["max"]):
                label = f"{w.label} · {edge:g} mm"
                pixels.append({
                    "w": label,
                    "d300": required_pixels(edge, 300),
                    "d600": required_pixels(edge, 600),
                })

    out[key] = {
        "key": key,
        "name_zh": j.name_zh,
        "name_en": j.name_en,
        "widths": widths,
        "maxHeight": j.max_height_mm,
        "resolution": {
            "halftone": dpi_value(j.resolution.halftone),
            "grayscale": dpi_value(j.resolution.grayscale),
            "combination": dpi_value(j.resolution.combination),
            "line_art": dpi_value(j.resolution.line_art),
            "vector_preferred": j.resolution.vector_preferred,
            "note": j.resolution.note,
        },
        "file_formats": list(j.file_formats),
        "color_mode": j.color_mode,
        "fonts": list(j.fonts),
        "font_size": (
            None
            if j.font_size is None
            else {"min": j.font_size.min_pt, "max": j.font_size.max_pt}
        ),
        "min_line_width_pt": j.min_line_width_pt,
        "max_file_size_mb": j.max_file_size_mb,
        "panel_label": (
            None
            if j.panel_label is None
            else {
                "case": j.panel_label.case,
                "bold": j.panel_label.bold,
                "parenthesized": j.panel_label.parenthesized,
                "note": j.panel_label.note,
            }
        ),
        "source_url": j.source_url,
        "notes": j.notes,
        "pixels": pixels,
    }

target = Path(__file__).with_name("journals.json")
target.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"wrote {target} ({target.stat().st_size} bytes, {len(out)} journals)")
for k, v in out.items():
    print(f"  {k:10s} widths={len(v['widths'])} pixels={len(v['pixels'])} maxH={v['maxHeight']}")

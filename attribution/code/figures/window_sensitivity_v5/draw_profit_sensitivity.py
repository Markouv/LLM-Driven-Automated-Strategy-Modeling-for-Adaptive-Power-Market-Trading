#!/usr/bin/env python3
"""Draw the profit-only vector figure from archived 354-day experiment results.

L denotes the full backtesting lookback, including design and validation.
No strategy, optimization, or experiment is rerun.
The adaptive methods share a legend; benchmark names and means appear at right.
The physical horizontal-axis length is reduced without changing its numeric scale.
The Baseline and Rolling stochastic 95% confidence intervals are horizontal
light-gray bands on a white plotting background.
"""
from __future__ import annotations

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace


import csv
import json
Path = _workspace.WorkspacePath
import re
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
import numpy as np
import fitz

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/window_sensitivity_v5'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
BASE = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
from utils.code.plot_fonts import paper_font_family
BRANCHES = ("with_attribution", "without_attribution")
START, END = "2024-07-21", "2025-07-09"
SVG_NS = "http://www.w3.org/2000/svg"
INK_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INK_NS)
C = dict(blue="#3D8FBD", red="#F08A78", deep_red="#C4503B",
         black="#000000", gray="#777777", dark_gray="#4D4D4D",
         light_gray="#C0C0C0", grid="#B3B3B3", white="#FFFFFF",
         panel="#FFFFFF")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def configure_fonts():
    family = paper_font_family()
    plt.rcParams.update({
        "font.family": [family], "font.weight": "bold",
        "font.size": 9, "axes.labelweight": "bold", "axes.titleweight": "bold",
        "text.color": C["black"], "axes.labelcolor": C["black"],
        "xtick.color": C["black"], "ytick.color": C["black"],
        "axes.edgecolor": C["black"], "axes.linewidth": .65,
        "mathtext.fontset": "custom", "mathtext.default": "it",
        "mathtext.rm": f"{family}:weight=bold",
        "mathtext.it": f"{family}:style=italic:weight=bold",
        "mathtext.bf": f"{family}:weight=bold",
        "mathtext.bfit": f"{family}:style=italic:weight=bold",
        "mathtext.sf": f"{family}:weight=bold",
        "mathtext.tt": f"{family}:weight=bold", "mathtext.fallback": None,
        "svg.fonttype": "none", "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.facecolor": C["white"], "figure.facecolor": C["white"],
        "axes.unicode_minus": False,
    })


def load_data():
    source_paths = {
        3: BASE / "agent_three_day_v1/groundtruth_gurobi_v1/five_method_profit_summary.csv",
        7: BASE / "agent_three_day_v1/historical_seven_day_same_dates_summary.csv",
        14: BASE / "agent_fourteen_day_v1/full_period_profit_summary.csv",
    }
    summary = {}
    for L, path in source_paths.items():
        summary[L] = {}
        for r in rows(path):
            if r.get("scope_type") not in (None, "full_period", "historical_reference"):
                continue
            assert int(r["n"]) == 50 and int(r["days"]) == 354
            assert r["start_date"] == START and r["end_date"] == END
            summary[L][r["method"]] = {
                k: float(r[k]) for k in ("mean_profit", "ci95_low", "ci95_high", "sample_sd")}
    for L in (7, 14):
        for m in ("fixed", "rolling_stochastic"):
            assert abs(summary[L][m]["mean_profit"]-summary[3][m]["mean_profit"]) < .01
        summary[L]["groundtruth"] = summary[3]["groundtruth"]

    payload = {
        "lookback_symbol": "L", "lookback_definition": "full design-plus-validation backtesting lookback",
        "lookback_days": [3, 7, 14], "period": [START, END], "days": 354,
        "scenarios": 50,
        "profit_unit": "CNY", "plotted_profit_unit": "CNY million",
        "profit_definition": "negative five-component settlement cost; excludes common fixed retail revenue",
        "confidence_interval": "two-sided Student t interval of complete scenario totals, df=49",
        "baseline_ci_display": "horizontal gray band and interval in the right-side Baseline label",
        "rolling_stochastic_ci_display": "horizontal gray band and interval in the right-side Rolling stochastic label",
        "plot_background": "#FFFFFF",
        "comparison_scope": "archived window configurations; not an isolated causal effect of L",
        "summary": summary,
        "display_names": {"fixed": "Baseline", "groundtruth": "Optimal", "rolling_stochastic": "Rolling stochastic"},
        "sources": {str(L): str(path.relative_to(ROOT)) for L, path in source_paths.items()},

    }
    (OUT / "figure_data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    return summary


def semantic_svg(path, label):
    """Keep live text and collect it separately from vector graphics."""
    tree = ET.parse(path)
    root = tree.getroot()
    q = lambda name: f"{{{SVG_NS}}}{name}"
    figure = root.find(f".//{q('g')}[@id='figure_1']")
    parents = {child: parent for parent in root.iter() for child in parent}
    text_groups = []
    for elem in list(figure.iter(q("g"))):
        ident = elem.get("id", "")
        if re.match(r"text_\d+$|text__", ident):
            text_groups.append(elem)
    # Text is moved with any ancestor transform retained. Matplotlib usually
    # positions its text in absolute figure coordinates, but this also handles
    # transformed nested text without changing its placement.
    texts = ET.Element(q("g"), {"id": "editable_text", f"{{{INK_NS}}}label": "Text"})
    for elem in text_groups:
        transforms, parent = [], parents[elem]
        while parent is not figure and parent is not root:
            if parent.get("transform"):
                transforms.insert(0, parent.get("transform"))
            parent = parents[parent]
        parents[elem].remove(elem)
        if transforms:
            wrapper = ET.SubElement(texts, q("g"), {"transform": " ".join(transforms)})
            wrapper.append(elem)
        else:
            texts.append(elem)
    graphics = ET.Element(q("g"), {"id": "vector_graphics", f"{{{INK_NS}}}label": "Graphics"})
    for child in list(figure):
        figure.remove(child)
        graphics.append(child)
    figure.set("id", path.stem)
    figure.set(f"{{{INK_NS}}}groupmode", "layer")
    figure.set(f"{{{INK_NS}}}label", label)
    figure.append(graphics)
    figure.append(texts)
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export(fig, stem, label):
    svg = OUT / f"{stem}.svg"
    pdf = OUT / f"{stem}.pdf"
    fig.savefig(svg, metadata={"Title": label, "Creator": "Kov figure workflow"})
    fig.savefig(pdf, metadata={"Title": label, "Author": "Kov",
                              "Creator": "draw_profit_sensitivity.py", "CreationDate": None})
    plt.close(fig)
    semantic_svg(svg, label)
    doc = fitz.open(pdf)
    page = doc[0]
    page.get_pixmap(dpi=600, alpha=False).save(OUT / f"{stem}.png")
    page.get_pixmap(dpi=200, alpha=False).save(OUT / f"{stem}_preview.png")
    fonts = [dict(basefont=f[3], type=f[2], embedded=bool(doc.extract_font(f[0])[3]))
             for f in page.get_fonts()]
    assert not page.get_images(), "PDF unexpectedly contains raster images"
    assert all(f["embedded"] for f in fonts), "PDF font is not embedded"
    assert all("TimesNewRoman" in f["basefont"] and "Bold" in f["basefont"] for f in fonts)
    doc.close()
    xml = ET.parse(svg)
    assert not xml.findall(f".//{{{SVG_NS}}}image"), "SVG unexpectedly contains bitmap data"
    return {"stem": stem, "svg_live_text_elements": len(xml.findall(f".//{{{SVG_NS}}}text")),
            "pdf_fonts": fonts, "raster_images_in_svg_or_pdf": 0,
            "svg_text_editable": True, "png_dpi": 600, "preview_dpi": 200}


def style_axes(ax):
    ax.set_facecolor(C["white"])
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(width=.65, length=3.2, labelsize=8.6)
    ax.grid(axis="y", color=C["grid"], linewidth=.4, alpha=.55)
    for t in ax.get_xticklabels()+ax.get_yticklabels():
        t.set_fontweight("bold")


def profit_figure(summary):
    fig = plt.figure(figsize=(150/25.4, 95/25.4))
    ax = fig.add_axes([.15, .155, .615, .72])
    ax.set_gid("profit_axes")
    ax.set_xlim(1.8, 15.3)
    ax.set_ylim(13.4, 40)
    ax.set_xticks([3, 7, 14])
    ax.set_yticks([15, 20, 25, 30, 35, 40])
    style_axes(ax)
    ax.set_xlabel(r"Backtesting window, $L$ (days)", labelpad=8, fontsize=9.3)
    ax.set_ylabel("Cumulative settlement profit (CNY million)", labelpad=9, fontsize=9.1)

    benchmark_intervals = {}
    for method, band_id in [("fixed", "baseline_confidence_band_95"),
                            ("rolling_stochastic", "rolling_stochastic_confidence_band_95")]:
        low = summary[3][method]["ci95_low"]/1e6
        high = summary[3][method]["ci95_high"]/1e6
        benchmark_intervals[method] = (low, high)
        band = ax.axhspan(low, high, facecolor=C["light_gray"],
                         alpha=.32, edgecolor="none", zorder=.2)
        band.set_gid(band_id)

    for method, color, dash, name in [
        ("fixed", C["gray"], (0, (1.2, 2)), "Baseline"),
        ("rolling_stochastic", C["dark_gray"], (0, (4, 2, 1, 2)), "Rolling stochastic"),
        ("groundtruth", C["deep_red"], (0, (5, 2)), "Optimal")]:
        mean = summary[3][method]["mean_profit"]/1e6
        line = ax.axhline(mean, color=color, linestyle=dash, linewidth=1.0,
                          label=name, zorder=2)
        line.set_gid(f"benchmark_{method}")
        label_text = f"{name}\n{mean:.2f}"
        if method in benchmark_intervals:
            low, high = benchmark_intervals[method]
            label_text += f" [{low:.2f}, {high:.2f}]"
        label = ax.text(1.035, mean, label_text,
                        transform=ax.get_yaxis_transform(), va="center", ha="left",
                        fontsize=8.3, linespacing=1.22, clip_on=False)
        label.set_gid(f"text__benchmark_{method}")

    adaptive_handles = []
    for branch, color, marker, offset, name in [
        ("with_attribution", C["blue"], "o", -.22, "With attribution"),
        ("without_attribution", C["red"], "s", .22, "Without attribution")]:
        x = np.array([3, 7, 14])+offset
        mean = np.array([summary[L][branch]["mean_profit"] for L in (3, 7, 14)])/1e6
        low = np.array([summary[L][branch]["ci95_low"] for L in (3, 7, 14)])/1e6
        high = np.array([summary[L][branch]["ci95_high"] for L in (3, 7, 14)])/1e6
        result = ax.errorbar(x, mean, yerr=[mean-low, high-mean], fmt=marker,
                            color=color, mfc=color, mec=C["black"], mew=.55,
                            markersize=5.5, elinewidth=1.35, capsize=3.5,
                            capthick=1.15, linestyle="none", zorder=5)
        result.lines[0].set_gid(f"mean_{branch}")
        for j, line in enumerate(result.lines[1]):
            line.set_gid(f"ci_caps_{branch}_{j}")
        for j, collection in enumerate(result.lines[2]):
            collection.set_gid(f"ci_interval_{branch}_{j}")
        adaptive_handles.append(Line2D([], [], color=color, marker=marker,
                                      linestyle="none", markersize=5.5,
                                      markeredgecolor="black", markeredgewidth=.55,
                                      label=name))

    # Only adaptive methods use a legend. Benchmarks are directly labeled.
    fig.legend(handles=adaptive_handles, loc="upper center",
               bbox_to_anchor=(.4575, .975), frameon=False, ncol=2, fontsize=8.8,
               handlelength=1.3, columnspacing=1.7, handletextpad=.55,
               borderaxespad=0)
    return export(fig, "window_profit_sensitivity", "Backtesting-window profit comparison")


def main():
    configure_fonts()
    summary = load_data()
    checks = [profit_figure(summary)]
    (OUT / "export_checks.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2))
    print(json.dumps(checks, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

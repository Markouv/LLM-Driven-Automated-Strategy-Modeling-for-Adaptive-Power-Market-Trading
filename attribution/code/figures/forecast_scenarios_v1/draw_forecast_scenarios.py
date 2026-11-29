#!/usr/bin/env python3
"""Plot archived forecast scenarios over the paper's evaluation periods.

No forecasts, strategies, or profit records are generated or modified.
The first trajectory is selected by ID, without consulting strategy profits.
Both signed daily errors and trajectory MAE use the final projected forecasts.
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


import argparse
import json
Path = _workspace.WorkspacePath
import re
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.text import Text
from matplotlib.ticker import MaxNLocator
import numpy as np
import fitz

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/scenario_figures/forecast_scenarios_v1'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
SVG_NS = "http://www.w3.org/2000/svg"
INK_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INK_NS)
COLORS = {"gray": "#4D4D4D", "blue": "#3D8FBD", "red": "#C4503B",
          "light_red": "#F08A78", "grid": "#B3B3B3", "pulse": "#C0C0C0"}


def configure_fonts():
    from utils.code.plot_fonts import paper_font_family
    family = paper_font_family()
    for style in ("normal", "italic"):
        font_manager.findfont(font_manager.FontProperties(
            family=family, weight="bold", style=style), fallback_to_default=False)
    plt.rcParams.update({
        "font.family": [family], "font.weight": "bold", "font.size": 8.5,
        "axes.labelweight": "bold", "axes.titleweight": "bold",
        "text.color": "black", "axes.labelcolor": "black",
        "xtick.color": "black", "ytick.color": "black",
        "axes.edgecolor": "black", "axes.linewidth": .6,
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.labelsize": 8, "ytick.labelsize": 8,
        "mathtext.fontset": "custom", "mathtext.default": "it",
        "mathtext.rm": family + ":weight=bold",
        "mathtext.it": family + ":style=italic:weight=bold",
        "mathtext.bf": family + ":weight=bold",
        "mathtext.bfit": family + ":style=italic:weight=bold",
        "mathtext.fallback": None,
        "svg.fonttype": "none", "pdf.fonttype": 42,
        "savefig.facecolor": "white", "figure.facecolor": "white",
        "axes.facecolor": "white", "axes.unicode_minus": False,
    })


def load_case(name):
    if name == "shanxi":
        base = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
        start, end, days = "2024-07-21", "2025-07-09", 354
        keys = ["Q", "LT", "DA"]
        labels = ["Load", "LT price", "DA price"]
        colors = [COLORS["gray"], COLORS["blue"], COLORS["red"]]
        units = ["relative load fraction", "CNY/MWh", "CNY/MWh"]
    else:
        base = (ROOT / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1'))
        start, end, days = "2025-06-15", "2025-10-31", 139
        keys = ["da_price", "rt_price", "da_pv", "rt_pv"]
        labels = ["DA price", "RT price", "DA PV", "RT PV"]
        colors = [COLORS["red"], COLORS["blue"], COLORS["gray"], COLORS["light_red"]]
        units = ["USD/MWh", "USD/MWh", "capacity factor", "capacity factor"]
    reference = json.loads((base / "reference.json").read_text())
    with _workspace.mapped_call(np.load, [0], base / "truth.npz") as archive:
        truth = {k: archive[k] for k in archive.files}
    dates = truth["dates"]
    keep = (dates >= start) & (dates <= end)
    assert keep.sum() == days and dates[keep][0] == start and dates[keep][-1] == end
    offset = int(np.flatnonzero(keep)[0])
    assert offset == 14
    if name == "shanxi":
        scale = np.array([next(a["medium"] for a in reference["anchors"]
                              if a["variable"] == k and a["metric"] == "sd") for k in keys])
        meta = json.loads((base / "scenarios/formal/formal_001.json").read_text())
        events = [x["start_day"] for x in meta["events"]]
        pulses = [(x["start_day"], x["duration_days"]) for x in meta["pulses"]]
    else:
        scale = np.array([next(a["medium_sd"] for a in reference["anchors"]
                              if a["variable"] == k) for k in keys])
        meta = json.loads((base / "metadata/formal_001.json").read_text())
        events = [x["start_day"] for x in meta["stages"][1:]]
        pulses = [(x["start_day"], x["days"]) for x in meta["pulses"]]
    files = sorted((base / "scenarios/formal").glob("formal_*.npz"))
    assert len(files) == 50
    maes, normalized_maes, records, daily = [], [], [], None
    for sid, path in enumerate(files, start=1):
        assert path.stem == f"formal_{sid:03d}"
        with _workspace.mapped_call(np.load, [0], path) as archive:
            if name == "shanxi":
                delta = archive["forecast"][keep] - truth["actual"][keep]
                delta[:, :, 0] /= truth["actual"][keep, :, 0]
                errors = [delta[:, :, j] for j in range(len(keys))]
            else:
                assert np.array_equal(archive["dates"], dates)
                errors = [archive[k][keep] - truth[k][keep] for k in keys]
        mae = np.array([np.abs(e).mean() for e in errors])
        maes.append(mae)
        normalized_maes.append(mae / scale)
        if sid == 1:
            daily = np.column_stack([e.mean(axis=1) for e in errors]) / scale
        records.append({"scenario_id": f"{sid:03d}",
                        "mae": dict(zip(keys, mae.tolist())),
                        "normalized_mae": dict(zip(keys, (mae / scale).tolist()))})
    return dict(name=name, base=str(base.relative_to(ROOT)), keys=keys, labels=labels,
                colors=colors, units=units, scale=scale, days=days, dates=dates[keep],
                full_dates=[str(dates[0]), str(dates[-1])], full_days=len(dates),
                start=start, end=end, excluded_initial_days=offset,
                events=events, pulses=pulses, records=records,
                daily=daily, mae=np.array(maes), nmae=np.array(normalized_maes))


def draw_trajectory(ax, data, letter, title):
    ax.set_gid(f"panel_{letter}_trajectory")
    x = np.arange(1, data["days"] + 1)
    offset = data["excluded_initial_days"]
    for boundary in data["events"]:
        pos = boundary - offset + .5
        if .5 < pos < data["days"] + .5:
            ax.axvline(pos, color=COLORS["grid"], linewidth=.65,
                       linestyle=(0, (3, 3)), zorder=0)
    for first, length in data["pulses"]:
        ax.axvspan(first - offset + .5, first + length - offset + .5,
                   facecolor=COLORS["pulse"], alpha=.30, linewidth=0, zorder=0)
    ax.axhline(0, color="black", linewidth=.5, zorder=1)
    for j, (label, color) in enumerate(zip(data["labels"], data["colors"])):
        ax.plot(x, data["daily"][:, j], color=color, linewidth=.85,
                label=label, zorder=3 + j, solid_capstyle="round")
    ax.set_xlim(.5, data["days"] + .5)
    vals = data["daily"]
    span = max(float(vals.max() - vals.min()), .1)
    ax.set_ylim(float(vals.min()) - .07 * span, float(vals.max()) + .09 * span)
    ax.yaxis.set_major_locator(MaxNLocator(5))
    ticks = [1, 60, 120, 180, 240, 300, 354] if data["days"] == 354 else [1, 30, 60, 90, 120, 139]
    ax.set_xticks(ticks)
    ax.set_xlabel("Evaluation day", labelpad=4)
    ax.set_ylabel("Normalized daily error", labelpad=5)
    ax.tick_params(length=3, width=.6, pad=3)
    ax.text(0, 1.235, f"({letter}) {title}", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=9)
    ax.legend(loc="lower left", bbox_to_anchor=(-.006, 1.025), frameon=False,
              ncol=len(data["labels"]), fontsize=7.7, handlelength=1.5,
              handletextpad=.45, columnspacing=1.05, borderaxespad=0)


def draw_distribution(ax, data, letter):
    ax.set_gid(f"panel_{letter}_distribution")
    positions = np.arange(1, len(data["keys"]) + 1)
    plot = ax.boxplot(data["nmae"], positions=positions, widths=.48,
        whis=(0, 100), showfliers=False, patch_artist=True,
        boxprops=dict(edgecolor="black", linewidth=.7),
        medianprops=dict(color="black", linewidth=1.2),
        whiskerprops=dict(color="black", linewidth=.7),
        capprops=dict(color="black", linewidth=.7))
    # Jitter changes only horizontal placement; every saved MAE is plotted.
    rng = np.random.default_rng(20261125)
    for j, color in enumerate(data["colors"]):
        plot["boxes"][j].set_facecolor(color)
        plot["boxes"][j].set_alpha(.17)
        jitter = rng.uniform(-.16, .16, size=50)
        ax.scatter(np.full(50, j + 1) + jitter, data["nmae"][:, j], s=8,
                   facecolor=color, edgecolor="none", alpha=.63, zorder=3,
                   rasterized=False)
    ax.set_xlim(.45, len(positions) + .55)
    ax.set_ylim(0, float(data["nmae"].max()) * 1.12)
    ax.yaxis.set_major_locator(MaxNLocator(5))
    tick_labels = data["labels"] if data["name"] == "shanxi" else ["DA\nprice", "RT\nprice", "DA\nPV", "RT\nPV"]
    ax.set_xticks(positions, tick_labels)
    ax.set_ylabel("Normalized MAE", labelpad=5)
    ax.set_xlabel("Forecast variable", labelpad=4)
    ax.grid(axis="y", linewidth=.35, color=COLORS["grid"], alpha=.45, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=3, width=.6, pad=3)
    ax.text(0, 1.235, f"({letter}) All 50 trajectories", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=9)


def group_editable_svg(path):
    q = lambda tag: f"{{{SVG_NS}}}{tag}"
    tree = ET.parse(path)
    root = tree.getroot()
    for panel in list(root.iter(q("g"))):
        ident = panel.get("id", "")
        if not ident.startswith("panel_"):
            continue
        panel.set(f"{{{INK_NS}}}groupmode", "layer")
        panel.set(f"{{{INK_NS}}}label", ident.replace("_", " "))
        parents = {child: parent for parent in panel.iter() for child in parent}
        texts = ET.Element(q("g"), {"id": ident + "_text", f"{{{INK_NS}}}label": "Text"})
        for elem in list(panel.iter(q("g"))):
            if not re.fullmatch(r"text_\d+", elem.get("id", "")):
                continue
            transforms = []
            parent = parents[elem]
            while parent is not panel:
                if parent.get("transform"):
                    transforms.insert(0, parent.get("transform"))
                parent = parents[parent]
            parents[elem].remove(elem)
            if transforms:
                wrapper = ET.SubElement(texts, q("g"), {"transform": " ".join(transforms)})
                wrapper.append(elem)
            else:
                texts.append(elem)
        graphics = ET.Element(q("g"), {"id": ident + "_graphics", f"{{{INK_NS}}}label": "Graphics"})
        for child in list(panel):
            panel.remove(child)
            graphics.append(child)
        panel.extend([graphics, texts])
    assert not list(root.iter(q("image"))), "Vector SVG must not contain raster images"
    tree.write(path, encoding="utf-8", xml_declaration=True)


def write_documentation(cases):
    payload = dict(selected_example="001 in both cases; selected by ID, not profit",
        forecast_stage="final forecast after the generator's boundary projection",
        normalization="fixed variable-specific medium noise SD from reference.json; not fitted to each trajectory",
        daily_curve="mean of signed native-interval errors within each evaluation day, divided by fixed reference SD",
        distribution="one normalized full-evaluation-period MAE per trajectory and variable; 50 observations",
        pv_aggregation="all native intervals included, including zero-irradiation intervals",
        boxplot="25th and 75th percentiles; median line; whiskers min/max; all 50 trajectory points shown; not confidence intervals",
        event_markers="dashed vertical lines are stage boundaries; gray bands are short pulses in example 001",
        cases={})
    for data in cases:
        payload["cases"][data["name"]] = {
            key: data[key] for key in ["base", "keys", "labels", "units", "days", "full_dates",
                                      "full_days", "start", "end", "excluded_initial_days", "records"]}
        payload["cases"][data["name"]].update(
            normalization_sd=dict(zip(data["keys"], data["scale"].tolist())),
            plotted_dates=data["dates"].tolist(),
            example_daily_normalized_error=data["daily"].tolist())
    (OUT / "figure_data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    caption = "English caption\nForecast-error trajectories and their variability across synthetic scenarios. Panels (a,c) show the daily mean normalized errors of the predetermined example trajectory 001 for the Shanxi retailer and the storage-PV case, respectively. Dashed vertical lines indicate stage transitions and gray bands indicate the two short-duration perturbations. Panels (b,d) show the distribution of full-period normalized mean absolute error (MAE) across all 50 trajectories; each dot represents one trajectory, boxes span the interquartile range, center lines mark medians, and whiskers span the minimum and maximum. Errors are computed from the final forecasts after boundary handling. The normalizing denominator is each variable's fixed medium-level noise standard deviation in the scenario generator, shared across all trajectories. Load errors are relative to reference load; price and PV errors are additive, with PV expressed as a capacity factor. Daily means and MAE include every native interval, including nighttime PV intervals. Shanxi panels use only 21 July 2024 to 9 July 2025 (354 days), with 7-20 July 2024 retained as pre-evaluation history. Storage-PV panels use only 15 June to 31 October 2025 (139 days), with 1-14 June retained as pre-evaluation history. The storage-PV reference data use NYISO-reported PJM interface prices and weather-estimated PV output. These panels describe the synthetic forecast scenarios and do not report trading profits or confidence intervals.\n\n中文图注\n合成预测场景的误差演变及场景间差异。(a,c) 分别展示山西售电商与储能＋光伏案例中预先按编号选取的 001 号轨迹，每日最终预测误差的平均值经固定参考波动尺度归一化；虚线表示阶段边界，灰带表示两次短时冲击。(b,d) 展示全部 50 条轨迹在各自评价期内的归一化平均绝对误差，每个点代表一条轨迹；箱体为四分位区间，中线为中位数，须线覆盖最小值至最大值，并非置信区间。误差均在生成器完成边界处理后计算。负荷误差先除以参考负荷，价格与光伏采用加性误差，光伏以容量因子计；所有变量再除以该变量在生成器中固定的中度噪声标准差。每日平均和全期 MAE 包含全部原生时段，光伏包含夜间零值。山西仅展示 2024-07-21 至 2025-07-09 的 354 天；2024-07-07 至 2024-07-20 的 14 天保留为评价期前历史。储能＋光伏仅展示 2025-06-15 至 2025-10-31 的 139 天；2025-06-01 至 2025-06-14 保留为评价期前历史。后者参考价格来自 NYISO 公布的 PJM 接口，光伏为气象估算出力。\n\nSuggested manuscript wording for the Shanxi horizon\nThe Shanxi experiments are evaluated over the common 354-day period from 21 July 2024 to 9 July 2025. An additional 14 days, from 7 to 20 July 2024, are retained as pre-evaluation history to support initialization and lookback calculations and are excluded from the reported 354-day profit totals.\n\n中文评价口径\n山西案例统一采用 2024 年 7 月 21 日至 2025 年 7 月 9 日的 354 天进行评价。另保留 2024 年 7 月 7 日至 7 月 20 日的 14 天作为评价期前历史，用于初始化与回看计算，不计入统一报告的利润。因此，数据档案覆盖 368 天，论文共同评价期为 354 天；这不意味着所有原始窗口配置都以 14 天作为自己的回看长度，也不改写原 7 天实验曾单独统计 361 天的记录。\n\nReproduction\nRun python code/attribution/code/figures/forecast_scenarios_v1/draw_forecast_scenarios.py from the project root. Input files are read-only. Generated files remain in this standalone preview directory; APEN/apen.tex is not edited.\n"
    (OUT / "caption_and_period_notes.txt").write_text(caption, encoding="utf-8")


def main():
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUT)
    parser.add_argument("--font-scale", type=float, default=1.0,
                        help="Scale text for inclusion in a narrower manuscript column.")
    args = parser.parse_args()
    if args.font_scale <= 0:
        parser.error("--font-scale must be positive")
    OUT = args.output_dir.resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    configure_fonts()
    cases = [load_case("shanxi"), load_case("pjm")]
    write_documentation(cases)
    fig = plt.figure(figsize=(190 / 25.4, 133 / 25.4))
    axes = [fig.add_axes([.085, .60, .535, .30]),
            fig.add_axes([.755, .60, .220, .30]),
            fig.add_axes([.085, .12, .535, .30]),
            fig.add_axes([.755, .12, .220, .30])]
    draw_trajectory(axes[0], cases[0], "a", "Shanxi retailer: scenario 001")
    draw_distribution(axes[1], cases[0], "b")
    draw_trajectory(axes[2], cases[1], "c", "PJM storage + PV: scenario 001")
    draw_distribution(axes[3], cases[1], "d")
    if args.font_scale > 1:
        # Keep headings, two-line category labels, and legends separated when
        # the figure is scaled to the manuscript's 390 pt text width.
        for ax, bounds in zip(axes, [(.085, .615, .535, .28),
                                     (.755, .615, .220, .28),
                                     (.085, .12, .535, .28),
                                     (.755, .12, .220, .28)]):
            ax.set_position(bounds)
        axes[1].set_xticks([1, 2, 3], ["Load", "LT\nprice", "DA\nprice"])
    fig.legend(handles=[Line2D([0], [0], color=COLORS["grid"], linewidth=.8,
                             linestyle=(0, (3, 3)), label="Stage boundary"),
                        Patch(facecolor=COLORS["pulse"], alpha=.30, edgecolor="none",
                              label="Short perturbation")],
               loc="lower center", bbox_to_anchor=(.35, -.002), ncol=2,
               frameon=False, fontsize=7.8, handlelength=2, columnspacing=1.7)
    for artist in fig.findobj(match=Text):
        artist.set_fontsize(artist.get_fontsize() * args.font_scale)
    stem = OUT / "forecast_scenarios"
    fig.savefig(stem.with_suffix(".svg"), metadata={"Date": None})
    fig.savefig(stem.with_suffix(".pdf"), metadata={"Title": "Forecast scenario diagnostics over evaluation periods", "Creator": "Matplotlib"})
    fig.savefig(stem.with_suffix(".png"), dpi=600)
    plt.close(fig)
    group_editable_svg(stem.with_suffix(".svg"))
    doc = fitz.open(stem.with_suffix(".pdf"))
    page = doc[0]
    assert len(doc) == 1 and not page.get_images(full=True)
    fonts = page.get_fonts(full=True)
    assert all("TimesNewRoman" in font[3].replace("-", "") and "Bold" in font[3] for font in fonts), fonts
    page.get_pixmap(matrix=fitz.Matrix(220/72, 220/72), alpha=False).save(OUT / "forecast_scenarios_preview.png")
    qa = {"pdf_pages": 1, "pdf_raster_images": len(page.get_images(full=True)),
          "pdf_fonts": [font[3] for font in fonts], "pdf_vector_paths": len(page.get_drawings()),
          "page_size_points": [page.rect.width, page.rect.height],
          "shanxi_evaluation_days": 354, "pjm_evaluation_days": 139,
          "scenarios_per_case": 50, "example_scenario": "001",
          "font_scale": args.font_scale,
          "visual_review": "pending PDF and SVG render inspection"}
    (OUT / "qa.json").write_text(json.dumps(qa, indent=2) + "\n")
    print(json.dumps(qa, ensure_ascii=False))


if __name__ == "__main__":
    main()

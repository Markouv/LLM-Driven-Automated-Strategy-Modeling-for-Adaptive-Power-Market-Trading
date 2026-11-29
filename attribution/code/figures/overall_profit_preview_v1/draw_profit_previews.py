#!/usr/bin/env python3
"""Draw two standalone profit previews from saved, matched scenario results.

Reads experiment archives only; does not modify the manuscript or run strategies.
Run from any directory with python and this script's path.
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

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
import numpy as np
from scipy.stats import t


OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/paper_figures/overall_profit_preview_v1'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
METHODS = ("with_attribution", "without_attribution", "rolling")
ALL_METHODS = ("fixed", *METHODS)
LABELS = {"with_attribution": "Attribution-guided adaptive",
          "without_attribution": "Non-attribution adaptive",
          "rolling": "Rolling stochastic", "fixed": "Baseline"}
COLORS = {"with_attribution": "#3D8FBD", "without_attribution": "#F08A78",
          "rolling": "#4D4D4D", "fixed": "#777777", "grid": "#B3B3B3"}
CASES = {
    "shanxi": {
        "title": "Shanxi retailer", "currency": "CNY", "days": 354,
        "start": "2024-07-21", "end": "2025-07-09", "lookback_days": 7,
        "daily_source": _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4/comparison_daily.csv'),
        "summary": _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_3d/agent_three_day_v1/historical_seven_day_same_dates_summary.csv'),
        "check_daily": _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_3d/agent_three_day_v1/historical_seven_day_same_dates_daily.csv'),
    },
    "pjm": {
        "title": "PJM storage + PV", "currency": "USD", "days": 139,
        "start": "2025-06-15", "end": "2025-10-31", "lookback_days": 7,
        "daily_source": _workspace.resolve_path('code/attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/summary/daily_profit.csv'),
        "summary": _workspace.resolve_path('code/attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/summary/profit_summary.csv'),
        "check_totals": _workspace.resolve_path('code/attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/summary/profit_by_scenario.csv'),
    },
}
N = 50
T_CRITICAL = float(t.ppf(.975, N - 1))
SVG_NS = "http://www.w3.org/2000/svg"
INK_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INK_NS)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def configure_fonts():
    from utils.code.plot_fonts import paper_font_family
    family = paper_font_family()
    for style in ("normal", "italic"):
        font_manager.findfont(font_manager.FontProperties(
            family=family, weight="bold", style=style), fallback_to_default=False)
    plt.rcParams.update({
        "font.family": [family], "font.weight": "bold", "font.size": 10.5,
        "axes.labelweight": "bold", "axes.titleweight": "bold",
        "axes.titlesize": 11, "axes.labelsize": 10.5,
        "text.color": "#000000", "axes.labelcolor": "#000000",
        "xtick.color": "#000000", "ytick.color": "#000000",
        "xtick.labelsize": 10, "ytick.labelsize": 10,
        "axes.edgecolor": "#000000", "axes.linewidth": .7,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.unicode_minus": False, "svg.fonttype": "none", "pdf.fonttype": 42,
        "savefig.facecolor": "#FFFFFF", "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF", "path.simplify": False,
    })


def statistics(a, axis=0):
    mean = np.mean(a, axis=axis)
    half = T_CRITICAL * np.std(a, axis=axis, ddof=1) / np.sqrt(N)
    return mean, mean - half, mean + half


def read_daily(path, dates):
    lookup = {day: k for k, day in enumerate(dates)}
    values = {m: np.full((N, len(dates)), np.nan) for m in ALL_METHODS}
    for row in rows(path):
        if row["date"] not in lookup:
            continue
        method = row["method"].replace("rolling_stochastic", "rolling")
        if method not in values:
            continue
        scene, day = int(row["scenario_id"]) - 1, lookup[row["date"]]
        assert 0 <= scene < N and np.isnan(values[method][scene, day]), row
        values[method][scene, day] = float(row["profit"])
    assert all(np.isfinite(a).all() for a in values.values()), path
    return values


def load_cases():
    cases = {}
    for name, config in CASES.items():
        dates = np.arange(np.datetime64(config["start"]),
                          np.datetime64(config["end"]) + 1).astype(str).tolist()
        assert len(dates) == config["days"]
        daily = read_daily(ROOT / config["daily_source"], dates)
        totals = {m: values.sum(axis=1) for m, values in daily.items()}
        profit_summary = {}
        for row in rows(ROOT / config["summary"]):
            method = row["method"].replace("rolling_stochastic", "rolling")
            if method not in totals:
                continue
            assert int(row.get("n", row.get("n_scenarios"))) == N
            assert int(row["days"]) == config["days"]
            mean, low, high = statistics(totals[method])
            for actual, sx_field, pjm_field in zip(
                    (mean, low, high),
                    ("mean_profit", "ci95_low", "ci95_high"),
                    ("mean_usd", "ci95_low_usd", "ci95_high_usd")):
                expected = float(row[sx_field if name == "shanxi" else pjm_field])
                assert abs(float(actual) - expected) < .01, (name, method, actual, expected)
            profit_summary[method] = dict(mean=float(mean), ci95_low=float(low), ci95_high=float(high))
        assert set(profit_summary) == set(ALL_METHODS)
        if "check_daily" in config:
            check = read_daily(ROOT / config["check_daily"], dates)
            for method in ALL_METHODS:
                assert np.allclose(daily[method], check[method], rtol=0, atol=1e-6)
        if "check_totals" in config:
            for row in rows(ROOT / config["check_totals"]):
                for method in ALL_METHODS:
                    assert abs(totals[method][int(row["scenario_id"]) - 1] - float(row[method])) < .01
        cumulative = {}
        for method in METHODS:
            # Match each day's methods within scenario before taking cumulative sums.
            paired_daily = daily[method] - daily["fixed"]
            cum = np.column_stack([np.zeros(N), np.cumsum(paired_daily, axis=1)])
            cumulative[method] = statistics(cum)
            assert np.allclose(cum[:, -1], totals[method] - totals["fixed"], rtol=0, atol=1e-6)
        attribution_gain = totals["with_attribution"] - totals["without_attribution"]
        mean, low, high = statistics(attribution_gain)
        paired_summary = dict(mean=float(mean), ci95_low=float(low), ci95_high=float(high),
                              positive_scenarios=int((attribution_gain > 0).sum()),
                              negative_scenarios=int((attribution_gain < 0).sum()),
                              equal_scenarios=int((attribution_gain == 0).sum()))
        cases[name] = dict(**config, dates=dates, daily=daily, totals=totals,
                           profit_summary=profit_summary, cumulative=cumulative,
                           attribution_gain=attribution_gain, paired_summary=paired_summary)
    return cases


def write_data(cases):
    with (OUT / "cumulative_gain_data.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["case", "currency", "evaluation_day", "date", "method",
                         "mean_gain", "ci95_low", "ci95_high"])
        for name, case in cases.items():
            for method, values in case["cumulative"].items():
                for day in range(case["days"] + 1):
                    writer.writerow([name, case["currency"], day,
                                     case["dates"][day - 1] if day else "", method,
                                     *[float(a[day]) for a in values]])
    with (OUT / "paired_attribution_gain.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["case", "currency", "scenario_id", "with_attribution_profit",
                         "without_attribution_profit", "attribution_gain"])
        for name, case in cases.items():
            for scene in range(N):
                writer.writerow([name, case["currency"], f"{scene+1:03d}",
                                 case["totals"]["with_attribution"][scene],
                                 case["totals"]["without_attribution"][scene],
                                 case["attribution_gain"][scene]])
    payload = dict(scenarios_per_case=N, confidence_level=.95, degrees_of_freedom=N-1,
                   student_t_critical=T_CRITICAL, plot_units="million of each case's local currency",
                   cumulative_definition="Cumulative method profit minus cumulative Baseline profit, paired by scenario and date; average across 50 trajectories.",
                   cumulative_interval="Pointwise two-sided Student-t CI of the mean at each evaluation day; not a simultaneous confidence band or a scenario percentile band.",
                   attribution_definition="Full-period Attribution-guided adaptive profit minus Non-attribution adaptive profit within each scenario; 50 unconnected points in original ID order.",
                   scope="Conditional on the saved strategies, synthetic forecast trajectories and shared ground truth; no strategy reruns or Australian results.",
                   cases={})
    for name, case in cases.items():
        payload["cases"][name] = {k: case[k] for k in CASES[name]}
        payload["cases"][name].update(
            daily_rows_per_method=N*case["days"], profit_summary=case["profit_summary"],
            final_cumulative_gain={m:dict(zip(("mean", "ci95_low", "ci95_high"),
                                               [float(a[-1]) for a in values]))
                                   for m,values in case["cumulative"].items()},
            paired_attribution_gain=case["paired_summary"])
    (OUT / "figure_data.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
    return payload


def panel_style(ax, case, letter):
    ax.set_gid("panel_" + letter)
    ax.set_title(f"({letter}) {case['title']}", loc="left", pad=9)
    ax.tick_params(length=3, width=.7, pad=3)
    ax.grid(axis="y", color=COLORS["grid"], alpha=.32, linewidth=.4)
    ax.set_axisbelow(True)


def draw_cumulative(cases):
    fig = plt.figure(figsize=(190/25.4, 83/25.4))
    axes = [fig.add_axes([.105,.24,.365,.61]), fig.add_axes([.605,.24,.365,.61])]
    for ax, (name, case), letter in zip(axes, cases.items(), ("a", "b")):
        panel_style(ax, case, letter)
        x = np.arange(case["days"] + 1)
        low_values, high_values = [0.0], [0.0]
        for method in ("rolling", "without_attribution", "with_attribution"):
            mean, low, high = [a/1e6 for a in case["cumulative"][method]]
            low_values.append(float(low.min()));high_values.append(float(high.max()))
            ax.fill_between(x, low, high, color=COLORS[method], alpha=.16,
                            linewidth=0, zorder=1, gid=name+"_"+method+"_ci95")
            ax.plot(x, mean, color=COLORS[method], linewidth=1.35,
                    linestyle=(0,(4,2)) if method=="rolling" else "-",
                    zorder=3, gid=name+"_"+method+"_mean")
        ax.axhline(0, color=COLORS["fixed"], linewidth=.8,
                   linestyle=(0,(2,2)), zorder=2, gid=name+"_baseline_zero")
        lower, upper = min(low_values), max(high_values)
        span = upper-lower
        ax.set_ylim(lower-.06*span, upper+.07*span)
        ax.set_xlim(0, case["days"])
        ax.set_xticks([0,90,180,270,354] if name=="shanxi" else [0,35,70,105,139])
        ax.yaxis.set_major_locator(MaxNLocator(5, steps=[1,2,2.5,5,10]))
        ax.set_xlabel("Evaluation day", labelpad=5)
        ax.set_ylabel(f"Cumulative profit gain\n({case['currency']} million)", labelpad=6)
    handles = [Line2D([0],[0],color=COLORS[m],lw=1.4,
                       linestyle=(0,(4,2)) if m=="rolling" else "-",label=LABELS[m])
               for m in METHODS]
    handles.append(Line2D([0],[0],color=COLORS["fixed"],lw=.8,
                          linestyle=(0,(2,2)),label="Baseline"))
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.52,.012),
               frameon=False,ncol=4,fontsize=9.7,handlelength=1.8,
               handletextpad=.45,columnspacing=1.2)
    return fig


def draw_paired(cases):
    fig = plt.figure(figsize=(190/25.4, 78/25.4))
    axes = [fig.add_axes([.105,.25,.365,.60]), fig.add_axes([.605,.25,.365,.60])]
    for ax, (name,case), letter in zip(axes,cases.items(),("a","b")):
        panel_style(ax,case,letter)
        x = np.arange(1,N+1)
        gain = case["attribution_gain"] / 1e6
        for positive, color in [(True,COLORS["with_attribution"]),
                                 (False,COLORS["without_attribution"])]:
            select = gain>0 if positive else gain<0
            ax.scatter(x[select],gain[select],s=22,facecolor=color,edgecolor="black",
                       linewidth=.25,zorder=3,rasterized=False,
                       gid=name+("_positive_gains" if positive else "_negative_gains"))
        zero = gain==0
        if zero.any():
            ax.scatter(x[zero],gain[zero],s=22,color=COLORS["fixed"],zorder=3,rasterized=False)
        ax.axhline(0,color="black",linewidth=.8,zorder=2,gid=name+"_zero_gain")
        low, high = min(0,float(gain.min())),max(0,float(gain.max()))
        span=high-low
        ax.set_ylim(low-.08*span,high+.08*span)
        ax.set_xlim(.25,N+.75)
        ax.set_xticks([1,10,20,30,40,50])
        ax.set_xticklabels(["001","010","020","030","040","050"])
        ax.set_yticks([-.5,0,1,2,3] if name=="shanxi" else [-1,0,1,2])
        ax.set_xlabel("Scenario ID",labelpad=5)
        ax.set_ylabel(f"Attribution profit gain\n({case['currency']} million)",labelpad=6)
    fig.legend(handles=[Line2D([0],[0],marker="o",linestyle="none",markersize=4.7,
                               markerfacecolor=COLORS[m],markeredgecolor="black",
                               markeredgewidth=.25,label=label)
                        for m,label in [("with_attribution","Positive gain"),
                                        ("without_attribution","Negative gain")]],
               loc="lower center",bbox_to_anchor=(.52,.015),ncol=2,frameon=False,
               fontsize=10,handletextpad=.35,columnspacing=2.3)
    return fig


def group_svg(path):
    q=lambda tag:f"{{{SVG_NS}}}{tag}"
    tree=ET.parse(path);root=tree.getroot()
    for group in list(root.iter(q("g"))):
        ident=group.get("id","")
        if not (ident.startswith("panel_") or ident=="legend_1"):
            continue
        group.set(f"{{{INK_NS}}}groupmode","layer")
        group.set(f"{{{INK_NS}}}label",ident.replace("_"," "))
        parents={child:parent for parent in group.iter() for child in parent}
        texts=ET.Element(q("g"),{"id":ident+"_text",f"{{{INK_NS}}}label":"Text"})
        for item in list(group.iter(q("g"))):
            if not re.fullmatch(r"text_\d+",item.get("id","")):
                continue
            transforms=[];parent=parents[item]
            while parent is not group:
                if parent.get("transform"):transforms.insert(0,parent.get("transform"))
                parent=parents[parent]
            parents[item].remove(item)
            if transforms:
                ET.SubElement(texts,q("g"),{"transform":" ".join(transforms)}).append(item)
            else:texts.append(item)
        graphics=ET.Element(q("g"),{"id":ident+"_graphics",f"{{{INK_NS}}}label":"Graphics"})
        for item in list(group):group.remove(item);graphics.append(item)
        group.extend([graphics,texts])
    assert not list(root.iter(q("image")))
    assert len(list(root.iter(q("text")))) > 20
    identifiers=[element.get("id") for element in root.iter() if element.get("id")]
    assert len(identifiers)==len(set(identifiers)), "SVG identifiers must be unique"
    tree.write(path,encoding="utf-8",xml_declaration=True)


def export(fig,stem):
    paths={suffix:OUT/f"{stem}.{suffix}" for suffix in ("pdf","svg","png")}
    fig.savefig(paths["svg"],metadata={"Date":None})
    fig.savefig(paths["pdf"],metadata={"Title":stem.replace("_"," "),"Creator":"Matplotlib"})
    fig.savefig(paths["png"],dpi=600)
    plt.close(fig)
    group_svg(paths["svg"])
    doc=fitz.open(paths["pdf"]);page=doc[0]
    assert len(doc)==1 and not page.get_images(full=True)
    fonts=page.get_fonts(full=True)
    assert all("TimesNewRoman" in f[3].replace("-","") and "Bold" in f[3] for f in fonts),fonts
    for f in fonts:
        assert len(doc.extract_font(f[0])[3])>0,"PDF font must be embedded"
    page.get_pixmap(matrix=fitz.Matrix(220/72,220/72),alpha=False).save(OUT/f"{stem}_preview.png")
    text=page.get_text("dict")
    spans=[s for b in text["blocks"] if "lines" in b for line in b["lines"] for s in line["spans"]]
    assert all(s["color"]==0 for s in spans)
    assert all(s["bbox"][0]>=0 and s["bbox"][1]>=0 and
               s["bbox"][2]<=page.rect.width+.01 and s["bbox"][3]<=page.rect.height+.01 for s in spans)
    svg=ET.parse(paths["svg"]).getroot()
    return dict(pdf_pages=1,pdf_raster_images=0,pdf_fonts=[f[3] for f in fonts],
                pdf_vector_paths=len(page.get_drawings()),
                minimum_font_size_pt=round(min(s["size"] for s in spans),2),
                svg_live_text_elements=len(list(svg.iter(f"{{{SVG_NS}}}text"))),
                svg_raster_images=0,figure_size_points=[page.rect.width,page.rect.height],
                visual_review="pending actual PDF and SVG render inspection")


def write_captions(cases):
    sx,pjm=cases["shanxi"]["paired_summary"],cases["pjm"]["paired_summary"]
    text=f"Figure 1 -- Cumulative profit gains relative to Baseline\nCumulative evaluation-period profit gains relative to Baseline for (a) the Shanxi retailer and (b) the PJM storage--PV case. Differences are formed within matched forecast trajectories before cumulation. Lines are means across 50 trajectories; shaded bands are pointwise two-sided 95% Student-t confidence intervals of those means (49 degrees of freedom), not simultaneous confidence bands or trajectory percentile ranges. Baseline is the zero line. Shanxi uses the seven-day-lookback configuration over 21 July 2024--9 July 2025 (354 days); PJM uses 15 June--31 October 2025 (139 days). Day 0 denotes zero accumulated evaluation-period profit. Units are CNY million and USD million, respectively. The pre-evaluation history is excluded from all profits.\n\n图一中文说明\n左侧山西售电商采用7天回看配置和统一354天评价期；右侧PJM储能＋光伏采用139天评价期。每条轨迹先计算方法相对同轨迹Baseline的逐日利润差，再累计。实线/虚线是50条轨迹的平均累计增益，同色浅带为该均值在每个评价日的95% Student-t置信区间（自由度49），不是覆盖整条曲线的同时区间，也不是场景分位数区间。Baseline对应零线。第0天仅表示累计值的起点，不计入评价期前历史利润。两面板币种不同，不能直接比较绝对收益规模。\n\nFigure 2 -- Paired profit gains from attribution\nFull-evaluation-period Attribution-guided adaptive profit minus Non-attribution adaptive profit for each of the 50 matched forecast trajectories. Panels (a,b) use the same Shanxi and PJM evaluation periods as Figure 1. Each unconnected point is one trajectory in its original identifier order; blue and light red indicate positive and negative differences. The horizontal zero line marks equal profits. For Shanxi, the mean difference is {sx['mean'] / 1000000.0:.3f} CNY million (95% CI [{sx['ci95_low'] / 1000000.0:.3f}, {sx['ci95_high'] / 1000000.0:.3f}]), with {sx['positive_scenarios']}/50 positive differences. For PJM, it is {pjm['mean'] / 1000000.0:.3f} USD million (95% CI [{pjm['ci95_low'] / 1000000.0:.3f}, {pjm['ci95_high'] / 1000000.0:.3f}]), with {pjm['positive_scenarios']}/50 positive differences. Confidence intervals describe scenario variation conditional on the shared ground truth and saved strategy runs.\n\n图二中文说明\n每个点表示同一场景下，有归因自适应方法减去无归因自适应方法的全评价期累计利润。保留001—050原始编号，不按收益排序、不连接散点、不删去负差场景。蓝点为正差，浅红点为负差。山西平均增益{sx['mean'] / 1000000.0:.3f}百万元人民币，95%区间[{sx['ci95_low'] / 1000000.0:.3f}, {sx['ci95_high'] / 1000000.0:.3f}]，{sx['positive_scenarios']}/50场景为正；PJM平均增益{pjm['mean'] / 1000000.0:.3f}百万美元，95%区间[{pjm['ci95_low'] / 1000000.0:.3f}, {pjm['ci95_high'] / 1000000.0:.3f}]，{pjm['positive_scenarios']}/50场景为正。\n\nFiles and reproduction\nRun: python code/attribution/code/figures/overall_profit_preview_v1/draw_profit_previews.py\nSources, units and summary values are listed in figure_data.json. CSVs contain plotted curve statistics and all 100 paired differences in original currency units. PDFs are vector originals; SVGs retain grouped, editable text and graphics; PNGs are 600 dpi; previews are rendered from the exported PDFs at 220 dpi. Times New Roman is required to edit the SVGs with the intended font. No paper, appendix, existing figure, strategy or experiment file is edited.\n"
    (OUT/"figure_captions.txt").write_text(text,encoding="utf-8")


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    configure_fonts()
    cases=load_cases()
    payload=write_data(cases)
    qa={"data_checks":"passed; matched scenario/day coverage and archived totals/intervals",
        "manuscript_modified":False,"appendix_added":False,"figures":{}}
    qa["figures"]["cumulative_profit_gain"]=export(draw_cumulative(cases),"cumulative_profit_gain")
    qa["figures"]["paired_attribution_gain"]=export(draw_paired(cases),"paired_attribution_gain")
    write_captions(cases)
    (OUT/"export_checks.json").write_text(json.dumps(qa,indent=2)+"\n")
    print(json.dumps(qa,indent=2))
    print(json.dumps({k:v["paired_attribution_gain"] for k,v in payload["cases"].items()},indent=2))


if __name__=="__main__":
    main()

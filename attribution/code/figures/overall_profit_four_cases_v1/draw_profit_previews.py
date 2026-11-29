#!/usr/bin/env python3
"""Draw the four-case cumulative preview and retain the accepted paired preview.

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
import shutil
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


OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/paper_figures/overall_profit_four_cases_v1'))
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
                           attribution_gain=attribution_gain, paired_summary=paired_summary,
                           n_trajectories=N, estimate_type="mean_over_50_forecast_trajectories")
    return cases


def load_australia():
    """Use new fixed results for both assets, storage rolling v1, thermal rolling v2."""
    base = "code/attribution/results/ANEM/shared/"
    comparison_source = base + "australia_optimal_v1/comparison_daily.csv"
    fixed_source = base + "australia_fixed_v1/daily_profit.csv"
    comparison = list(rows(ROOT / comparison_source))
    fixed = list(rows(ROOT / fixed_source))
    fixed_summary = list(rows(ROOT / (base + "australia_fixed_v1/profit_summary.csv")))
    selected_summary = list(rows(ROOT / (base + "australia_optimal_v1/profit_summary.csv")))
    dates = np.arange(np.datetime64("2025-02-01"), np.datetime64("2026-02-01")).astype(str).tolist()
    cases = {}
    for asset, title in (("thermal", "ANEM thermal"), ("battery", "ANEM storage")):
        selected = [r for r in comparison if r["asset"] == asset]
        fixed_rows = [r for r in fixed if r["asset"] == asset]
        assert len(selected) == len(fixed_rows) == len(dates) == 365
        by_date = {r["date"]: r for r in selected}
        fixed_by_date = {r["date"]: r for r in fixed_rows}
        assert set(by_date) == set(fixed_by_date) == set(dates)
        daily = {m: np.array([[float(by_date[d][m]) for d in dates]]) for m in METHODS}
        # Deliberately replace the selected archive's old battery fixed series.
        daily["fixed"] = np.array([[float(fixed_by_date[d]["profit_aud"]) for d in dates]])
        if asset == "thermal":
            assert np.allclose(daily["fixed"][0], [float(by_date[d]["fixed"]) for d in dates], rtol=0, atol=1e-6)
        rolling_version = "australia_rolling_v1" if asset == "battery" else "australia_rolling_v2"
        rolling_rows = [r for r in rows(ROOT / (base + rolling_version + "/daily_profit.csv")) if r["asset"] == asset]
        assert len(rolling_rows) == 365
        rolling_by_date = {r["date"]: float(r["profit_aud"]) for r in rolling_rows}
        assert set(rolling_by_date) == set(dates)
        assert np.allclose(daily["rolling"][0], [rolling_by_date[d] for d in dates], rtol=0, atol=1e-6)
        totals = {m: a.sum(axis=1) for m, a in daily.items()}
        for method in ALL_METHODS:
            if method == "fixed":
                expected = next(float(r["profit_aud"]) for r in fixed_summary
                                if r["asset"] == asset and r["method"] == "fixed_profit_aud")
            else:
                expected = next(float(r["profit_aud"]) for r in selected_summary
                                if r["asset"] == asset and r["method"] == method)
            assert abs(float(totals[method][0]) - expected) < .01
        cumulative = {}
        for method in METHODS:
            curve = np.r_[0.0, np.cumsum(daily[method][0] - daily["fixed"][0])]
            assert abs(curve[-1] - (totals[method][0] - totals["fixed"][0])) < 1e-5
            cumulative[method] = (curve, None, None)
        cases["australia_" + asset] = dict(
            title=title, currency="AUD", days=365, start=dates[0], end=dates[-1],
            dates=dates, daily=daily, totals=totals, cumulative=cumulative,
            daily_source=comparison_source, baseline_source=fixed_source,
            rolling_source=base + rolling_version + "/daily_profit.csv",
            versions={"fixed": "australia_fixed_v1", "rolling": rolling_version,
                      "with_attribution": "australia_adaptive_v1",
                      "without_attribution": "australia_adaptive_v1"},
            n_trajectories=1, estimate_type="realized_cumulative_profit_on_one_annual_path",
            profit_summary={m: dict(total=float(v[0]), ci95_low=None, ci95_high=None)
                            for m, v in totals.items()},
            paired_summary=dict(total=float(totals["with_attribution"][0] - totals["without_attribution"][0]),
                                ci95_low=None, ci95_high=None))
    return cases


def write_data(cases):
    with (OUT / "cumulative_gain_data.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["case", "currency", "evaluation_day", "date", "method",
                         "cumulative_gain", "ci95_low", "ci95_high", "n_trajectories", "estimate_type"])
        for name, case in cases.items():
            for method, values in case["cumulative"].items():
                for day in range(case["days"] + 1):
                    writer.writerow([name, case["currency"], day,
                                     case["dates"][day - 1] if day else "", method,
                                     *[float(a[day]) if a is not None else "" for a in values],
                                     case["n_trajectories"], case["estimate_type"]])
    payload = dict(confidence_level=.95, degrees_of_freedom=N-1,
                   student_t_critical=T_CRITICAL, plot_units="million of each case's local currency",
                   panel_order=list(cases),
                   cumulative_definition="Cumulative daily method-minus-Baseline profit; actual single path in Australia and mean of matched per-trajectory cumulative differences in Shanxi and PJM.",
                   cumulative_interval="Shanxi and PJM only: pointwise two-sided Student-t CI of the mean, df=49; no simultaneous-band or trajectory-percentile interpretation. Australian cases have no confidence interval.",
                   attribution_definition="Full-period Attribution-guided adaptive profit minus Non-attribution adaptive profit within each scenario; 50 unconnected points in original ID order.",
                   scope="Saved-strategy retrospective comparison. Australian storage uses new fixed and rolling v1, thermal uses new fixed and rolling v2, as selected by the user. Forecast-processing and calibration differences between versions remain. Australian inputs retain offline-corrected energy forecasts, actual FCAS as known and independent daily initial states. No new strategies or experiments are run.",
                   cases={})
    for name, case in cases.items():
        payload["cases"][name] = {k: v for k, v in case.items() if k not in
                                   ("daily", "totals", "cumulative", "attribution_gain", "dates")}
        payload["cases"][name].update(
            daily_rows_per_method=case["n_trajectories"]*case["days"],
            final_cumulative_gain={m:dict(zip(("estimate", "ci95_low", "ci95_high"),
                                               [float(a[-1]) if a is not None else None for a in values]))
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
    fig = plt.figure(figsize=(190/25.4, 147/25.4))
    axes = [fig.add_axes([left,bottom,.365,.31])
            for bottom in (.62,.17) for left in (.105,.605)]
    for ax, (name, case), letter in zip(axes, cases.items(), ("a", "b", "c", "d")):
        panel_style(ax, case, letter)
        x = np.arange(case["days"] + 1)
        low_values, high_values = [0.0], [0.0]
        for method in ("rolling", "without_attribution", "with_attribution"):
            mean, low, high = [a/1e6 if a is not None else None for a in case["cumulative"][method]]
            low_values.append(float((low if low is not None else mean).min()))
            high_values.append(float((high if high is not None else mean).max()))
            if low is not None:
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
        ax.set_xticks([0,35,70,105,139] if name=="pjm" else [0,90,180,270,case["days"]])
        ax.yaxis.set_major_locator(MaxNLocator(5, steps=[1,2,2.5,5,10]))
        ax.set_xlabel("Evaluation day", labelpad=5)
        ax.set_ylabel(f"Cumulative profit gain\n({case['currency']} million)", labelpad=6)
    handles = [Line2D([0],[0],color=COLORS[m],lw=1.4,
                       linestyle=(0,(4,2)) if m=="rolling" else "-",label=LABELS[m])
               for m in METHODS]
    handles.append(Line2D([0],[0],color=COLORS["fixed"],lw=.8,
                          linestyle=(0,(2,2)),label="Baseline"))
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.52,.035),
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
    text=f"Figure 1 -- Cumulative profit gains relative to Baseline\nCumulative evaluation-period profit gains relative to each case's Baseline for (a) ANEM thermal, (b) ANEM storage, (c) the Shanxi retailer and (d) PJM storage--PV. Both Australian cases cover 1 February 2025--31 January 2026 (365 days) and show realized cumulative gains on one annual path without confidence bands. Their Baselines use australia_fixed_v1; Rolling stochastic uses australia_rolling_v2 for thermal and australia_rolling_v1 for storage. Shanxi uses the seven-day-lookback configuration over 21 July 2024--9 July 2025 (354 days); PJM uses 15 June--31 October 2025 (139 days). In panels (c,d), differences are formed within matched forecast trajectories before cumulation; lines are means across 50 trajectories and shaded bands are pointwise two-sided 95% Student-t confidence intervals of those means (49 degrees of freedom), not simultaneous confidence bands or trajectory percentile ranges. Baseline is the zero line, and day 0 denotes zero accumulated evaluation-period profit. Units are AUD million in (a,b), CNY million in (c) and USD million in (d). Pre-evaluation history is excluded from all profits. The comparison uses selected saved versions retrospectively; Australian forecast processing and calibration differ between versions, and Australian runs retain offline-corrected energy forecasts, actual FCAS prices treated as known, and independent daily initial states.\n\n图一中文说明\n上排为澳大利亚火电和储能，均为2025-02-01至2026-01-31的365天实际累计利润增益，不画置信区间。两例Baseline均采用australia_fixed_v1；火电滚动随机采用v2，储能滚动随机采用v1。下排为山西售电商和PJM储能＋光伏，分别采用7天回看配置下的统一354天和139天评价期。两例每条轨迹先计算方法相对同轨迹Baseline的逐日利润差，再累计；曲线是50条轨迹的平均累计增益，同色浅带是逐日均值的95% Student-t置信区间（自由度49），不是整条曲线的同时区间或场景分位数区间。Baseline为零线，第0天仅表示累计起点，不计入评价期前历史利润。各案例使用本币百万单位与各自纵轴，不能直接比较跨市场绝对利润大小。本图是所选存档版本的回溯比较；澳大利亚各版本预测处理与校准流程仍有差异，并沿用离线修正能源预测、FCAS真值已知和独立日初态的实验设置。\n\nFigure 2 -- Paired profit gains from attribution\nFull-evaluation-period Attribution-guided adaptive profit minus Non-attribution adaptive profit for each of the 50 matched forecast trajectories in (a) Shanxi and (b) PJM, matching Figure 1 panels (c,d). Each unconnected point is one trajectory in its original identifier order; blue and light red indicate positive and negative differences. The horizontal zero line marks equal profits. For Shanxi, the mean difference is {sx['mean'] / 1000000.0:.3f} CNY million (95% CI [{sx['ci95_low'] / 1000000.0:.3f}, {sx['ci95_high'] / 1000000.0:.3f}]), with {sx['positive_scenarios']}/50 positive differences. For PJM, it is {pjm['mean'] / 1000000.0:.3f} USD million (95% CI [{pjm['ci95_low'] / 1000000.0:.3f}, {pjm['ci95_high'] / 1000000.0:.3f}]), with {pjm['positive_scenarios']}/50 positive differences. Confidence intervals describe scenario variation conditional on the shared ground truth and saved strategy runs. This accepted two-panel artwork is copied unchanged from the earlier preview.\n\n图二中文说明\n每个点表示同一场景下，有归因自适应方法减去无归因自适应方法的全评价期累计利润。保留001—050原始编号，不按收益排序、不连接散点、不删去负差场景。蓝点为正差，浅红点为负差。山西平均增益{sx['mean'] / 1000000.0:.3f}百万元人民币，95%区间[{sx['ci95_low'] / 1000000.0:.3f}, {sx['ci95_high'] / 1000000.0:.3f}]，{sx['positive_scenarios']}/50场景为正；PJM平均增益{pjm['mean'] / 1000000.0:.3f}百万美元，95%区间[{pjm['ci95_low'] / 1000000.0:.3f}, {pjm['ci95_high'] / 1000000.0:.3f}]，{pjm['positive_scenarios']}/50场景为正。\n\nFiles and reproduction\nRun: python code/attribution/code/figures/overall_profit_four_cases_v1/draw_profit_previews.py\nSources, versions, units and summary values are listed in figure_data.json. CSVs contain plotted curve statistics and all 100 paired differences in original currency units. PDFs are vector originals; SVGs retain grouped, editable text and graphics; PNGs are 600 dpi; previews are rendered from exported PDFs at 220 dpi. Times New Roman is required to edit the SVGs with the intended font. The paired artwork and its CSV are copied unchanged from overall_profit_preview_v1, whose data are checked against the newly read archives. The draw_paired function also retains the original layout for regeneration. No paper, appendix, previous figure, strategy or experiment file is edited.\n"
    (OUT/"figure_captions.txt").write_text(text,encoding="utf-8")


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    configure_fonts()
    scenario_cases=load_cases()
    cases={**load_australia(), **scenario_cases}
    payload=write_data(cases)
    qa={"data_checks":"passed; matched dates/scenarios, archived totals/intervals, new Australian fixed series and explicitly selected rolling versions",
        "manuscript_modified":False,"appendix_added":False,"figures":{}}
    qa["figures"]["cumulative_profit_gain"]=export(draw_cumulative(cases),"cumulative_profit_gain")
    original = OUT.parent / "overall_profit_preview_v1"
    for name in ("paired_attribution_gain.pdf", "paired_attribution_gain.svg", "paired_attribution_gain.png",
                 "paired_attribution_gain_preview.png", "paired_attribution_gain.csv"):
        _workspace.mapped_call(shutil.copyfile, [0, 1], original/name,OUT/name)
        assert (original/name).read_bytes() == (OUT/name).read_bytes()
    for row in rows(OUT / "paired_attribution_gain.csv"):
        expected=scenario_cases[row["case"]]["attribution_gain"][int(row["scenario_id"])-1]
        assert abs(float(row["attribution_gain"])-float(expected)) < 1e-6
    previous_checks=json.loads((original/"export_checks.json").read_text())
    qa["figures"]["paired_attribution_gain"]={**previous_checks["figures"]["paired_attribution_gain"],
        "artwork_unchanged": True, "source_directory": str(original),
        "delivery": "Exact copies of the previously accepted files; original data independently rechecked."}
    write_captions(cases)
    (OUT/"export_checks.json").write_text(json.dumps(qa,indent=2)+"\n")
    print(json.dumps(qa,indent=2))
    print(json.dumps({k:v["final_cumulative_gain"] for k,v in payload["cases"].items()},indent=2))


if __name__=="__main__":
    main()

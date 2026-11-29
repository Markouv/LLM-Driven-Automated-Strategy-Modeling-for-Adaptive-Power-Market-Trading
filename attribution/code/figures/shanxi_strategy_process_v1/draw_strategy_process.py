"""Evidence-based previews for APEN Figures 12 and 13; no experiment reruns.

Run with Python 3.11. Sources are read-only. The manuscript is not modified.
"""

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

Path = _workspace.WorkspacePath
import difflib
import json
import re
import xml.etree.ElementTree as ET

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, FancyArrowPatch
import numpy as np
import pandas as pd

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v1'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4'))
SID = 37
KEY_WEEK = 29
START, END = "2024-07-21", "2025-07-09"
BLUE, RED, GRAY = "#3D8FBD", "#F08A78", "#4D4D4D"
PALE, LIGHT, GRID = "#DFEFF8", "#B8DCEC", "#B3B3B3"
SVG_NS = "http://www.w3.org/2000/svg"
INK_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INK_NS)


def read_json(path):
    return json.loads(path.read_text())


def configure():
    from utils.code.plot_fonts import paper_font_family
    family = paper_font_family()
    for style in ("normal", "italic"):
        font_manager.findfont(font_manager.FontProperties(
            family=family, weight="bold", style=style), fallback_to_default=False)
    plt.rcParams.update({
        "font.family": [family], "font.weight": "bold", "font.size": 8.5,
        "axes.labelweight": "bold", "axes.titleweight": "bold",
        "axes.titlesize": 9.3, "axes.labelsize": 8.8,
        "axes.linewidth": .65, "text.color": "black",
        "axes.labelcolor": "black", "xtick.color": "black", "ytick.color": "black",
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "svg.fonttype": "none", "pdf.fonttype": 42,
        "mathtext.fontset": "custom", "mathtext.rm": family + ":weight=bold",
        "mathtext.it": family + ":style=italic:weight=bold",
        "mathtext.bf": family + ":weight=bold",
        "mathtext.bfit": family + ":style=italic:weight=bold",
        "axes.unicode_minus": False, "path.simplify": False,
        "xtick.major.width": .6, "ytick.major.width": .6,
        "xtick.major.size": 3, "ytick.major.size": 3,
    })


def load_evidence():
    all_daily = _workspace.mapped_call(pd.read_csv, [0], RUN / "comparison_daily.csv")
    all_daily = all_daily[all_daily.date.between(START, END)].copy()
    paired = all_daily.groupby(["scenario_id", "method"]).profit.sum().unstack()
    paired["attribution_gain"] = paired.with_attribution - paired.without_attribution
    paired = paired.sort_values("attribution_gain")
    paired["ascending_rank"] = np.arange(1, 51)
    paired.to_csv(OUT / "case_selection.csv")
    daily = all_daily[all_daily.scenario_id == SID].copy()
    assert len(daily.date.unique()) == 354
    assert len(paired) == 50
    assert daily.groupby("method").size().eq(354).all()
    index = _workspace.mapped_call(pd.read_csv, [0], RUN / "agent_decision_index.csv")
    index = index[(index.scenario_id == SID) & (index.branch == "with_attribution")]
    index = index.set_index("week")
    weeks = []
    for w in range(2, 53):
        folder = RUN / f"with_attribution/{SID:03d}/week_{w:02d}"
        attr_path = folder / "attribution_report.json"
        if not attr_path.exists():
            attr_path = folder / "original_attribution_report.json"
        attr = read_json(attr_path)
        accept = read_json(folder / "economic_acceptance.json")
        code = (folder / "accepted_strategy.py").read_text()
        stages = sorted(folder.glob("deployment_*_solver_inputs.npz"))
        counts = {len(_workspace.mapped_call(np.load, [0], f)["outcomes"]) for f in stages}
        assert len(counts) == 1
        # Actual deployed code and solver inputs, including fallback weeks.
        load_model = "Baseline" if not accept["passed"] else (
            "Ratio" if "x[:,:,0]=current[None,:,0]*(" in code else "Additive")
        assert load_model != "Additive" or "ha[:,:,0]-hf[:,:,0]" in code
        a = attr["monetary_contributions_cny"]
        weeks.append(dict(
            week=w, start_date=index.loc[w, "start_date"], end_date=index.loc[w, "end_date"],
            proposal_information_end=attr["information_end"],
            load_contribution_cny=a["load"], lt_price_contribution_cny=a["lt_price"],
            da_price_contribution_cny=a["da_price"],
            accepted=accept["passed"], validation_gain_cny=accept["cumulative_gain_vs_fixed_cny"],
            load_model=load_model, internal_scenario_count=counts.pop(),
            recorded_evidence=index.loc[w, "evidence"],
            attribution_source=str(attr_path.relative_to(ROOT)),
            strategy_source=str((folder / "accepted_strategy.py").relative_to(ROOT)),
        ))
    weekly = pd.DataFrame(weeks).set_index("week")
    profits = daily.groupby(["week", "method"]).profit.sum().unstack()
    for method in profits:
        weekly[method + "_profit_cny"] = profits[method]
        weekly[method + "_gain_vs_baseline_cny"] = profits[method] - profits.fixed
    weekly.to_csv(OUT / "weekly_process.csv")
    daily.to_csv(OUT / "scenario037_daily.csv", index=False)

    key = RUN / f"with_attribution/{SID:03d}/week_{KEY_WEEK:02d}"
    a = read_json(key / "attribution_report.json")
    inp = read_json(key / "agent_input.json")
    accept = read_json(key / "economic_acceptance.json")
    prev = (key / "previous_strategy.py").read_text()
    revised = (key / "proposal.py").read_text()
    assert revised == (key / "accepted_strategy.py").read_text()
    (OUT / "week29_model_change.diff").write_text("".join(difflib.unified_diff(
        prev.splitlines(True), revised.splitlines(True),
        fromfile="week29/previous_strategy.py", tofile="week29/accepted_strategy.py")))

    validation = pd.DataFrame(accept["daily"])
    deployment = daily[daily.week == KEY_WEEK].pivot(index="date", columns="method", values="profit")
    phase = pd.DataFrame({"date": validation.date, "phase": "Historical validation",
                          "gain_vs_baseline_cny": validation.gain_vs_fixed})
    phase = pd.concat([phase, pd.DataFrame({
        "date": deployment.index, "phase": "Deployment",
        "gain_vs_baseline_cny": (deployment.with_attribution - deployment.fixed).values,
    })], ignore_index=True)
    phase.to_csv(OUT / "week29_validation_and_deployment.csv", index=False)
    components = ["spread_cost", "deficit_cost", "excess_cost", "dev_neg_cost", "dev_pos_cost"]
    totals = daily[daily.week == KEY_WEEK].groupby("method")[components + ["profit"]].sum()
    waterfall = totals.loc["fixed", components] - totals.loc["with_attribution", components]
    net = totals.loc["with_attribution", "profit"] - totals.loc["fixed", "profit"]
    assert np.isclose(waterfall.sum(), net, atol=1e-6)
    assert np.isclose(phase[phase.phase == "Deployment"].gain_vs_baseline_cny.sum(), net)
    assert np.isclose(phase[phase.phase == "Historical validation"].gain_vs_baseline_cny.sum(),
                      accept["cumulative_gain_vs_fixed_cny"])
    pd.DataFrame({"component": components, "profit_gain_vs_baseline_cny": waterfall.values}).to_csv(
        OUT / "week29_profit_decomposition.csv", index=False)
    # Verify that the chosen model change is as described, not a new objective or penalty.
    assert "e[:,:,0]=safe_ratio(ha[:,:,0],hf[:,:,0])" in prev
    assert "e[:,:,0]=ha[:,:,0]-hf[:,:,0]" in revised
    assert "x[:,:,0]=current[None,:,0]*(" in prev
    assert "x[:,:,0]=current[None,:,0]+" in revised
    assert prev.splitlines()[-1] == revised.splitlines()[-1]
    assert "z[:,:,2]*=1.1" in prev and "z[:,:,2]*=1.1" in revised
    assert ".5*e[:,:,2].mean()+.5*np.average" in revised

    summary = {
        "source_run": str(RUN.relative_to(ROOT)), "scenario_id": SID,
        "lookback_days": 7, "evaluation_start": START, "evaluation_end": END,
        "evaluation_days": 354, "evaluation_scenarios": 50,
        "selection": {
            "criterion": "Median-near total paired attribution gain and complete intermediate records",
            "gain_ascending_rank": int(paired.loc[SID, "ascending_rank"]),
            "selected_gain_cny": float(paired.loc[SID, "attribution_gain"]),
            "all_scenarios_median_gain_cny": float(paired.attribution_gain.median()),
            "selection_not_random": True,
        },
        "total_profits_cny": daily.groupby("method").profit.sum().to_dict(),
        "displayed_original_weeks": [2, 52], "displayed_deployment_cycles": 51,
        "last_cycle_days": 4,
        "key_update": {
            "week": KEY_WEEK, "historical_evidence_dates": ["2025-01-19", "2025-01-21"],
            "validation_dates": ["2025-01-22", "2025-01-25"],
            "deployment_dates": ["2025-01-26", "2025-02-01"],
            "baseline_model_attribution_cny": a["monetary_contributions_cny"],
            "historical_load_mae_mw": inp["ordinary_forecast_feedback"]["forecast_error_statistics"]["load"]["mae"],
            "historical_load_ratio_sd": inp["ordinary_forecast_feedback"]["load_ratio_std"],
            "historical_realized_excess_cost_cny": sum(v["excess_cost"] for v in inp["realized_trading_feedback"]),
            "validation_gain_cny": accept["cumulative_gain_vs_fixed_cny"],
            "validation_noninferior_days": accept["noninferior_days"],
            "deployment_gain_cny": net,
            "deployment_profits_cny": totals.profit.to_dict(),
            "deployment_cost_reductions_cny": waterfall.to_dict(),
            "other_simultaneous_change": "Day-ahead error global center changed to 50% overall and 50% recent mean; block coefficient remains 0.30",
            "model_change_source": str(key.relative_to(ROOT)),
        },
        "interpretation": [
            "Attribution heatmap uses absolute signed contributions under the fixed Baseline model, from three completed proposal days.",
            "Signed contribution data are preserved in weekly_process.csv; heatmap magnitude cannot determine correction direction.",
            "Weekly profits are actual deployments, including the week-10 Baseline fallback.",
            "Internal optimization scenario counts differ from the 50 externally generated forecast scenarios.",
            "The week-29 gains compare the entire accepted strategy with Baseline on identical dates; they do not isolate the load-model edit.",
            "Profits omit fixed retail sales revenue common to methods; week-29 net profit is negative for both compared policies.",
            "No new optimization run or parameter search is performed for these figures.",
        ],
    }
    (OUT / "figure_data.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    return weekly, phase, waterfall, summary


def axis(fig, bounds, name):
    ax = fig.add_axes(bounds)
    ax.set_gid("panel_" + name)
    return ax


def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)


def heading(ax, text, y=1.03):
    ax.text(0, y, text, transform=ax.transAxes, ha="left", va="bottom", fontsize=9.3)


def rect(ax, xy, w, h, **kwargs):
    patch = Rectangle(xy, w, h, linewidth=.65, edgecolor="black", **kwargs)
    ax.add_patch(patch)
    return patch


def contiguous(values):
    start = 2
    prev = values[0]
    for week, val in zip(range(3, 53), values[1:]):
        if val != prev:
            yield start, week - 1, prev
            start, prev = week, val
    yield start, 52, prev


def draw_process(weekly, summary):
    fig = plt.figure(figsize=(7.48, 6.35))
    weeks = weekly.index.to_numpy()
    ax = axis(fig, [.133, .638, .773, .286], "weekly_profit")
    heading(ax, "(a) Deployed weekly profit gain | Scenario 037")
    ax.plot(weeks, weekly.with_attribution_gain_vs_baseline_cny / 1e6, color=BLUE,
            lw=1.65, marker="o", markersize=2.6, label="Attribution-guided adaptive", zorder=4)
    ax.plot(weeks, weekly.without_attribution_gain_vs_baseline_cny / 1e6, color=RED,
            lw=1.25, marker="s", markersize=2.2, label="Non-attribution adaptive", zorder=3)
    ax.axhline(0, color=GRAY, lw=.65)
    ax.axvspan(28.5, 29.5, color=PALE, zorder=0)
    ax.annotate("W29", xy=(29, weekly.loc[29, "with_attribution_gain_vs_baseline_cny"] / 1e6),
                xytext=(29, .815), ha="center", va="bottom", fontsize=8.2,
                arrowprops=dict(arrowstyle="-", color="black", lw=.65))
    ax.scatter([10], [0], marker="x", s=32, color="black", linewidths=1, zorder=6)
    ax.text(10, -.057, "Fallback", ha="center", va="top", fontsize=7.6)
    ax.set(xlim=(1.5, 52.5), ylim=(-.105, .90), yticks=[0, .2, .4, .6, .8],
           ylabel="Gain over Baseline\n(million CNY)")
    ax.set_xticks([2, 10, 20, 30, 40, 52], labels=[])
    ax.grid(axis="y", color=GRID, lw=.45, alpha=.35)
    clean(ax)
    ax.legend(loc="upper left", frameon=False, fontsize=8.4, borderaxespad=.1,
              handlelength=2.2, labelspacing=.28)

    heat = axis(fig, [.133, .437, .773, .129], "attribution_magnitudes")
    heading(heat, "(b) Historical attribution magnitude | Baseline model", y=1.07)
    values = weekly[["load_contribution_cny", "lt_price_contribution_cny", "da_price_contribution_cny"]].abs().to_numpy().T / 1000
    cmap = LinearSegmentedColormap.from_list("warm_attribution", ["#ECECEC", "#C6A68F", "#8A5035"])
    mesh = heat.pcolormesh(np.arange(1.5, 53.5), np.arange(4), values,
                          vmin=0, vmax=200, cmap=cmap, shading="flat", rasterized=False,
                          edgecolors="white", linewidth=.24)
    heat.set(xlim=(1.5, 52.5), ylim=(3, 0),
             yticks=[.5, 1.5, 2.5], yticklabels=["Load", "Medium-term\nprice", "Day-ahead\nprice"])
    heat.tick_params(axis="y", length=0, labelsize=7.8)
    heat.set_xticks([])
    for spine in heat.spines.values():
        spine.set_visible(False)
    heat.add_patch(Rectangle((28.5, 0), 1, 3, fill=False, edgecolor="black", lw=1.05))
    cbax = axis(fig, [.925, .437, .013, .129], "attribution_colorbar")
    cb = fig.colorbar(mesh, cax=cbax, ticks=[0, 100, 200])
    cb.solids.set_rasterized(False)
    cb.ax.tick_params(labelsize=7.5, pad=2, length=2)
    cb.outline.set_linewidth(.45)
    cbax.text(.5, 1.10, "10³ CNY", ha="center", va="bottom", fontsize=7.5, transform=cbax.transAxes)

    bands = axis(fig, [.133, .245, .773, .119], "deployed_model_structure")
    heading(bands, "(c) Structure of the deployed optimization model", y=1.09)
    bands.set(xlim=(1.5, 52.5), ylim=(-.15, 2.1))
    band_specs = [
        (weekly.load_model.to_list(), 1.1,
         {"Ratio": "#EFEFEF", "Additive": LIGHT, "Baseline": GRAY},
         {"Ratio": "Load ratio", "Additive": "Additive error", "Baseline": ""}),
        (weekly.internal_scenario_count.to_list(), .13,
         {1: GRAY, 21: "#EFEFEF", 42: PALE}, {1: "", 21: "21", 42: "42"}),
    ]
    for vals, y, colors, labels in band_specs:
        for begin, end, value in contiguous(vals):
            rect(bands, (begin - .5, y), end - begin + 1, .65, facecolor=colors[value])
            if end - begin >= 2:
                bands.text((begin + end) / 2, y + .325, labels[value], ha="center", va="center", fontsize=8)
    bands.text(9, .455, "42", ha="center", va="center", fontsize=7.0)
    bands.set_yticks([1.425, .455], ["Load model", "Internal\nscenarios"])
    bands.tick_params(axis="y", length=0, labelsize=7.8)
    bands.set_xticks([2, 9, 11, 20, 29, 40, 47, 52])
    bands.set_xlabel("Deployment week", labelpad=2.5)
    bands.tick_params(axis="x", labelsize=7.8, pad=2)
    bands.spines[["left", "right", "top", "bottom"]].set_visible(False)
    bands.add_patch(Rectangle((28.5, .10), 1, 1.69, fill=False, edgecolor="black", lw=1.05))

    cards = axis(fig, [.133, .027, .827, .136], "selected_llm_revisions")
    cards.set(xlim=(0, 1), ylim=(0, 1)); cards.axis("off")
    entries = [
        ("W9 | 8 Sep 2024", "DA-price loss: 152.2k CNY\nExpand residual shifts:\n21 to 42 internal scenarios"),
        ("W11 | 22 Sep 2024", "After the W10 fallback:\n30% block + 70% global\nDA-price error center"),
        ("W29 | 26 Jan 2025", "Load loss: 95.1k CNY\nReplace load ratios with\nadditive load errors"),
        ("W47 | 1 Jun 2025", "DA-price MAE: 4.02\nReduce price-error width\nfrom 1.10 to 1.00"),
    ]
    gap, width = .017, (1 - 3 * .017) / 4
    for i, (title, body) in enumerate(entries):
        x = i * (width + gap)
        rect(cards, (x, .01), width, .97, facecolor="white")
        rect(cards, (x, .73), width, .25, facecolor=PALE if i == 2 else "#F5F5F5")
        cards.text(x + width / 2, .855, title, ha="center", va="center", fontsize=8)
        cards.text(x + width / 2, .37, body, ha="center", va="center", fontsize=7.8, linespacing=1.35)
    return fig


def draw_update(phase, waterfall, summary):
    key = summary["key_update"]
    fig = plt.figure(figsize=(7.48, 6.05))
    time = axis(fig, [.09, .905, .87, .067], "chronology")
    time.set(xlim=(0, 1), ylim=(0, 1)); time.axis("off")
    intervals = [(0, .29, "Evidence + proposal", "19–21 Jan 2025", "#F5F5F5"),
                 (.35, .29, "Historical validation", "22–25 Jan 2025", "#F5F5F5"),
                 (.70, .30, "Deployment", "26 Jan–1 Feb 2025", PALE)]
    for x, w, title, dates, fill in intervals:
        rect(time, (x, .06), w, .88, facecolor=fill)
        time.text(x + w / 2, .65, title, ha="center", va="center", fontsize=8.6)
        time.text(x + w / 2, .30, dates, ha="center", va="center", fontsize=8.1)
    for x1, x2 in [(.29, .35), (.64, .70)]:
        arr = FancyArrowPatch((x1 + .006, .50), (x2 - .006, .50), arrowstyle="-|>",
                              mutation_scale=9, lw=.85, color="black")
        arr.set_gid("connector_chronology_" + str(x1)); time.add_patch(arr)

    a = axis(fig, [.105, .611, .285, .216], "historical_evidence")
    heading(a, "(a) Evidence available to the LLM", y=1.10)
    attrs = key["baseline_model_attribution_cny"]
    vals = np.array([attrs["load"], attrs["da_price"], attrs["lt_price"]]) / 1000
    a.barh([2, 1, 0], vals, color=[BLUE, "#B7B7B7", "#B7B7B7"], height=.53)
    a.set_yticks([2, 1, 0], ["Load", "DA\nprice", "MT\nprice"])
    for i, v in zip([2, 1, 0], vals):
        a.text(v + 2.5, i, f"{v:.1f}", va="center", ha="left", fontsize=8.5)
    a.set(xlim=(0, 120), ylim=(-.6, 2.7), xticks=[0, 50, 100],
          xlabel="Profit-loss attribution (10³ CNY)")
    clean(a); a.tick_params(axis="y", length=0)
    a.spines["left"].set_visible(False)
    stats = axis(fig, [.105, .461, .285, .084], "historical_error_statistics")
    stats.axis("off")
    stats.text(0, .97, "Load MAE: 19.16 MW\nLoad-ratio SD: 0.170\nRealized excess cost: 20.38k CNY",
               fontsize=8.3, ha="left", va="top", linespacing=1.38)

    b = axis(fig, [.470, .466, .49, .361], "llm_model_revision")
    b.set(xlim=(0, 1), ylim=(0, 1)); b.axis("off")
    heading(b, "(b) LLM revision | Week 29", y=1.06)
    rect(b, (0, .65), 1, .34, facecolor="white")
    rect(b, (0, .88), 1, .11, facecolor="#F5F5F5")
    b.text(.035, .935, "Previous: load ratio", fontsize=8.6, va="center")
    b.text(.035, .81, "Historical load ratio = actual / forecast", fontsize=8.1, va="center")
    b.text(.5, .707,
           r"$\ell^{\mathrm{(}s\mathrm{)}}=\max\mathrm{\{}0,\widehat{\ell}\,\mathrm{(}c_{\times}+u_{\times}^{\mathrm{(}s\mathrm{)}}\mathrm{)}\mathrm{\}}$",
           ha="center", va="center", fontsize=11)
    b.add_patch(FancyArrowPatch((.5, .645), (.5, .587), arrowstyle="-|>",
                               mutation_scale=9, lw=.85, color="black"))
    revised = rect(b, (0, .244), 1, .34, facecolor="white")
    revised.set_edgecolor(BLUE); revised.set_linewidth(1.0)
    rect(b, (0, .474), 1, .11, facecolor=PALE)
    b.text(.035, .529, "Revised: additive load error", fontsize=8.6, va="center")
    b.text(.035, .406, "Historical load error = actual − forecast", fontsize=8.1, va="center")
    b.text(.5, .300,
           r"$\ell^{\mathrm{(}s\mathrm{)}}=\max\mathrm{\{}0,\widehat{\ell}+c_{+}+u_{+}^{\mathrm{(}s\mathrm{)}}\mathrm{\}}$",
           ha="center", va="center", fontsize=11)
    b.text(.02, .17, "Also: DA-price error center = 50% global + 50% recent;\n30% block adjustment retained.",
           fontsize=7.8, ha="left", va="center", linespacing=1.35)
    b.text(.02, .025, "Joint load–price scenarios; original settlement terms", fontsize=7.8,
           ha="left", va="bottom")
    connectors = axis(fig, [0, 0, 1, 1], "evidence_connection")
    connectors.patch.set_alpha(0); connectors.set_axis_off()
    arr = FancyArrowPatch((.402, .710), (.456, .710), transform=fig.transFigure,
                           arrowstyle="-|>", mutation_scale=10, lw=.9, color="black")
    arr.set_gid("connector_evidence_to_revision"); fig.add_artist(arr)

    c = axis(fig, [.105, .105, .38, .258], "validation_and_deployment")
    heading(c, "(c) Validation and subsequent deployment", y=1.08)
    gains = phase.gain_vs_baseline_cny.to_numpy() / 1000
    c.bar(np.arange(len(gains)), gains, color=["#B7B7B7"] * 4 + [BLUE] * 7, width=.66)
    c.axhline(0, color="black", lw=.6)
    c.axvline(3.5, color="black", lw=.65, linestyle=(0, (3, 2)))
    c.set(xlim=(-.7, 10.7), ylim=(min(-12, gains.min() - 15), max(gains.max() * 1.28, 240)),
          ylabel="Gain over Baseline (10³ CNY)")
    c.set_xticks(np.arange(11), ["22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "1"])
    c.set_xlabel("Day of month (January–February 2025)", labelpad=4)
    c.text(.175, .95, "+181.3k CNY\n4/4 days passed", transform=c.transAxes,
           ha="center", va="top", fontsize=8.2, linespacing=1.3)
    c.text(.68, .95, "+739.5k CNY\nDeployed week", transform=c.transAxes,
           ha="center", va="top", fontsize=8.2, linespacing=1.3)
    clean(c); c.tick_params(axis="x", labelsize=7.6, pad=2)
    c.grid(axis="y", color=GRID, lw=.4, alpha=.25); c.set_axisbelow(True)

    d = axis(fig, [.595, .105, .365, .258], "deployed_profit_decomposition")
    heading(d, "(d) Sources of the deployed profit gain", y=1.08)
    values = waterfall.to_numpy() / 1000
    running = 0
    for i, val in enumerate(values):
        d.bar(i, abs(val), bottom=min(running, running + val), color=BLUE if val >= 0 else RED, width=.65)
        top = max(running, running + val)
        d.text(i, top + 20, f"{val:+.1f}", ha="center", va="bottom", fontsize=7.9)
        running += val
        if i < len(values) - 1:
            d.plot([i + .325, i + .675], [running, running], color="black", lw=.55)
    d.bar(5, running, color=GRAY, width=.65)
    d.text(5, running + 20, f"{running:+.1f}", ha="center", va="bottom", fontsize=7.9)
    d.axhline(0, color="black", lw=.6)
    d.set(xlim=(-.6, 5.7), ylim=(-20, 1040), yticks=[0, 250, 500, 750, 1000],
          ylabel="Contribution to gain (10³ CNY)")
    d.set_xticks(range(6), ["Price\nspread", "Deficit", "Excess", "Negative\ncurve", "Positive\ncurve", "Net\nprofit"])
    clean(d); d.tick_params(axis="x", labelsize=7.5, pad=3)
    d.grid(axis="y", color=GRID, lw=.4, alpha=.25); d.set_axisbelow(True)
    return fig


def group_svg(path):
    q = lambda tag: f"{{{SVG_NS}}}{tag}"
    tree = ET.parse(path); root = tree.getroot()
    for group in list(root.iter(q("g"))):
        ident = group.get("id", "")
        if not ident.startswith("panel_"):
            continue
        group.set(f"{{{INK_NS}}}groupmode", "layer")
        group.set(f"{{{INK_NS}}}label", ident.replace("_", " "))
        parents = {child: parent for parent in group.iter() for child in parent}
        texts = ET.Element(q("g"), {"id": ident + "_text", f"{{{INK_NS}}}label": "Text"})
        for item in list(group.iter(q("g"))):
            if not re.fullmatch(r"text_\d+", item.get("id", "")):
                continue
            transforms = []; parent = parents[item]
            while parent is not group:
                if parent.get("transform"):
                    transforms.insert(0, parent.get("transform"))
                parent = parents[parent]
            parents[item].remove(item)
            if transforms:
                ET.SubElement(texts, q("g"), {"transform": " ".join(transforms)}).append(item)
            else:
                texts.append(item)
        graphics = ET.Element(q("g"), {"id": ident + "_graphics", f"{{{INK_NS}}}label": "Graphics"})
        for item in list(group):
            group.remove(item); graphics.append(item)
        group.extend([graphics, texts])
    for element in root.iter(q("g")):
        if element.get("id", "").startswith("connector_"):
            element.set(f"{{{INK_NS}}}label", "Connections")
    assert not list(root.iter(q("image")))
    ids = [e.get("id") for e in root.iter() if e.get("id")]
    assert len(ids) == len(set(ids))
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export(fig, name):
    fig.savefig(OUT / (name + ".pdf"), metadata={"Title": name.replace("_", " "), "Creator": "Matplotlib"})
    fig.savefig(OUT / (name + ".svg"), metadata={"Date": None})
    fig.savefig(OUT / (name + ".png"), dpi=600)
    plt.close(fig)
    group_svg(OUT / (name + ".svg"))
    doc = fitz.open(OUT / (name + ".pdf")); page = doc[0]
    assert len(doc) == 1 and not page.get_images(full=True)
    fonts = page.get_fonts(full=True)
    assert all("TimesNewRoman" in f[3].replace("-", "") and "Bold" in f[3] for f in fonts), fonts
    assert all(len(doc.extract_font(f[0])[3]) > 0 for f in fonts)
    spans = [s for b in page.get_text("dict")["blocks"] if "lines" in b
             for line in b["lines"] for s in line["spans"]]
    assert all(s["color"] == 0 for s in spans)
    outside = [s["text"] for s in spans if s["bbox"][0] < 0 or s["bbox"][1] < 0 or
               s["bbox"][2] > page.rect.width + .01 or s["bbox"][3] > page.rect.height + .01]
    assert not outside, outside
    page.get_pixmap(matrix=fitz.Matrix(220 / 72, 220 / 72), alpha=False).save(OUT / (name + "_preview.png"))
    svg = ET.parse(OUT / (name + ".svg")).getroot()
    return dict(pdf_pages=1, pdf_raster_images=0, pdf_fonts=[f[3] for f in fonts],
                pdf_vector_paths=len(page.get_drawings()), svg_raster_images=0,
                svg_live_text_elements=len(list(svg.iter(f"{{{SVG_NS}}}text"))),
                minimum_font_size_pt=round(min(s["size"] for s in spans), 2),
                visual_review="Pending actual PDF and SVG render inspection")


def write_notes(summary):
    (OUT / "captions_and_notes.txt").write_text("FIGURE 12 — Continuous strategy adaptation in Shanxi forecast scenario 037.\n\n(a) Realized weekly profit gains of the attribution-guided and non-attribution adaptive strategies over Baseline, using the common 354-day evaluation period (21 July 2024–9 July 2025). The original run's week numbers 2–52 are retained; week 52 contains four days. The cross marks the attribution-guided branch's Baseline fallback in week 10. (b) Absolute monetary contributions of load, medium-term price, and day-ahead price errors, calculated under the fixed Baseline model from the three completed days available for each proposal. The heatmap shows magnitudes, not correction directions; the signed contributions are provided in weekly_process.csv. (c) Actual deployed load-error formulation and number of internal optimization scenarios per day. Grey cells at week 10 denote the deployed deterministic Baseline. Internal optimization scenarios are distinct from the 50 externally generated forecast scenarios. The cards give selected recorded LLM revisions. MAE in the last card is in CNY/MWh; 1.10 and 1.00 multiply the empirical day-ahead price residuals. The black rectangle identifies week 29, expanded in Figure 13.\n\nScenario 037 is the 25th of 50 scenarios when the 354-day attribution-guided minus non-attribution profit gain is sorted in ascending order. Its gain is CNY 1,103,964.79, compared with the across-scenario median of CNY 1,123,021.63. It is a median-near illustrative case, selected using its final paired gain and completeness of intermediate records, not a random sample.\n\nFIGURE 13 — Evidence, model revision, and deployment outcomes for week 29 in scenario 037.\n\nThe LLM uses 19–21 January 2025 to propose a revision, the candidate is validated on 22–25 January, and the accepted strategy is deployed on 26 January–1 February. (a) Historical monetary attribution under the fixed Baseline model identifies load errors as the largest of the three input contributions. The accompanying statistics come from the same three historical days; the excess cost is from the previously deployed strategy. (b) The recorded code replaces a multiplicative load-error representation with an additive representation. In the previous-model formula, ell^(s) is an internal load scenario, ell-hat is the current load forecast, c_cross is the estimated ratio center including its time-block adjustment, and u_cross^(s) is a centered ratio residual. In the revised-model formula, ell^(s) and ell-hat have the same meanings, c_plus is the estimated additive-error center including its time-block adjustment, and u_plus^(s) is a centered additive residual in MW. Index s denotes an internal optimization scenario. Both constructions are truncated at zero. The load center uses a recent-day-weighted mean plus 40% of the six-hour-block deviation from the overall mean. Joint load and price residuals are shifted together within each six-hour block. The same update also changes the day-ahead error center to an equal mixture of the overall and recent-day-weighted means, retaining its 30% block adjustment. Original settlement coefficients, shared external bid bounds, and the expected-settlement-cost objective remain unchanged. (c) Daily gains over Baseline during historical validation and subsequent deployment. The candidate passes all four validation days. (d) The deployed-week gain is decomposed into reductions in five settlement-cost components; positive values increase profit and negative values decrease it. The cost reductions sum exactly to the net profit gain.\n\nThe validation and deployed-week gains are CNY 181,324.25 and 739,519.20. Deployed-week profits are CNY -1,875,785.93 for Baseline and CNY -1,136,266.73 for the attribution-guided strategy. Thus the improvement is a reduction in loss, not a positive absolute weekly profit. These comparisons concern the complete accepted strategy versus Baseline on the same dates, not the isolated causal effect of replacing load ratios with additive errors. The recorded diagnosis motivates the modification; no additional counterfactual optimization experiment is performed here.\n\nDATA AND DELIVERY\n\nRead-only sources: code/attribution/results/SHANXI/retailer/baseline_and_reference/agent_full_period_v4.\nReproduce with: python3.11 code/attribution/code/figures/shanxi_strategy_process_v1/draw_strategy_process.py\nPDF and SVG are vector originals; SVG text is editable and grouped by semantic panel. PNG files are 600 dpi. Lightweight previews are rendered from the exported PDFs. Times New Roman Bold and Bold Italic are embedded in the PDFs and required for editing SVGs with the intended typefaces. All data tables and model diffs are derived from saved records; no policy is retrained or re-optimized. APEN/apen.tex, APEN-response, and existing paper figures are not modified.\n")


if __name__ == "__main__":
    configure()
    weekly, phase, waterfall, summary = load_evidence()
    checks = {
        "figure12_strategy_process": export(draw_process(weekly, summary), "figure12_strategy_process"),
        "figure13_key_update": export(draw_update(phase, waterfall, summary), "figure13_key_update"),
    }
    write_notes(summary)
    (OUT / "export_checks.json").write_text(json.dumps(checks, indent=2))
    print(json.dumps({"output": str(OUT), "checks": checks}, indent=2))

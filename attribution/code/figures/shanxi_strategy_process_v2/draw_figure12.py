"""Figure 12 only: maximum paired attribution-gain case and objective revisions.

Reads archived results without re-running an optimizer. Figure 13 and manuscript
files are not opened for writing. Uses the established v1 vector-export style.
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
import importlib.util
import difflib
import json

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, FancyArrowPatch

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v2'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4'))
STYLE = OUT.parent / "shanxi_strategy_process_v1/draw_strategy_process.py"
spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "existing_figure_style", STYLE)
style = importlib.util.module_from_spec(spec)
spec.loader.exec_module(style)
style.OUT = OUT
BLUE, RED, GRAY, PALE, LIGHT, GRID = (
    style.BLUE, style.RED, style.GRAY, style.PALE, style.LIGHT, style.GRID)
START, END = "2024-07-21", "2025-07-09"
SELECTED_WEEKS = [2, 10, 11]


def load():
    daily_all = _workspace.mapped_call(pd.read_csv, [0], RUN / "comparison_daily.csv")
    daily_all = daily_all[daily_all.date.between(START, END)].copy()
    rank = daily_all.groupby(["scenario_id", "method"]).profit.sum().unstack()
    rank["attribution_gain_cny"] = rank.with_attribution - rank.without_attribution
    rank = rank.sort_values("attribution_gain_cny", ascending=False)
    rank["descending_rank"] = np.arange(1, len(rank) + 1)
    assert len(rank) == 50
    sid = int(rank.index[0])
    assert sid == 45
    rank.to_csv(OUT / "case_selection.csv")
    daily = daily_all[daily_all.scenario_id == sid].copy()
    assert daily.groupby("method").size().eq(354).all()
    daily.to_csv(OUT / "scenario045_daily.csv", index=False)
    profit = daily.groupby(["week", "method"]).profit.sum().unstack()
    records = []
    revisions = []
    index = _workspace.mapped_call(pd.read_csv, [0], RUN / "agent_decision_index.csv")
    index = index[(index.scenario_id == sid) & (index.branch == "with_attribution")].set_index("week")
    for week in range(2, 53):
        folder = RUN / f"with_attribution/{sid:03d}/week_{week:02d}"
        attr_path = folder / "attribution_report.json"
        if not attr_path.exists():
            attr_path = folder / "original_attribution_report.json"
        attr = json.loads(attr_path.read_text())
        accept = json.loads((folder / "economic_acceptance.json").read_text())
        data_files = sorted(folder.glob("deployment_*_solver_inputs.npz"))
        assert len(data_files) == int(index.loc[week, "deployment_days"])
        counts = set()
        for filename in data_files:
            z = _workspace.mapped_call(np.load, [0], filename)
            n = len(z["outcomes"]); counts.add(n)
            weights = z["weights"] if len(z["weights"]) else np.ones(n) / n
            assert np.isclose(weights.sum(), 1)
            if week in [2, 10, 11]:
                assert z["outcomes"].shape == ({2: 7, 10: 21, 11: 42}[week], 24, 3)
                expected = (np.repeat([.25, .5, .25], 7) / 7 if week == 10 else np.ones(n) / n)
                assert np.allclose(weights, expected)
        assert len(counts) == 1
        contributions = attr["monetary_contributions_cny"]
        r = dict(week=week, start_date=index.loc[week, "start_date"], end_date=index.loc[week, "end_date"],
                 proposal_information_end=attr["information_end"],
                 accepted=accept["passed"], internal_scenarios=counts.pop(),
                 load_contribution_cny=contributions["load"],
                 lt_price_contribution_cny=contributions["lt_price"],
                 da_price_contribution_cny=contributions["da_price"],
                 validation_gain_cny=accept["cumulative_gain_vs_fixed_cny"],
                 validation_noninferior_days=accept["noninferior_days"],
                 recorded_evidence=index.loc[week, "evidence"],
                 source_folder=str(folder.relative_to(ROOT)))
        for method in profit:
            r[method + "_profit_cny"] = float(profit.loc[week, method])
            r[method + "_gain_vs_baseline_cny"] = float(profit.loc[week, method] - profit.loc[week, "fixed"])
        records.append(r)
        if week in SELECTED_WEEKS:
            before = (folder / "previous_strategy.py").read_text()
            after = (folder / "proposal.py").read_text()
            assert after == (folder / "accepted_strategy.py").read_text()
            diff_file = OUT / f"week{week:02d}_model_change.diff"
            diff_file.write_text("".join(difflib.unified_diff(
                before.splitlines(True), after.splitlines(True),
                fromfile=f"week_{week:02d}/previous_strategy.py", tofile=f"week_{week:02d}/accepted_strategy.py")))
            first_npz = _workspace.mapped_call(np.load, [0], data_files[0])
            n = len(first_npz["outcomes"])
            weights = first_npz["weights"] if len(first_npz["weights"]) else np.ones(n) / n
            trace = json.loads(data_files[0].with_name(data_files[0].name.replace("inputs.npz", "trace.json")).read_text())
            # The backend creates four assessment-cost inequalities per scenario
            # and eight other constraints (including its tie-preservation row).
            assert all(h["internal_scenarios"] == n for h in trace["hourly"])
            assert all(h["constraints"] == 4 * n + 8 for h in trace["hourly"])
            revisions.append(dict(week=week, source_folder=str(folder.relative_to(ROOT)),
                                  start_date=r["start_date"], internal_scenarios=n,
                                  scenario_weights=weights.tolist(),
                                  assessment_cost_inequalities_per_hour=4*n,
                                  all_solver_constraints_per_hour=4*n+8,
                                  validation_gain_cny=r["validation_gain_cny"],
                                  validation_noninferior_days=r["validation_noninferior_days"],
                                  recorded_evidence=r["recorded_evidence"]))
    weekly = pd.DataFrame(records).set_index("week")
    weekly.to_csv(OUT / "weekly_process.csv")
    summary = dict(
        source_run=str(RUN.relative_to(ROOT)), scenario_id=sid, selection_criterion="Maximum 354-day with-attribution minus without-attribution total profit",
        selected_after_observing_final_gain=True, lookback_days=7, number_of_forecast_scenarios=50,
        evaluation_dates=[START, END], evaluation_days=354,
        scenario_profits_cny=rank.loc[sid, profit.columns].to_dict(),
        attribution_gain_cny=float(rank.loc[sid, "attribution_gain_cny"]),
        selected_model_revisions=revisions,
        interpretation=[
            "This is the maximum-gain illustrative case, not a median or randomly selected case.",
            "Selected revisions change the internal scenario support and probabilities used to evaluate the expected settlement-cost objective.",
            "Four assessment-cost epigraph inequalities are instantiated for each scenario and each hour; counts are not the total number of optimization constraints.",
            "No new penalty term, rule threshold, or bidding-decision type is introduced by these three revisions.",
            "Week10 and Week11 also change the day-ahead block-mean correction (0.20 to 0.40, then 0.40 to 0.15). Those simultaneous changes remain recorded in the diffs and caption.",
            "The 7/21/42 internal scenarios are optimization inputs, distinct from the 50 external forecast scenarios.",
            "One candidate in Week26 fails the historical noninferiority requirement, so the actual deployed strategy for that week is Baseline.",
            "Weekly profit comparisons evaluate full deployed strategies, not isolated causal effects of the three highlighted revisions.",
            "Figure13 remains the previous scenario037 preview and is intentionally not updated in this task.",
        ])
    (OUT / "figure_data.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    return weekly, summary


def draw(weekly):
    fig = plt.figure(figsize=(7.48, 6.65))
    dates = pd.to_datetime(weekly.start_date)
    x = mdates.date2num(dates)
    start_num, end_num = mdates.date2num(pd.to_datetime([START, END]))
    bounds = (start_num - 3, end_num + 2)
    ticks = pd.to_datetime([START, "2024-09-15", "2024-11-10", "2025-01-05", "2025-03-02", "2025-05-04", END])

    ax = style.axis(fig, [.135, .717, .765, .222], "weekly_profit")
    style.heading(ax, "(a) Weekly profit gain | Scenario 045", y=1.05)
    ax.plot(x, weekly.with_attribution_gain_vs_baseline_cny / 1e6,
            color=BLUE, lw=1.65, marker="o", ms=2.6, label="Attribution-guided adaptive", zorder=4)
    ax.plot(x, weekly.without_attribution_gain_vs_baseline_cny / 1e6,
            color=RED, lw=1.25, marker="s", ms=2.2, label="Non-attribution adaptive", zorder=3)
    ax.axhline(0, color=GRAY, lw=.65)
    # The dates identify the weeks' first deployment day, never proposal dates.
    left = mdates.date2num(pd.Timestamp(weekly.loc[10, "start_date"]))
    right = mdates.date2num(pd.Timestamp(weekly.loc[11, "end_date"])) + 1
    ax.axvspan(left, right, facecolor=PALE, zorder=0)
    fallback = mdates.date2num(pd.Timestamp(weekly.loc[26, "start_date"]))
    ax.scatter([fallback], [0], marker="x", s=32, color="black", lw=1, zorder=5)
    ax.text(fallback, -.06, "Week26: Baseline", ha="center", va="top", fontsize=7.6)
    ax.set(xlim=bounds, ylim=(-.16, 1.13), yticks=[0, .2, .4, .6, .8, 1.0],
           ylabel="Gain over Baseline\n(million CNY)")
    ax.set_xticks(mdates.date2num(ticks), [d.strftime("%d %b\n%Y") for d in ticks])
    ax.set_xlabel("Date", labelpad=3)
    ax.grid(axis="y", color=GRID, lw=.4, alpha=.35)
    style.clean(ax); ax.tick_params(axis="x", labelsize=7.6, pad=3)
    ax.legend(loc="upper left", frameon=False, fontsize=8.3,
              borderaxespad=.15, labelspacing=.3, handlelength=2.2)

    heat = style.axis(fig, [.135, .490, .765, .112], "historical_attribution")
    style.heading(heat, "(b) Historical attribution magnitude | Baseline model", y=1.10)
    data = weekly[["load_contribution_cny", "lt_price_contribution_cny", "da_price_contribution_cny"]].abs().to_numpy().T / 1000
    edges = np.r_[x, end_num + 1]
    cmap = LinearSegmentedColormap.from_list("warm_attribution", ["#ECECEC", "#C6A68F", "#8A5035"])
    vmax = np.ceil(data.max() / 100) * 100
    mesh = heat.pcolormesh(edges, np.arange(4), data, vmin=0, vmax=vmax,
                          cmap=cmap, edgecolors="white", lw=.24, shading="flat", rasterized=False)
    heat.set(xlim=bounds, ylim=(3, 0), yticks=[.5, 1.5, 2.5],
             yticklabels=["Load", "Medium-term\nprice", "Day-ahead\nprice"])
    heat.set_xticks([]); heat.tick_params(axis="y", length=0, labelsize=7.8)
    for s in heat.spines.values(): s.set_visible(False)
    heat.add_patch(Rectangle((left, 0), right-left, 3, fill=False, ec="black", lw=.8))
    cbax = style.axis(fig, [.922, .490, .013, .112], "attribution_colorbar")
    cb = fig.colorbar(mesh, cax=cbax, ticks=[0, vmax/2, vmax])
    cb.solids.set_rasterized(False); cb.outline.set_linewidth(.45)
    cb.ax.tick_params(labelsize=7.5, pad=2, length=2)
    cbax.text(.5, 1.14, "10³ CNY", transform=cbax.transAxes, ha="center", va="bottom", fontsize=7.6)

    # Replace the old scenario-count strip with explicit changes to the objective.
    flow = style.axis(fig, [.085, .038, .875, .365], "objective_revision_timeline")
    flow.set(xlim=(0, 1), ylim=(0, 1)); flow.axis("off")
    style.heading(flow, "(c) LLM revisions to the expected settlement-cost objective", y=1.025)
    flow.text(.5, .944, "Scenario settlement cost = price-spread settlement + four assessment costs",
              ha="center", va="center", fontsize=8.0)
    width, gap, y0, height = .302, .047, .145, .73
    descriptions = [
        ("Week2 | 21 Jul 2024", "Use same-hour scenarios", "21 to 7 internal scenarios", 7,
         r"$\min_{\mathbf{x}}\;\frac{1}{7}\sum_{s=1}^{7}C_s\mathrm{(}\mathbf{x}\mathrm{)}$",
         [0], [1.0], ["0 h"]),
        ("Week10 | 15 Sep 2024", "Weight nearby-hour scenarios", "7 to 21 internal scenarios", 21,
         r"$\min_{\mathbf{x}}\;\sum_{s=1}^{21}w_s C_s\mathrm{(}\mathbf{x}\mathrm{)}$",
         [-1, 0, 1], [.25, .50, .25], ["−1 h", "0 h", "+1 h"]),
        ("Week11 | 22 Sep 2024", "Expand to six hour shifts", "21 to 42 internal scenarios", 42,
         r"$\min_{\mathbf{x}}\;\frac{1}{42}\sum_{s=1}^{42}C_s\mathrm{(}\mathbf{x}\mathrm{)}$",
         [0, 1, 2, 3, 4, 5], [1/6]*6, ["0", "1", "2", "3", "4", "5"]),
    ]
    for i, (title, desc, size, n, formula, shifts, weights, labels) in enumerate(descriptions):
        xx = i * (width + gap)
        style.rect(flow, (xx, y0), width, height, facecolor="white")
        style.rect(flow, (xx, .765), width, .11, facecolor=PALE)
        flow.text(xx + width/2, .820, title, ha="center", va="center", fontsize=8.2)
        flow.text(xx + width/2, .710, desc, ha="center", va="center", fontsize=8.2)
        flow.text(xx + width/2, .653, size, ha="center", va="center", fontsize=7.7)
        flow.text(xx + width/2, .531, formula, ha="center", va="center", fontsize=10.5)
        flow.text(xx + width/2, .407, "Objective weight by hour shift", ha="center", va="center", fontsize=7.5)
        bar_left, bar_right = xx + .043, xx + width - .043
        centers = np.linspace(bar_left + .02, bar_right - .02, len(shifts)) if len(shifts) > 1 else [(bar_left+bar_right)/2]
        bar_width = min(.038, (bar_right-bar_left) / max(2, len(shifts)) * .65)
        for cx, probability, lab in zip(centers, weights, labels):
            bh = probability * .100
            flow.add_patch(Rectangle((cx-bar_width/2, .241), bar_width, bh, facecolor=BLUE,
                                     ec="none"))
            weight_label = "1/6" if n == 42 else f"{probability:.2f}"
            flow.text(cx, .241+bh+.011, weight_label,
                      ha="center", va="bottom", fontsize=6.9)
            flow.text(cx, .225, lab, ha="center", va="top", fontsize=7.1)
        flow.plot([bar_left-.005, bar_right+.005], [.241, .241], color="black", lw=.5)
        flow.text(xx + width/2, .171, f"{4*n} assessment-cost inequalities / hour", ha="center", va="center", fontsize=7.4)
        if i < 2:
            arrow = FancyArrowPatch((xx+width+.005, .53), (xx+width+gap-.005, .53),
                                    arrowstyle="-|>", mutation_scale=9, lw=.85, color="black")
            arrow.set_gid(f"connector_revision_{i}"); flow.add_patch(arrow)
    flow.text(.5, .071, r"$\mathbf{x}$: bidding decisions; $C_s$: settlement cost in scenario $s$; $w_s$: scenario probability.",
              ha="center", va="center", fontsize=7.6)
    flow.text(.5, .006, "Four assessment-cost inequalities per scenario and hour; rule coefficients and thresholds unchanged.",
              ha="center", va="center", fontsize=7.6)
    return fig


def notes(summary):
    text = "FIGURE 12 — Strategy adaptation in the Shanxi forecast scenario with the largest paired attribution gain.\n\nScenario 045 is selected by maximizing total attribution-guided minus non-attribution profit over the same 354 days (21 July 2024–9 July 2025) across all 50 scenarios, with the seven-day lookback configuration. It is intentionally a maximum-gain illustration. The total gain is CNY 3,156,908.18. Attribution-guided, non-attribution, Baseline and rolling-stochastic profits are CNY 25,837,065.62, 22,680,157.44, 7,885,497.70 and 15,470,448.11, respectively.\n\n(a) Realized weekly profit gains over Baseline. The horizontal axis shows calendar dates and each point is located at the first deployment day of its original run week. The common interval includes original Weeks 2–52; the last point summarizes four days, not seven. The shaded interval covers Week10 and Week11. The cross identifies the Week26 Baseline fallback after the candidate failed historical validation. (b) Absolute monetary attribution contributions under the fixed Baseline model, computed using the three historical proposal days before each deployment week. Each cell extends over the corresponding deployment interval. Signed values are retained in weekly_process.csv; magnitude alone does not identify correction direction.\n\n(c) Three recorded revisions of the finite-scenario expected settlement-cost objective. The arrows show the chronological order of these selected revisions; other weekly changes occur between Week2 and Week10. Each C_s is evaluated with that week's revised input scenarios, so these are complete objective representations, not a claim that their numerical cost values are the same between weeks.\n\nWeek2 (21 July): the objective is min_x (1/7) sum_(s=1)^7 C_s(x). Here x denotes the bidding decisions (quantities and bid-price choices), s indexes the internal optimization scenarios, and C_s(x) is settlement cost under internal scenario s. The LLM removes neighboring-hour shifts, reducing 21 internal scenarios to the seven same-hour historical scenarios. This revision uses the recorded evidence that load and day-ahead price contributions are similar and avoids imposing unnecessary cross-hour stationarity.\n\nWeek10 (15 September): the objective is min_x sum_(s=1)^21 w_s C_s(x). Here x, s, and C_s have the same meanings; w_s is the probability assigned to internal scenario s. The LLM adds the -1, 0, and +1 within-block hour shifts, giving 21 scenarios. Total objective weight for the three groups is 0.25, 0.50, and 0.25; each group contains seven equally weighted daily scenarios, so each individual scenario weight is the corresponding group weight divided by seven. The recorded motivation is strong day-ahead price sensitivity and a large early-hour bias. The same revision raises the day-ahead block-mean coefficient from 0.20 to 0.40; it is included in the stored code diff rather than portrayed as a new penalty term.\n\nWeek11 (22 September): the objective is min_x (1/42) sum_(s=1)^42 C_s(x). Here x, s, and C_s have the same meanings. The LLM expands to six circular shifts within each six-hour block and gives all 42 internal scenarios equal weight, replacing the preceding centered three-shift distribution. Each shift group has exact weight 1/6; each individual scenario has weight 1/42. This revision responds to unstable day-ahead error signs and 26 historical hours with an incorrect price-spread direction. It also reduces the day-ahead block-mean coefficient from 0.40 to 0.15. Hour shifts preserve joint load, medium-term price and day-ahead price samples and remain within their six-hour block. They are not additional future observations.\n\nThe displayed scenario counts apply to deployment with seven completed historical days. Historical validation has a shorter expanding history and therefore different counts. Internal optimization scenarios are distinct from the 50 externally generated forecast scenarios.\n\nFor each internal scenario and each hour, the archived Gurobi formulation creates four linear inequalities for deficit, excess, negative-curve and positive-curve assessment costs. Thus the selected objectives have 28, 84 and 168 such inequalities per hour. The solver logs independently confirm 36, 92 and 176 total constraints per hour, respectively, which also include eight other bidding, representation and tie-preservation constraints. Increasing scenario count instantiates the same assessment rules over additional scenarios; it does not tighten the rule thresholds or add a new type of penalty. In all three revisions, the same expected settlement-cost function and external bid bounds are retained. The true market settlement also stays unchanged.\n\nOne example is the excess-cost auxiliary inequality z_s^ex >= q - 1.08 ell^(s), with z_s^ex >= 0. In this inequality, q is the bid quantity, ell^(s) is the load in internal scenario s, and z_s^ex is its nonnegative excess-quantity auxiliary variable; 1.08 is the fixed experimental excess threshold. The corresponding cost term is 1.2 max(p_DA^(s)-p_MT^(s),0) z_s^ex, where p_DA^(s) and p_MT^(s) are the scenario's day-ahead and medium-term prices and 1.2 is the unchanged settlement multiplier. The other three inequalities are implemented in the same archived backend. This example explains the model dimensions; the LLM did not edit 1.08 or 1.2.\n\nScope and interpretation: full deployed strategies are compared on common dates. The plotted gains are not isolated effects of the three selected edits. No new optimizer run is performed. This update only produces Figure12. Figure13 remains the scenario037 version under shanxi_strategy_process_v1; APEN/apen.tex and APEN-response are unchanged.\n\nReproduce: python3.11 code/attribution/code/figures/shanxi_strategy_process_v2/draw_figure12.py\nShared style/export helper: code/attribution/code/figures/shanxi_strategy_process_v1/draw_strategy_process.py\nPDF and SVG are vector originals, with grouped editable SVG text. PNG is 600 dpi; the preview is rendered from the exported PDF. Times New Roman Bold and Bold Italic are embedded in the PDF.\n"
    (OUT / "captions_and_evidence.txt").write_text(text)


if __name__ == "__main__":
    style.configure()
    weekly, summary = load()
    checks = style.export(draw(weekly), "figure12_strategy_process")
    notes(summary)
    (OUT / "export_checks.json").write_text(json.dumps(checks, indent=2))
    print(json.dumps({"scenario": summary["scenario_id"], "attribution_gain_cny": summary["attribution_gain_cny"],
                      "export_checks": checks}, indent=2))

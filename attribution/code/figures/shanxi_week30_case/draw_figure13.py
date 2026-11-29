"""Figure13 vector preview: scenario017, Week30 bid-price-domain revision.

Read archived diagnostics, code, decisions and realized profits. No solver rerun.
Medium-term and day-ahead are written in full; archived data are unchanged.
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
import importlib.util
import json

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Patch

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_week30_case_v4'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4'))
FOLDER = RUN / "with_attribution/017/week_30"
SOURCE = _workspace.CODE_ROOT / "attribution/code/figures/shanxi_strategy_process/draw_figure12.py"
spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "accepted_figure_style", SOURCE)
previous_figure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous_figure)
style = previous_figure.style
style.OUT = OUT
domain_formula = previous_figure.domain_formula
BLUE, RED, GRAY, PALE, LIGHT, GRID = style.BLUE, style.RED, style.GRAY, style.PALE, style.LIGHT, style.GRID


def load():
    attr = json.loads((FOLDER / "attribution_report.json").read_text())
    info = json.loads((FOLDER / "agent_input.json").read_text())
    decision = json.loads((FOLDER / "agent_decision.json").read_text())
    acceptance = json.loads((FOLDER / "economic_acceptance.json").read_text())
    diag = attr["current_policy_diagnostics"]
    contributions = np.array(diag["contributions_cny"])
    diag_daily = pd.DataFrame([
        dict(date=r["date"], load_cny=r["contributions_cny"][0],
             medium_term_price_cny=r["contributions_cny"][1],
             day_ahead_price_cny=r["contributions_cny"][2],
             all_inputs_corrected_gain_cny=r["all_inputs_corrected_minus_factual_cny"])
        for r in diag["daily"]
    ])
    assert np.allclose(diag_daily.iloc[:, 1:4].sum().to_numpy(), contributions)
    assert np.allclose(diag_daily.iloc[:, 1:4].sum(axis=1), diag_daily.all_inputs_corrected_gain_cny)
    assert list(diag_daily.date) == ["2025-01-26", "2025-01-27", "2025-01-28"]
    assert info["proposal_information_end"] == "2025-01-28"
    diag_daily.to_csv(OUT / "pre_update_diagnostics.csv", index=False)
    feedback = info["ordinary_forecast_feedback"]
    mt_mean_errors = np.array(feedback["actual_minus_forecast_daily_means"])[:, 1]

    before = (FOLDER / "previous_strategy.py").read_text()
    after = (FOLDER / "proposal.py").read_text()
    assert after == (FOLDER / "accepted_strategy.py").read_text()
    diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                     fromfile="previous_strategy.py", tofile="accepted_strategy.py"))
    added = [r for r in diff.splitlines() if r.startswith("+") and not r.startswith("+++")]
    removed = [r for r in diff.splitlines() if r.startswith("-") and not r.startswith("---")]
    assert len(added) == len(removed) == 1
    assert added[0].split("price_grid=")[0][1:] == removed[0].split("price_grid=")[0][1:]
    assert "np.quantile(x[:,:,1],.25)" in after and "np.quantile(x[:,:,1],.75)" in after
    (OUT / "week30_bid_price_domain_change.diff").write_text(diff)

    all_daily = _workspace.mapped_call(pd.read_csv, [0], RUN / "comparison_daily.csv")
    case = all_daily[(all_daily.scenario_id == 17) & (all_daily.week == 30)].copy()
    assert case.groupby("method").size().eq(7).all()
    case.to_csv(OUT / "week30_daily_profits_and_costs.csv", index=False)
    profits = case.pivot(index="date", columns="method", values="profit").sort_index()
    assert list(profits.index) == pd.date_range("2025-02-02", "2025-02-08").strftime("%Y-%m-%d").tolist()
    gains = profits[["with_attribution", "without_attribution"]].sub(profits.fixed, axis=0)
    gains.to_csv(OUT / "deployment_daily_gains.csv")
    pd.DataFrame(acceptance["daily"]).to_csv(OUT / "historical_validation.csv", index=False)
    assert acceptance["passed"] and acceptance["noninferior_days"] == 4
    assert acceptance["proposal_end"] == "2025-01-28" and acceptance["information_end"] == "2025-02-01"

    usage = []
    pair_counts = set()
    new_price_hours = 0
    for entry in json.loads((FOLDER / "decisions.json").read_text()):
        date = entry["date"]
        with _workspace.mapped_call(np.load, [0], FOLDER / f"deployment_{date}_solver_inputs.npz") as inputs:
            grid = inputs["price_grid"]
            assert len(grid) == 5 and np.all(np.diff(grid) > 0)
            assert grid[0] == 0 and grid[-1] == 2000
            bids = np.array(entry["P_bid"])
            quantity = np.array(entry["Q_bid"])
            assert bids.shape == (24, 2) and quantity.shape == (24,)
            mask = np.zeros(bids.shape, dtype=bool)
            counts = []
            for j, label in enumerate(["0", "p25", "p50", "p75", "2000"]):
                selected = np.isclose(bids, grid[j], atol=1e-5, rtol=0)
                count = int(selected.sum()); counts.append(count)
                if j in [1, 3]:
                    mask |= selected
                    assert not (selected & (quantity[:, None] <= 1e-8)).any()
                usage.append(dict(date=date, grid_index=j, label=label,
                                  price_cny_mwh=float(grid[j]), selected_bid_segments=count,
                                  newly_added=j in [1, 3]))
            assert sum(counts) == 48
            new_price_hours += int(mask.any(axis=1).sum())
        trace = json.loads((FOLDER / f"deployment_{date}_solver_trace.json").read_text())
        pair_counts.update(hour["price_pairs"] for hour in trace["hourly"])
    assert pair_counts == {15}
    usage = pd.DataFrame(usage)
    usage.to_csv(OUT / "deployment_bid_price_usage.csv", index=False)
    totals = usage.groupby("grid_index", sort=True).selected_bid_segments.sum()
    assert list(totals) == [52, 34, 35, 33, 182]
    assert totals.sum() == 336
    summary = dict(
        scenario_id=17, week=30, lookback_days=7,
        evidence_dates=list(diag_daily.date), validation_dates=[r["date"] for r in acceptance["daily"]],
        deployment_dates=list(profits.index), source=str(FOLDER.relative_to(ROOT)),
        current_strategy_sensitivity_cny=dict(zip(["load", "lt_price", "da_price"], contributions.tolist())),
        baseline_model_attribution_cny=attr["monetary_contributions_cny"],
        medium_term_price_mae_cny_mwh=feedback["forecast_error_statistics"]["lt_price"]["mae"],
        medium_term_price_daily_actual_minus_forecast_cny_mwh=mt_mean_errors.tolist(),
        only_price_grid_changed=True, before_price_levels=3, after_price_levels=5,
        before_price_pairs=6, after_price_pairs=15,
        validation_noninferior_days=4, validation_gain_vs_baseline_cny=acceptance["cumulative_gain_vs_fixed_cny"],
        deployment_total_profits_cny=profits.sum().to_dict(),
        deployment_gain_vs_baseline_cny=gains.sum().to_dict(),
        deployment_with_minus_without_cny=float((profits.with_attribution-profits.without_attribution).sum()),
        price_selection_counts=dict(zip(["0", "p25", "p50", "p75", "2000"], totals.astype(int).tolist())),
        new_price_selection_count=int(totals.loc[1]+totals.loc[3]),
        total_bid_segment_count=int(totals.sum()), new_price_selected_hours=new_price_hours,
        first_deployment_day_price_grid_cny_mwh=usage[usage.date == "2025-02-02"].price_cny_mwh.tolist(),
        recorded_llm_reason=decision["evidence_and_modification_summary"],
        interpretation=[
            "Panel(a) uses historical input-replacement diagnostics of the pre-update strategy, not fixed-Baseline attribution or actual deployed-history regret.",
            "The price-domain edit is the only code change between this candidate and its saved previous strategy.",
            "Panel(c) shows attribution-guided gains over Baseline during historical validation and deployment; it does not isolate this one constraint edit.",
            "Panel(d) decomposes deployment profit gains as Baseline settlement costs minus attribution-guided settlement costs. New-price use is documented in the caption.",
            "No optimizer rerun, manuscript edit or Figure12 update is performed.",
        ],
    )
    (OUT / "figure_data.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    return gains, totals, summary


def derive_display_data(gains, summary):
    """Prepare the two original effect-chart forms from the archived records."""
    validation = _workspace.mapped_call(pd.read_csv, [0], OUT / "historical_validation.csv")
    phase = pd.concat([
        pd.DataFrame(dict(date=validation.date, phase="Historical validation",
                          gain_vs_baseline_cny=validation.gain_vs_fixed)),
        pd.DataFrame(dict(date=gains.index, phase="Deployment",
                          gain_vs_baseline_cny=gains.with_attribution.to_numpy())),
    ], ignore_index=True)
    assert len(phase) == 11 and phase.date.is_unique
    assert np.isclose(phase.iloc[:4].gain_vs_baseline_cny.sum(), summary["validation_gain_vs_baseline_cny"])
    assert np.isclose(phase.iloc[4:].gain_vs_baseline_cny.sum(), summary["deployment_gain_vs_baseline_cny"]["with_attribution"])
    phase.to_csv(OUT / "validation_and_deployment.csv", index=False)

    daily = _workspace.mapped_call(pd.read_csv, [0], OUT / "week30_daily_profits_and_costs.csv")
    columns = ["spread_cost", "deficit_cost", "excess_cost", "dev_neg_cost", "dev_pos_cost"]
    costs = daily.groupby("method")[columns].sum()
    components = costs.loc["fixed"]-costs.loc["with_attribution"]
    assert np.isclose(components.sum(), summary["deployment_gain_vs_baseline_cny"]["with_attribution"], rtol=0, atol=1e-6)
    pd.DataFrame(dict(component=components.index, gain_contribution_cny=components.to_numpy(),
                      cumulative_gain_cny=components.cumsum().to_numpy())).to_csv(
        OUT / "deployment_profit_decomposition.csv", index=False)
    summary["validation_and_deployment"] = phase.to_dict(orient="records")
    summary["deployment_gain_components_cny"] = components.to_dict()
    summary["chart_changes"] = [
        "The three chronology boxes and forecast-error text beneath panel(a) are omitted.",
        "Panel(c) restores four validation bars followed by seven deployment bars.",
        "Panel(d) restores the five-component profit-gain waterfall and net gain, with dark-gray dashed connectors and a three-color sign legend.",
        "New-price usage counts are retained in the caption and companion records.",
    ]
    (OUT / "figure_data.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))


def draw_effects(fig, summary):
    c = style.axis(fig, [.105, .120, .380, .325], "validation_and_deployment")
    style.heading(c, "(c) Validation and deployment", y=1.08)
    phase = pd.DataFrame(summary["validation_and_deployment"])
    values = phase.gain_vs_baseline_cny.to_numpy()/1000
    c.bar(np.arange(11), values, width=.66, color=["#B7B7B7"]*4+[BLUE]*7)
    c.axhline(0, color="black", lw=.6)
    c.axvline(3.5, color="black", lw=.65, linestyle=(0, (3, 2)))
    c.set(xlim=(-.7, 10.7), ylim=(0, 260), yticks=[0, 50, 100, 150, 200, 250],
          ylabel="Gain over Baseline (10³ CNY)")
    c.set_xticks(np.arange(11), [pd.Timestamp(date).strftime("%d\n%b") for date in phase.date])
    c.set_xlabel("Date (2025)", labelpad=4)
    val_total = summary["validation_gain_vs_baseline_cny"]/1000
    dep_total = summary["deployment_gain_vs_baseline_cny"]["with_attribution"]/1000
    c.text(.175, .96, f"+{val_total:.2f}k CNY\n4/4 days passed", transform=c.transAxes,
           ha="center", va="top", fontsize=8.1, linespacing=1.30)
    c.text(.68, .96, f"+{dep_total:.2f}k CNY\nDeployed week", transform=c.transAxes,
           ha="center", va="top", fontsize=8.1, linespacing=1.30)
    style.clean(c); c.tick_params(axis="x", labelsize=7.3, pad=3)
    c.grid(axis="y", color=GRID, lw=.4, alpha=.25); c.set_axisbelow(True)

    d = style.axis(fig, [.595, .120, .365, .325], "deployment_profit_decomposition")
    style.heading(d, "(d) Sources of the deployed profit gain", y=1.08)
    components = np.array(list(summary["deployment_gain_components_cny"].values()))/1000
    running = 0.
    for i, value in enumerate(components):
        next_value = running+value
        d.bar(i, abs(value), bottom=min(running, next_value), color=BLUE if value >= 0 else RED, width=.65)
        d.text(i, max(running, next_value)+18, f"{value:+.1f}", ha="center", va="bottom", fontsize=7.9)
        running = next_value
        if i < 4:
            connector, = d.plot([i+.325, i+.675], [running, running], color="#777777", lw=.8,
                                linestyle=(0, (3, 2)), dash_capstyle="butt")
            connector.set_gid(f"connector_waterfall_{i}")
    d.bar(5, running, color=GRAY, width=.65)
    d.text(5, running+18, f"{running:+.1f}", ha="center", va="bottom", fontsize=7.9)
    d.axhline(0, color="black", lw=.6)
    d.set(xlim=(-.6, 5.7), ylim=(-150, 1050), yticks=[-100, 0, 200, 400, 600, 800, 1000],
          ylabel="Contribution to gain (10³ CNY)")
    d.set_xticks(range(6), ["Price\nspread", "Deficit", "Excess", "Negative\ncurve", "Positive\ncurve", "Net\ngain"])
    d.legend(handles=[Patch(facecolor=BLUE, label="Positive (+)"),
                      Patch(facecolor=RED, label="Negative (−)"),
                      Patch(facecolor=GRAY, label="Net gain")],
             loc="upper center", ncol=3, frameon=False, fontsize=7.4,
             borderaxespad=.18, handlelength=1.0, handletextpad=.45, columnspacing=.85)
    style.clean(d); d.tick_params(axis="x", labelsize=7.5, pad=3)
    d.grid(axis="y", color=GRID, lw=.4, alpha=.25); d.set_axisbelow(True)


def draw(gains, totals, summary):
    fig = plt.figure(figsize=(7.48, 4.65))
    a = style.axis(fig, [.105, .600, .285, .333], "pre_update_diagnostics")
    style.heading(a, "(a) Pre-update strategy diagnostics", y=1.04)
    vals = np.array(list(summary["current_strategy_sensitivity_cny"].values()))/1000
    a.barh([2, 1, 0], vals, color=["#B7B7B7", BLUE, "#B7B7B7"], height=.53)
    for y, value in zip([2, 1, 0], vals):
        a.text(value+2, y, f"{value:.2f}", ha="left", va="center", fontsize=8.5)
    a.set(yticks=[2, 1, 0], yticklabels=["Load", "Medium-term\nprice", "Day-ahead\nprice"],
          xlim=(0, 100), ylim=(-.6, 2.7), xticks=[0, 25, 50, 75, 100],
          xlabel="Input sensitivity (10³ CNY)")
    style.clean(a); a.tick_params(axis="y", length=0); a.spines["left"].set_visible(False)
    b = style.axis(fig, [.470, .506, .490, .427], "bid_price_constraint_revision")
    b.set(xlim=(0, 1), ylim=(0, 1)); b.axis("off")
    style.heading(b, "(b) Strategy update | Scenario 017, Week30", y=1.03)
    style.rect(b, (0, .590), 1, .400, facecolor="white")
    style.rect(b, (0, .870), 1, .120, facecolor="#F5F5F5")
    b.text(.035, .930, "Before: three bid-price levels", fontsize=8.6, va="center")
    domain_formula(b, .5, .760, r"\mathrm{\{}0,p_{50},2000\mathrm{\}}", 11.3, "membership_before_week30")
    b.text(.5, .640, "6 feasible two-segment price pairs", ha="center", va="center", fontsize=8.3)
    arrow = FancyArrowPatch((.5, .581), (.5, .507), arrowstyle="-|>",
                            mutation_scale=9, lw=.85, color="black")
    arrow.set_gid("connector_before_to_after"); b.add_patch(arrow)
    revised = style.rect(b, (0, .100), 1, .400, facecolor="white")
    revised.set_edgecolor(BLUE); revised.set_linewidth(1.0)
    style.rect(b, (0, .380), 1, .120, facecolor=PALE)
    b.text(.035, .440, "After: add lower and upper quartile prices", fontsize=8.6, va="center")
    domain_formula(b, .5, .270, r"\mathrm{\{}0,p_{25},p_{50},p_{75},2000\mathrm{\}}", 11.3, "membership_after_week30")
    b.text(.5, .150, "15 feasible two-segment price pairs", ha="center", va="center", fontsize=8.3)
    # Diagnosis-to-edit link; the update itself is shown within panel(b).
    arrow = FancyArrowPatch((.402, .755), (.456, .755), transform=fig.transFigure,
                            arrowstyle="-|>", mutation_scale=10, lw=.9, color="black")
    arrow.set_gid("connector_evidence_to_revision"); fig.add_artist(arrow)

    draw_effects(fig, summary)
    return fig


def notes():
    (OUT / "caption_and_evidence.txt").write_text("FIGURE 13 — Evidence, bid-price-domain revision and deployment outcomes for Week30 of Shanxi forecast scenario017.\n\nThe LLM uses the completed history of 26–28 January 2025 to propose the revision. Historical validation covers 29 January–1 February, and deployment covers 2–8 February. The candidate passes all four validation days, with a total validation profit gain of CNY 271,542.12 over Baseline. The figure uses archived records only.\n\n(a) Historical input-replacement sensitivities of the strategy before the Week30 update. Contributions for load, medium-term price and day-ahead price are CNY 77,193.60, 60,761.78 and 337.52, respectively. They are computed by replacing subsets of predicted inputs with their realized values in historical replay, and averaging each input's marginal contribution over the other-input subsets. These diagnostics use only earlier days in the three-day proposal window as model history. They are not measured deployed-history losses. This is distinct from the fixed Baseline attribution, whose medium-term-price contribution is zero in this proposal window. The medium-term-price bar is highlighted because the archived LLM reasoning explicitly cites that sensitivity when expanding the bid-price grid; load has the larger total sensitivity and is retained in the chart. Medium-term and day-ahead are written in full in panel(a). Medium-term-price forecast MAE is 2.93 CNY/MWh; daily mean actual-minus-forecast errors are 2.83, 3.14 and 2.59 CNY/MWh, in chronological order.\n\n(b) The saved code changes only the price_grid argument. The prior constraint is p_bid_(h,j) in {0,p50,2000}. Here p_bid_(h,j) denotes the price of bid segment j at hour h (two segments per hour); p50 is the median of the current day's internal medium-term-price scenarios, clipped to [0,2000]. All prices are CNY/MWh. The revised constraint is p_bid_(h,j) in {0,p25,p50,p75,2000}. The symbols p_bid_(h,j), h, j and p50 retain those meanings; p25 and p75 are the corresponding 25th and 75th percentiles, also clipped to [0,2000]. The shared optimizer enumerates unordered two-segment price pairs with repetition: six choices before the revision and fifteen afterwards. It selects one pair with binary variables. Thus the update expands an internal feasible domain of the bid-price decision variables. Scenario generation, scenario probabilities, cost terms, quantity bounds and external price bounds are retained within this edit. On the first deployment day, the revised levels are 0, 149.65, 300.32, 338.11 and 2000 CNY/MWh; the percentile levels are recomputed daily.\n\n(c) Daily profit gains of the complete attribution-guided strategy over Baseline during the four historical validation days (29 January–1 February) and the seven deployment days (2–8 February). Gray bars indicate validation; blue bars indicate deployment. The dashed line separates the phases. The candidate passes all four validation days, gaining CNY 271,542.12 in total. Deployment gains total CNY 738,703.73. These compare complete strategies with Baseline and do not isolate the incremental profit from the one price-domain edit. Dates and gains are in validation_and_deployment.csv.\n\n(d) Sources of the deployment-week profit gain over Baseline. Each contribution equals the corresponding Baseline settlement cost minus the attribution-guided strategy's settlement cost, aggregated over the seven deployment days. Contributions for price-spread settlement, deficit assessment, excess assessment, negative-curve assessment and positive-curve assessment are respectively CNY -75,362.06, +101,336.16, +246,574.81, -132,440.93 and +598,595.75. Positive contributions increase profit; negative contributions reduce it. The five terms sum to CNY 738,703.73, equal to the net deployment gain in panel(c). Blue and salmon bars show positive and negative contributions; the dark-gray final bar shows the net gain. A three-color legend makes these meanings explicit. Dark-gray dashed connectors link cumulative contribution levels between adjacent components; the solid black horizontal line marks zero. This is a decomposition of the complete strategy's gain, not an isolated counterfactual estimate of the constraint edit. Signed components and cumulative totals are in deployment_profit_decomposition.csv.\n\nADDITIONAL DEPLOYMENT EVIDENCE\n\nThe accepted strategy makes 336 segment bids during the week (seven days, 24 hours per day, two segments per hour). Counts at 0, p25, p50, p75 and 2000 are 52, 34, 35, 33 and 182. The newly added quartile prices are selected 67 times (19.9%), all with positive bid quantity. These are chosen bid prices, not cleared trades or volumes. The existing median's 35 uses are excluded from new-price use. These counts are retained in this caption and the companion data; they are no longer a separate chart. All counts and fifteen-pair solver traces are checked against saved decisions and solver inputs for all seven deployment days.\n\nREPRODUCTION AND FILES\n\nRun: python code/attribution/code/figures/shanxi_week30_case/draw_figure13.py\nThe source reuses the accepted Figure12's membership-sign helper and the established vector export style. PDF and grouped SVG contain vector graphics and live Times New Roman Bold/Bold Italic text; the membership sign is a vector path because the installed font lacks that glyph. PNG is exported at 600 dpi, and the lightweight preview is rendered from the PDF. Source records are under code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4/with_attribution/017/week_30/. The two figure assets are integrated separately into the manuscript; the manuscript captions, review replies and experimental files are unchanged.\n")


if __name__ == "__main__":
    style.configure()
    gains, totals, summary = load()
    derive_display_data(gains, summary)
    checks = style.export(draw(gains, totals, summary), "figure13_key_update")
    notes()
    (OUT / "export_checks.json").write_text(json.dumps(checks, indent=2))
    print(json.dumps({"scenario": 17, "week": 30, "profits": summary["deployment_gain_vs_baseline_cny"],
                      "new_price_counts": summary["price_selection_counts"], "export": checks}, indent=2))

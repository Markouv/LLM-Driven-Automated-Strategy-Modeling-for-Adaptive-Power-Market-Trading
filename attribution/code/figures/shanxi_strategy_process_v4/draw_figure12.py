"""Figure12 preview: scenario017, bid-price domains and expected-cost weights.

Uses archived Week15, Week23 and Week30 records; no optimization is rerun.
Figure13, the manuscript, review replies and experiment files are untouched.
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
import ast
import json
import difflib

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, FancyArrowPatch, PathPatch
from matplotlib.path import Path as MplPath

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v4'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4'))
STYLE = OUT.parent / "shanxi_strategy_process_v1/draw_strategy_process.py"
spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "existing_figure_style", STYLE)
style = importlib.util.module_from_spec(spec)
spec.loader.exec_module(style)
style.OUT = OUT
BLUE, RED, GRAY, PALE, LIGHT, GRID = style.BLUE, style.RED, style.GRAY, style.PALE, style.LIGHT, style.GRID
START, END, SID = "2024-07-21", "2025-07-09", 17
KEY_WEEKS = [15, 23, 30]
DOMAIN_WEEKS = [15, 30]


def objective_audit():
    files = sorted((RUN / "with_attribution").glob("*/week_*/proposal.py"))
    helpers, other_returns, other_functions = {}, [], []
    for f in files:
        for n in ast.walk(ast.parse(f.read_text())):
            if isinstance(n, ast.FunctionDef) and n.name != "solve_strategy":
                other_functions.append([str(f.relative_to(ROOT)), n.name])
            if isinstance(n, ast.Return):
                if isinstance(n.value, ast.Call):
                    name = ast.unparse(n.value.func)
                    helpers[name] = helpers.get(name, 0) + 1
                    if name not in ["expected_two_price", "fixed"]:
                        other_returns.append([str(f.relative_to(ROOT)), ast.unparse(n)])
                else:
                    other_returns.append([str(f.relative_to(ROOT)), ast.unparse(n)])
    assert len(files) == 2600 and helpers == {"expected_two_price": 2600, "fixed": 2600}
    assert not other_returns and not other_functions
    return dict(proposals_checked=2600, scenario017_proposals_checked=52,
                solver_return_calls=helpers, new_cost_or_risk_term_found=False,
                shared_cost_source="source_snapshot/gurobi_agent_replay_support.py:94-97",
                shared_objective="price-spread settlement plus deficit, excess, negative-curve and positive-curve costs",
                weight_example="Scenario017 Week23 changes the weights of expected settlement costs; no added risk or cost term is claimed.")


def load():
    daily = _workspace.mapped_call(pd.read_csv, [0], RUN / "comparison_daily.csv")
    common = daily[daily.date.between(START, END)].copy()
    rank = common.groupby(["scenario_id", "method"]).profit.sum().unstack()
    rank["attribution_gain_cny"] = rank.with_attribution - rank.without_attribution
    rank = rank.sort_values("attribution_gain_cny", ascending=False)
    rank["descending_rank"] = np.arange(1, len(rank)+1)
    assert int(rank.loc[SID, "descending_rank"]) == 2
    rank.to_csv(OUT / "scenario_profit_ranking_354days.csv")
    case = common[common.scenario_id == SID]
    assert case.groupby("method").size().eq(354).all()
    case.to_csv(OUT / "scenario017_daily.csv", index=False)
    profit = case.groupby(["week", "method"]).profit.sum().unstack()
    index = _workspace.mapped_call(pd.read_csv, [0], RUN / "agent_decision_index.csv")
    index = index[(index.scenario_id == SID) & (index.branch == "with_attribution")].set_index("week")
    rows, revisions, usage = [], [], []
    for week in range(2, 53):
        folder = RUN / f"with_attribution/{SID:03d}/week_{week:02d}"
        attr_path = folder / "attribution_report.json"
        if not attr_path.exists(): attr_path = folder / "original_attribution_report.json"
        attr = json.loads(attr_path.read_text())
        acceptance = json.loads((folder / "economic_acceptance.json").read_text())
        row = dict(week=week, start_date=index.loc[week,"start_date"], end_date=index.loc[week,"end_date"],
                   accepted=acceptance["passed"], historical_information_end=attr["information_end"],
                   load_contribution_cny=attr["monetary_contributions_cny"]["load"],
                   lt_price_contribution_cny=attr["monetary_contributions_cny"]["lt_price"],
                   da_price_contribution_cny=attr["monetary_contributions_cny"]["da_price"],
                   evidence=index.loc[week,"evidence"])
        for method in profit:
            row[method+"_profit_cny"] = float(profit.loc[week,method])
            row[method+"_gain_vs_baseline_cny"] = float(profit.loc[week,method]-profit.loc[week,"fixed"])
        rows.append(row)
        if week not in DOMAIN_WEEKS: continue
        before = (folder / "previous_strategy.py").read_text()
        after = (folder / "proposal.py").read_text()
        assert after == (folder / "accepted_strategy.py").read_text()
        diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                         fromfile="previous_strategy.py", tofile="accepted_strategy.py"))
        added = [s for s in diff.splitlines() if s.startswith("+") and not s.startswith("+++")]
        removed = [s for s in diff.splitlines() if s.startswith("-") and not s.startswith("---")]
        assert len(added) == len(removed) == 1
        assert added[0][1:].split("price_grid=")[0] == removed[0][1:].split("price_grid=")[0]
        (OUT / f"week{week}_price_domain_change.diff").write_text(diff)
        new_indices = [1] if week == 15 else [1,3]
        labels = ["0", "p50", "2000"] if week == 15 else ["0", "p25", "p50", "p75", "2000"]
        total_segments, new_segments, new_hours, pairs = 0, 0, 0, set()
        for entry in json.loads((folder / "decisions.json").read_text()):
            date = entry["date"]
            inputs = _workspace.mapped_call(np.load, [0], folder / f"deployment_{date}_solver_inputs.npz")
            grid, bids = inputs["price_grid"], np.asarray(entry["P_bid"])
            counts = [int(np.isclose(bids,v,atol=1e-5,rtol=0).sum()) for v in grid]
            assert sum(counts) == 48
            total_segments += sum(counts)
            new_segments += sum(counts[j] for j in new_indices)
            mask = np.zeros_like(bids,dtype=bool)
            for j in new_indices: mask |= np.isclose(bids,grid[j],atol=1e-5,rtol=0)
            new_hours += int(mask.any(1).sum())
            for j, (price,count) in enumerate(zip(grid,counts)):
                usage.append(dict(week=week,date=date,grid_index=j,label=labels[j],price_cny_mwh=float(price),
                                  selected_segments=count,newly_added=j in new_indices))
            tr = json.loads((folder / f"deployment_{date}_solver_trace.json").read_text())
            pairs.update(h["price_pairs"] for h in tr["hourly"])
        assert total_segments == 336
        assert new_segments == {15:72,30:67}[week]
        assert pairs == {6 if week==15 else 15}
        revisions.append(dict(week=week,start_date=row["start_date"],end_date=row["end_date"],
                              source=str(folder.relative_to(ROOT)),only_price_grid_changed=True,
                              validation_passed=acceptance["passed"],validation_noninferior_days=acceptance["noninferior_days"],
                              validation_gain_vs_baseline_cny=acceptance["cumulative_gain_vs_fixed_cny"],
                              current_strategy_mt_input_sensitivity_cny=attr["current_policy_diagnostics"]["contributions_cny"][1],
                              baseline_model_mt_attribution_cny=attr["monetary_contributions_cny"]["lt_price"],
                              total_bid_segments=total_segments,new_prices_selected_segments=new_segments,
                              new_prices_selected_hours=new_hours,old_price_pairs=3 if week==15 else 6,
                              new_price_pairs=next(iter(pairs))))
    weekly = pd.DataFrame(rows).set_index("week")
    assert weekly.accepted.all()
    weekly.to_csv(OUT / "weekly_process.csv")
    pd.DataFrame(usage).to_csv(OUT / "new_price_usage.csv",index=False)
    summary = dict(scenario_id=SID,lookback_days=7,evaluation_days=354,evaluation_dates=[START,END],
                   forecast_scenario_count=50,paired_gain_rank=2,
                   attribution_gain_cny=float(rank.loc[SID,"attribution_gain_cny"]),
                   total_profits_cny=rank.loc[SID,profit.columns].to_dict(),constraint_revisions=revisions,
                   objective_term_audit=objective_audit(),
                   figure13_unchanged=_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v1/figure13_key_update.pdf (scenario037)'),
                   interpretation=[
                       "Panel(b) and the Week23 card use fixed-Baseline-model attribution; the Week15 and Week30 cards separately label the recorded current-strategy input sensitivity.",
                       "Current-strategy sensitivity uses only preceding proposal-history days in its historical input replacement; it is not actual deployed-policy loss.",
                       "Internal bid-price feasible domains change; common external price bounds and settlement rules do not.",
                       "Week15 and Week30 each change only the price_grid argument; scenario construction, weights, and the settlement-cost function are retained within each edit.",
                       "Deployment counts are observed choices in saved decisions, not a replay under the previous grid.",
                       "Week23 changes only the internal joint-scenario probabilities in the expected-cost objective; it does not introduce a risk or cost term.",
                       "No figure13, manuscript, review-response or experiment file is edited.",
                   ])
    (OUT / "figure_data.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    return weekly, summary


def domain_formula(ax, x, y, rhs, fontsize, ident):
    """Editable Times text plus a vector membership sign absent from this font."""
    fig=ax.figure; fig.canvas.draw(); renderer=fig.canvas.get_renderer()
    lhs=r"$p^{\mathrm{bid}}_{h,j}$"
    a=ax.text(0,0,lhs,fontsize=fontsize,ha="left",va="center")
    b=ax.text(0,0,"$"+rhs+"$",fontsize=fontsize,ha="left",va="center")
    wa=a.get_window_extent(renderer).width/ax.bbox.width
    wb=b.get_window_extent(renderer).width/ax.bbox.width
    unit_x=fig.dpi/72/ax.bbox.width; unit_y=fig.dpi/72/ax.bbox.height
    opw=fontsize*.43*unit_x; gap=fontsize*.24*unit_x; hh=fontsize*.29*unit_y
    left=x-(wa+wb+opw+2*gap)/2; ox=left+wa+gap
    a.set_position((left,y)); b.set_position((ox+opw+gap,y))
    verts=[(ox+opw,y+hh),(ox+opw*.12,y+hh),(ox,y+hh*.6),(ox,y),
           (ox,y-hh*.6),(ox+opw*.12,y-hh),(ox+opw,y-hh),
           (ox,y),(ox+opw,y)]
    codes=[MplPath.MOVETO]+[MplPath.CURVE4]*6+[MplPath.MOVETO,MplPath.LINETO]
    sign=PathPatch(MplPath(verts,codes),fill=False,ec="black",lw=.85)
    sign.set_gid(ident);ax.add_patch(sign)


def draw(weekly, summary):
    fig = plt.figure(figsize=(7.48,6.65))
    xs = mdates.date2num(pd.to_datetime(weekly.start_date))
    start,end = mdates.date2num(pd.to_datetime([START,END])); bounds=(start-3,end+2)
    tick_dates = pd.to_datetime([START,"2024-10-20","2024-12-15","2025-02-02","2025-04-06",END])
    highlights = [(mdates.date2num(pd.Timestamp(weekly.loc[w,"start_date"])),
                   mdates.date2num(pd.Timestamp(weekly.loc[w,"end_date"]))+1) for w in KEY_WEEKS]

    ax = style.axis(fig,[.135,.716,.765,.224],"weekly_profit")
    style.heading(ax,"(a) Weekly profit gain | Scenario 017",y=1.05)
    for method,color,marker,label,lw in [
        ("with_attribution",BLUE,"o","Attribution-guided adaptive",1.65),
        ("without_attribution",RED,"s","Non-attribution adaptive",1.25)]:
        ax.plot(xs,weekly[method+"_gain_vs_baseline_cny"]/1e6,color=color,lw=lw,
                marker=marker,ms=2.6 if method=="with_attribution" else 2.2,label=label,zorder=4)
    ax.axhline(0,color=GRAY,lw=.65)
    peak=max(weekly.with_attribution_gain_vs_baseline_cny.max(),weekly.without_attribution_gain_vs_baseline_cny.max())/1e6
    ymax=max(1.12,peak*1.24)
    for w,(left,right) in zip(KEY_WEEKS,highlights):
        ax.axvspan(left,right,facecolor=PALE,zorder=0)
        y=weekly.loc[w,"with_attribution_gain_vs_baseline_cny"]/1e6
        ax.annotate(f"Week{w}",xy=(left,y),xytext=(left,y+.16),ha="center",va="bottom",fontsize=8,
                    arrowprops=dict(arrowstyle="-",color="black",lw=.55))
    ax.set(xlim=bounds,ylim=(-.045,ymax),ylabel="Gain over Baseline\n(million CNY)")
    ax.set_xticks(mdates.date2num(tick_dates),[d.strftime("%d %b\n%Y") for d in tick_dates])
    ax.set_xlabel("Date",labelpad=3)
    ax.grid(axis="y",color=GRID,lw=.4,alpha=.35)
    style.clean(ax);ax.tick_params(axis="x",labelsize=7.8,pad=3)
    ax.legend(loc="upper left",frameon=False,fontsize=8.3,borderaxespad=.1,labelspacing=.3,handlelength=2.2)

    heat = style.axis(fig,[.135,.493,.765,.113],"historical_attribution")
    style.heading(heat,"(b) Historical attribution magnitude | Baseline model",y=1.10)
    values = weekly[["load_contribution_cny","lt_price_contribution_cny","da_price_contribution_cny"]].abs().to_numpy().T/1000
    vmax=np.ceil(values.max()/100)*100
    cmap=LinearSegmentedColormap.from_list("warm_attribution",["#ECECEC","#C6A68F","#8A5035"])
    mesh=heat.pcolormesh(np.r_[xs,end+1],np.arange(4),values,vmin=0,vmax=vmax,cmap=cmap,
                         edgecolors="white",lw=.24,shading="flat",rasterized=False)
    heat.set(xlim=bounds,ylim=(3,0),yticks=[.5,1.5,2.5],yticklabels=["Load","Medium-term\nprice","Day-ahead\nprice"])
    heat.set_xticks([]);heat.tick_params(axis="y",length=0,labelsize=7.8)
    for spine in heat.spines.values():spine.set_visible(False)
    for left,right in highlights:
        heat.add_patch(Rectangle((left,0),right-left,3,fill=False,ec="black",lw=.8))
    cbax=style.axis(fig,[.922,.493,.013,.113],"attribution_colorbar")
    cb=fig.colorbar(mesh,cax=cbax,ticks=[0,vmax/2,vmax]);cb.solids.set_rasterized(False)
    cb.outline.set_linewidth(.45);cb.ax.tick_params(labelsize=7.5,pad=2,length=2)
    cbax.text(.5,1.14,"10³ CNY",transform=cbax.transAxes,ha="center",va="bottom",fontsize=7.6)

    draw_cards(fig, summary)
    return fig


def load_weight_revision(summary):
    """Verify the weight-only edit and all seven saved deployment weight vectors."""
    folder = RUN / "with_attribution/017/week_23"
    before = (folder / "previous_strategy.py").read_text()
    after = (folder / "proposal.py").read_text()
    assert after == (folder / "accepted_strategy.py").read_text()
    assert before.split("    return expected_two_price")[0] == after.split("    w=np.full")[0]
    assert before.split("price_grid=")[1] == after.split("price_grid=")[1]
    assert "w=np.full(d,.8/d);w[int(np.argmin(e[:,:,0].mean(1)))]+=.2" in after
    assert "e[:,:,0]=safe_ratio(ha[:,:,0],hf[:,:,0])" in after
    assert "np.ones(6*d)/(6*d)" in before and "np.tile(w/6,6)" in after
    diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                     fromfile="previous_strategy.py", tofile="accepted_strategy.py"))
    (OUT / "week23_expected_cost_weight_change.diff").write_text(diff)
    acceptance = json.loads((folder / "economic_acceptance.json").read_text())
    attr = json.loads((folder / "attribution_report.json").read_text())
    records = []
    files = sorted(folder.glob("deployment_*_solver_inputs.npz"))
    assert len(files) == 7
    for path in files:
        with _workspace.mapped_call(np.load, [0], path) as inputs:
            weights = inputs["weights"]
            assert inputs["outcomes"].shape == (42, 24, 3)
            assert weights.shape == (42,) and np.isclose(weights.sum(), 1)
            shifted = weights.reshape(6, 7)
            assert np.allclose(shifted, shifted[0])
            day_weights = shifted.sum(axis=0)
            selected = int(day_weights.argmax())
            expected = np.full(7, .8/7); expected[selected] += .2
            assert np.allclose(day_weights, expected)
            for i, value in enumerate(day_weights):
                records.append(dict(date=path.name.split("_")[1], history_day_index=i+1,
                                    total_day_weight=float(value), internal_scenario_weight=float(value/6),
                                    selected_day=i == selected))
    pd.DataFrame(records).to_csv(OUT / "week23_deployment_weights.csv", index=False)
    summary["weight_revision"] = dict(
        week=23, start_date=records[0]["date"], end_date=records[-1]["date"],
        source=str(folder.relative_to(ROOT)), only_objective_weights_changed=True,
        baseline_load_attribution_cny=attr["monetary_contributions_cny"]["load"],
        validation_passed=acceptance["passed"],
        validation_noninferior_days=acceptance["noninferior_days"],
        validation_gain_vs_baseline_cny=acceptance["cumulative_gain_vs_fixed_cny"],
        previous_day_weight=1/7, uniform_mass=.8, selected_day_extra_mass=.2,
        selected_day_total_weight=.8/7+.2, other_day_total_weight=.8/7,
        selected_day_rule="lowest daily mean of actual-load / forecast-load ratios",
        internal_scenarios_per_day=6, deployment_internal_scenarios=42,
        application="All cost terms use the same probabilities for the joint load/price scenarios.",
    )
    (OUT / "figure_data.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))


def draw_cards(fig, summary):
    card = style.axis(fig, [.085, .033, .875, .380], "model_revision_examples")
    card.set(xlim=(0, 1), ylim=(0, 1)); card.axis("off")
    style.heading(card, "(c) LLM revisions to bid-price constraints and expected-cost weights", y=1.025)
    gap = .023
    width = (1-2*gap)/3
    domains = {r["week"]: r for r in summary["constraint_revisions"]}
    revisions = [domains[15], summary["weight_revision"], domains[30]]
    before_sets = {15: r"\mathrm{\{}0,2000\mathrm{\}}", 30: r"\mathrm{\{}0,p_{50},2000\mathrm{\}}"}
    after_sets = {15: r"\mathrm{\{}0,p_{50},2000\mathrm{\}}",
                  30: r"\mathrm{\{}0,p_{25},p_{50},p_{75},2000\mathrm{\}}"}
    for i, rev in enumerate(revisions):
        xx = i*(width+gap); mid = xx+width/2; week = rev["week"]
        outer = style.rect(card, (xx, .235), width, .730, facecolor="white")
        outer.set_gid(f"card_week{week}_frame")
        style.rect(card, (xx, .855), width, .110, facecolor=PALE)
        date = pd.Timestamp(rev["start_date"]).strftime("%d %b %Y")
        card.text(mid, .91, f"Week{week} | {date}", ha="center", va="center", fontsize=8.6)
        if week == 23:
            evidence = f"Load attribution: {rev['baseline_load_attribution_cny']/1000:.2f}k CNY"
            description = "Reweight expected settlement cost"
        else:
            evidence = f"MT-price sensitivity: {rev['current_strategy_mt_input_sensitivity_cny']/1000:.2f}k CNY"
            description = "Expand bid-price feasible set"
        card.text(mid, .808, evidence, ha="center", va="center", fontsize=7.5)
        card.text(mid, .752, description, ha="center", va="center", fontsize=7.8)
        card.text(xx+.014, .687, "Before", ha="left", va="center", fontsize=7.8)
        if week == 23:
            card.text(mid, .634, r"$w_d=1/L$", ha="center", va="center", fontsize=10.0)
        else:
            domain_formula(card, mid, .634, before_sets[week], 9.8, f"membership_before_week{week}")
        arrow = FancyArrowPatch((mid, .585), (mid, .551), arrowstyle="-|>",
                                mutation_scale=8, lw=.8, color="black", shrinkA=0, shrinkB=0)
        arrow.set_gid(f"connector_within_week{week}")
        card.add_patch(arrow)
        revised = style.rect(card, (xx+.008, .402), width-.016, .146, facecolor=PALE)
        revised.set_edgecolor(BLUE)
        card.text(xx+.014, .518, "After", ha="left", va="center", fontsize=7.8)
        if week == 23:
            card.text(mid, .457, r"$w_d=0.8/L+0.2I\mathrm{(}d=d_*\mathrm{)}$",
                      ha="center", va="center", fontsize=9.4)
            card.text(mid, .350, r"$d_*$: lowest mean actual / forecast",
                      ha="center", va="center", fontsize=7.6)
            card.text(mid, .303, "load ratio across historical days",
                      ha="center", va="center", fontsize=7.6)
            card.text(mid, .260, "Selected-day weight: 14.3% to 31.4%",
                      ha="center", va="center", fontsize=7.6)
        else:
            domain_formula(card, mid, .457, after_sets[week], 9.4, f"membership_after_week{week}")
            card.text(mid, .350, f"Feasible price pairs: {rev['old_price_pairs']} to {rev['new_price_pairs']}",
                      ha="center", va="center", fontsize=8)
            fraction = rev["new_prices_selected_segments"] / rev["total_bid_segments"]
            left, length = xx+.026, width-.052
            style.rect(card, (left, .293), length, .027, facecolor="#E7E7E7")
            style.rect(card, (left, .293), length*fraction, .027, facecolor=BLUE)
            card.text(mid, .260, f"New-price bids: {rev['new_prices_selected_segments']}/336 ({fraction*100:.1f}%)",
                      ha="center", va="center", fontsize=7.6)
    # Three independent examples: deliberately no connectors between cards.
    card.text(.5, .171, r"$p^{\mathrm{bid}}_{h,j}$: bid price at hour $h$, segment $j$; prices in CNY/MWh.",
              ha="center", va="center", fontsize=7.6)
    card.text(.5, .119, r"$p_{25},p_{50},p_{75}$: 25th, 50th and 75th percentiles of the internal medium-term price scenarios.",
              ha="center", va="center", fontsize=7.4)
    card.text(.5, .067, r"$w_d$: total weight of the six joint load–price scenarios generated from historical day $d$.",
              ha="center", va="center", fontsize=7.6)
    card.text(.5, .015, r"$L=7$: lookback length; $d_*$: selected day; $I$: indicator (1 if true, 0 otherwise); MT: medium-term.",
              ha="center", va="center", fontsize=7.5)


def notes(summary):
    (OUT / "captions_and_evidence.txt").write_text("FIGURE 12 — Attribution-guided strategy adaptation in Shanxi scenario017.\n\n(a) Weekly realized profit gains over Baseline during the common 354-day period, 21 July 2024–9 July 2025, with a seven-day lookback. Each point is placed at the first deployment date of its original run week; the final week contains four days. The highlighted deployment intervals are Week15 (20–26 October 2024), Week23 (15–21 December 2024), and Week30 (2–8 February 2025). Scenario017 ranks second of the 50 forecast scenarios in total attribution-guided minus non-attribution profit, with a gain of CNY 2,881,677.32. All 51 displayed attribution-guided deployment cycles use accepted candidates.\n\n(b) Absolute monetary input-error contributions under the fixed Baseline model, computed from each proposal's three preceding completed historical days. The black outlines align with the three selected deployment weeks. Signed contributions are preserved in weekly_process.csv. The heatmap and Week23 card use Baseline-model attribution; the Week15 and Week30 cards separately use the current-strategy medium-term input sensitivity cited in the archived LLM decisions.\n\n(c) Three recorded model revisions, presented independently without arrows between examples. Week15 expands p_bid_(h,j) from {0,2000} to {0,p50,2000}. Here p_bid_(h,j) is the bid price at hour h and segment j (j=1,2); p50 is the median of the current day's internal medium-term price scenarios, clipped to [0,2000]; prices are CNY/MWh. This expands the feasible unordered two-segment price pairs from three to six. The recorded current-strategy medium-term input sensitivity is CNY 14,730.28. The newly available median price is chosen in 72 of 336 segment bids during deployment (21.4%; 62 distinct hourly decisions).\n\nWeek23 changes day-level total weights from w_d=1/L to w_d=0.8/L+0.2 I(d=d_*). Here L is the lookback length (seven days during deployment); d indexes a historical day; d_* is the day with the lowest daily mean actual-load/forecast-load ratio; I equals one when its condition holds and zero otherwise; w_d is the combined probability of the six internal joint load–price scenarios generated from day d by within-block shifts. Each of those six scenarios receives weight w_d/6. Thus 80% of total probability is distributed uniformly across historical days and the remaining 20% is assigned to the selected day. Its total weight rises from 1/7 (14.3%) to 0.8/7+0.2 (31.4%); each other day's weight is 0.8/7 (11.4%). The selected day is reidentified from the then-available historical window at each daily solve. This criterion is the lowest mean actual/forecast load ratio, not the lowest actual load. The same probability vector weights all joint-scenario settlement-cost terms. The card's CNY 396,016.50 load attribution is the signed positive Baseline-model contribution from the preceding proposal history. The archived reasoning also cites excess assessment costs when proposing the weighting change. Scenario construction, bid-price grid and cost-term definitions are retained in this edit: it is an adjustment to expected-cost weights, not a newly added risk/cost term.\n\nWeek30 expands p_bid_(h,j) from {0,p50,2000} to {0,p25,p50,p75,2000}. Symbols retain the definitions above; p25 and p75 are the 25th and 75th percentiles of the current day's internal medium-term price scenarios, also clipped to [0,2000]. Feasible two-segment price pairs expand from six to fifteen. The recorded current-strategy medium-term input sensitivity is CNY 60,761.78. The new quartile prices are chosen in 67 of 336 segment bids (19.9%; 34 lower-quartile and 33 upper-quartile selections). The 35 uses of the already available median price are not counted as new-price use.\n\nWeek15 and Week30 each change only the price_grid argument relative to the saved previous_strategy.py. Their scenario construction, scenario weights, cost terms and external market bid bounds are retained within each edit. The shared optimization model uses binary choices over the allowed price pairs, so these edits change the internal bid-price feasible set. The quoted sensitivities are historical input-replacement diagnostics for the current strategy, not deployed losses or forward counterfactual effects. Actual bid-price use is verified from all seven days of saved decisions and solver records for each week. Week23 weights are checked against all seven saved deployment input arrays: six internal scenarios receive 0.05238095 each and the other 36 receive 0.01904762 each, summing to one. The three candidates pass all four historical validation days, with full-policy gains over Baseline of CNY 102,469.84, 237,184.21 and 271,542.12, respectively. These are not isolated causal estimates of the individual code edits.\n\nDELIVERY\n\nReproduce: python code/attribution/code/figures/shanxi_strategy_process_v4/draw_figure12.py\nShared vector style/export helper: code/attribution/code/figures/shanxi_strategy_process_v1/draw_strategy_process.py\nPDF/SVG are vector originals; SVG has grouped editable text. The membership sign is drawn as a vector shape because the installed Times New Roman font lacks that glyph. All text uses Times New Roman Bold or Bold Italic. PNG is 600 dpi; the lightweight preview is rendered from the PDF. Exact code diffs, weekly data, observed price-use counts and deployment weights accompany the source. No optimization is rerun. Figure13, APEN/apen.tex, review replies and experimental records are unchanged.\n")


if __name__ == "__main__":
    style.configure()
    weekly, summary = load()
    load_weight_revision(summary)
    checks = style.export(draw(weekly, summary), "figure12_strategy_process")
    notes(summary)
    (OUT / "export_checks.json").write_text(json.dumps(checks, indent=2))
    print(json.dumps({"scenario_id": SID, "weeks": KEY_WEEKS, "export_checks": checks}, indent=2))



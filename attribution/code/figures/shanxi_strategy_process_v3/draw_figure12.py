"""Figure12 preview: scenario017 and its verified bid-price-domain revisions.

No new optimization experiment. Existing Figure13 and manuscript are untouched.
The requested objective-term example is omitted because the archived proposals
contain no newly introduced risk/cost term. Reweighting is not substituted.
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

OUT = _workspace.WorkspacePath(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/figures/shanxi_strategy_process_v3'))
ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
RUN = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4'))
STYLE = OUT.parent / "shanxi_strategy_process_v1/draw_strategy_process.py"
spec = _workspace.mapped_call(importlib.util.spec_from_file_location, [1], "existing_figure_style", STYLE)
style = importlib.util.module_from_spec(spec)
spec.loader.exec_module(style)
style.OUT = OUT
BLUE, RED, GRAY, PALE, LIGHT, GRID = style.BLUE, style.RED, style.GRAY, style.PALE, style.LIGHT, style.GRID
START, END, SID = "2024-07-21", "2025-07-09", 17
KEY_WEEKS = [15, 30]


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
                excluded_example="Scenario017 Week23 changes scenario probabilities only; excluded under user's requirement for a newly added cost or risk term.")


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
        if week not in KEY_WEEKS: continue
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
                       "Panel(b) uses fixed-Baseline-model attribution magnitudes; panel(c) separately labels the recorded current-strategy input sensitivity motivating each edit.",
                       "Current-strategy sensitivity uses only preceding proposal-history days in its historical input replacement; it is not actual deployed-policy loss.",
                       "Internal bid-price feasible domains change; common external price bounds and settlement rules do not.",
                       "Week15 and Week30 each change only the price_grid argument; scenario construction, weights, and the settlement-cost function are retained within each edit.",
                       "Deployment counts are observed choices in saved decisions, not a replay under the previous grid.",
                       "No added risk/cost term is supported by this archive; no objective-change card is included.",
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
    fig = plt.figure(figsize=(7.48,6.45))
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

    card=style.axis(fig,[.085,.042,.875,.362],"bid_domain_revision_timeline")
    card.set(xlim=(0,1),ylim=(0,1));card.axis("off")
    style.heading(card,"(c) LLM revisions to the feasible set of bid prices",y=1.025)
    width,gap=.466,.068
    before_sets=[r"\mathrm{\{}0,2000\mathrm{\}}",r"\mathrm{\{}0,p_{50},2000\mathrm{\}}"]
    after_sets=[r"\mathrm{\{}0,p_{50},2000\mathrm{\}}",r"\mathrm{\{}0,p_{25},p_{50},p_{75},2000\mathrm{\}}"]
    for i, rev in enumerate(summary["constraint_revisions"]):
        xx=i*(width+gap); mid=xx+width/2; w=rev["week"]
        style.rect(card,(xx,.160),width,.805,facecolor="white")
        style.rect(card,(xx,.855),width,.11,facecolor=PALE)
        date=pd.Timestamp(rev["start_date"]).strftime("%d %b %Y")
        card.text(mid,.91,f"Week{w} | {date}",ha="center",va="center",fontsize=8.9)
        sensitivity=rev["current_strategy_mt_input_sensitivity_cny"]/1000
        card.text(mid,.803,f"Current-strategy MT-price sensitivity: {sensitivity:.2f}k CNY",
                  ha="center",va="center",fontsize=7.6)
        card.text(xx+.022,.710,"Before",ha="left",va="center",fontsize=8.1)
        domain_formula(card,mid+.024,.710,before_sets[i],11.0,f"membership_before_week{w}")
        card.add_patch(FancyArrowPatch((mid,.662),(mid,.603),arrowstyle="-|>",
                                      mutation_scale=9,lw=.85,color="black"))
        revised=style.rect(card,(xx+.013,.475),width-.026,.13,facecolor=PALE)
        revised.set_edgecolor(BLUE)
        card.text(xx+.022,.540,"After",ha="left",va="center",fontsize=8.1)
        domain_formula(card,mid+.024,.540,after_sets[i],10.6,f"membership_after_week{w}")
        card.text(mid,.418,f"{rev['old_price_pairs']} to {rev['new_price_pairs']} feasible two-segment price pairs",
                  ha="center",va="center",fontsize=8.3)
        card.text(mid,.345,"New prices used in the following deployment week",
                  ha="center",va="center",fontsize=7.8)
        frac=rev["new_prices_selected_segments"]/rev["total_bid_segments"]
        left=xx+.045; length=width-.090
        style.rect(card,(left,.255),length,.039,facecolor="#E7E7E7")
        style.rect(card,(left,.255),length*frac,.039,facecolor=BLUE)
        card.text(mid,.205,f"{rev['new_prices_selected_segments']} / 336 bid segments ({frac*100:.1f}%)",
                  ha="center",va="center",fontsize=8.1)
    arrow=FancyArrowPatch((width+.007,.540),(width+gap-.007,.540),arrowstyle="-|>",
                          mutation_scale=10,lw=.9,color="black")
    arrow.set_gid("connector_between_revisions");card.add_patch(arrow)
    card.text(.5,.086,r"$p^{\mathrm{bid}}_{h,j}$: bid price at hour $h$, segment $j$; prices in CNY/MWh.",
              ha="center",va="center",fontsize=7.8)
    card.text(.5,.016,r"$p_{25},p_{50},p_{75}$: 25th, 50th and 75th percentiles of the internal medium-term price scenarios.",
              ha="center",va="center",fontsize=7.5)
    return fig


def notes(summary):
    (OUT/"captions_and_evidence.txt").write_text("FIGURE 12 — Attribution-guided strategy adaptation in Shanxi scenario017.\n\nScenario017 has the second-largest attribution-guided minus non-attribution total profit gain among the 50 scenarios under the common 354-day evaluation interval (21 July 2024–9 July 2025) and seven-day lookback configuration. Its paired gain is CNY 2,881,677.32. Total attribution-guided and non-attribution profits are CNY 28,219,792.38 and 25,338,115.06.\n\n(a) Weekly realized profit gains over Baseline. Points are positioned on the first deployment date of each original run week; the final week has four days. The shaded intervals identify Week15 (20–26 October 2024) and Week30 (2–8 February 2025). Original week numbers are retained. All 51 scored deployment cycles in this scenario use their accepted attribution-guided candidate; no fallback is inserted. (b) Absolute monetary input-error contributions under the fixed Baseline model, computed from each proposal's three completed historical days. The heatmap uses magnitudes, not correction directions. Signed data are in weekly_process.csv. This Baseline-model attribution is distinct from the current-strategy sensitivity cited in the model cards.\n\n(c) Two directly verified changes to the internal feasible domain of bid prices. Week15 changes p_bid_(h,j) in {0,2000} to p_bid_(h,j) in {0,p50,2000}. Here p_bid_(h,j) is the bid price of segment j at hour h; j is 1 or 2; p50 is the median of the current day's internal medium-term price scenarios, clipped to [0,2000]; all prices are in CNY/MWh. The two-segment choices expand from three to six unordered price pairs. The recorded current-strategy medium-term input sensitivity is CNY 14,730.28. During deployment, the newly allowed median price is selected in 72 out of 336 segment bids (62 hourly decisions).\n\nWeek30 changes p_bid_(h,j) in {0,p50,2000} to p_bid_(h,j) in {0,p25,p50,p75,2000}. Here p_bid_(h,j), h and j have the same meanings, and p25, p50 and p75 are respectively the 25th, 50th and 75th percentiles of the same current day's internal medium-term price scenarios, clipped to [0,2000]. The two-segment choices expand from six to fifteen price pairs. The recorded current-strategy medium-term input sensitivity is CNY 60,761.78. During deployment, the newly added quartile prices are selected in 67 out of 336 segment bids (34 at the lower quartile and 33 at the upper quartile). The 35 uses of the previously available median price are not counted as new-price use.\n\nEach update changes only the price_grid argument in the archived proposal relative to its previous_strategy.py. Within each comparison, scenario construction, scenario weights, cost-function form, external bid bounds and settlement rules remain unchanged. The shared Gurobi model creates binary variables for the allowed price pairs and constrains their sum to one. Thus these are edits to the internal decision feasible set, not a change in the market's permitted price range. Price choices, pair counts, and actual use are checked against all seven deployment days' saved solver inputs, solver traces, and decision records. Both candidates pass all four historical validation days; their four-day gains over Baseline are CNY 102,469.84 and 271,542.12. These validation gains compare complete policies against Baseline, rather than isolate the grid edit.\n\nThe sensitivity figures in the cards are historical input-replacement diagnostics for the current strategy using preceding proposal days. They are not the Baseline-model heatmap values, not measured deployment regret, and not a forward counterfactual comparison. They are included because the saved LLM decision explicitly cites those current-strategy sensitivities when changing the price domain. MT abbreviates medium-term.\n\nREQUESTED OBJECTIVE EXAMPLE\n\nNo objective-revision card is shown. The user required an actually added risk term or cost term and excluded scenario reweighting as a substitute. All 52 scenario017 proposals, and all 2,600 attribution-guided proposals in this seven-day run, call the shared expected_two_price helper (or the fixed fallback when history is empty). The shared monetary objective remains the price-spread settlement plus four assessment-cost terms. No added risk/cost term was found. Scenario017 Week23 assigns extra probability to a low-load historical day, but that is an objective-weight adjustment and is deliberately excluded. The fixed numerical tie-breaking objective is also not an LLM-added economic term. This finding is recorded in figure_data.json; it is not inserted as an empty or speculative card in the scientific figure.\n\nDELIVERY AND SCOPE\n\nReproduce: python3.11 code/attribution/code/figures/shanxi_strategy_process_v3/draw_figure12.py\nShared vector style/export helper: code/attribution/code/figures/shanxi_strategy_process_v1/draw_strategy_process.py\nPDF and SVG are vector originals. SVG retains grouped editable text; PDF embeds Times New Roman Bold and Bold Italic. The membership operator, which is absent from the installed Times New Roman fonts, is drawn as a vector symbol; formula letters, numbers and subscripts remain live text. PNG is 600 dpi; the lightweight preview is rendered from the PDF. Source data, actual price-use counts, exact code diffs, and the objective-term audit are retained alongside the figure. No optimization is rerun. Figure13 remains the scenario037 preview in shanxi_strategy_process_v1; the manuscript and review response are unchanged.\n")


if __name__=="__main__":
    style.configure()
    weekly,summary=load()
    checks=style.export(draw(weekly,summary),"figure12_strategy_process")
    notes(summary)
    (OUT/"export_checks.json").write_text(json.dumps(checks,indent=2))
    print(json.dumps({"scenario_id":SID,"objective_term_found":False,"export_checks":checks},indent=2))

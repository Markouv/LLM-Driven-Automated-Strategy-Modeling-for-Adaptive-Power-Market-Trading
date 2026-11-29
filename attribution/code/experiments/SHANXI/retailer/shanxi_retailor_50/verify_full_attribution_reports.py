"""Independently check remaining completed-week attribution reports.

The first 550 new reports (weeks 4–14) were checked after the numerical repair.
This continues from week 15 without modifying reports or authoring policies.
It uses only each report's three design days and a post-study exact reference.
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

import argparse
Path = _workspace.WorkspacePath
import time
from audit_full_policy_replay import OUT, audit_attribution_reports, read_json, write_json, require


def verify(through_week=52):
    require(15 <= through_week <= 52, 'Remaining-report range')
    prior = read_json(OUT/'technical_diagnostics/attribution_precision_before_numeric_focus3/summary.json')
    require(prior['cases_checked'] == 550 and prior['failures'] == 0, 'Initial 550-report verification')
    dest = OUT/'attribution_reference_verification';dest.mkdir(exist_ok=True)
    started=time.monotonic();weeks=[]
    for week in range(15,through_week+1):
        target=dest/f'week_{week:02d}.json'
        if target.exists():
            item=read_json(target)
            require(item['checked_cases']==50, 'Saved verification coverage')
        else:
            passed=[];failures=[];maximum=0.
            for sid in range(1,51):
                case=OUT/'with_attribution'/f'{sid:03d}'/f'week_{week:02d}'
                require((case/'completed.json').exists(), 'Check only completed experiment weeks')
                try:
                    result=audit_attribution_reports(week=week,scenario_ids=(sid,))
                    passed.append(sid);maximum=max(maximum,result['maximum_numeric_difference_cny'])
                except Exception as exc:
                    failures.append(dict(scenario_id=sid,type=type(exc).__name__,message=str(exc)))
            item=dict(week=week,checked_cases=50,passed_cases=passed,failures=failures,
                maximum_passed_difference_cny=maximum,gurobi_optimizer_calls=0,
                external_api_calls=0,original_reports_modified=False)
            write_json(target,item)
        weeks.append(item)
        print(dict(week=week,passed=len(item['passed_cases']),failed=len(item['failures'])),flush=True)
    report=dict(status='passed' if all(not x['failures'] for x in weeks) else 'differences_detected',
        through_week=through_week,full_new_report_coverage=through_week==52,
        newly_authored_reports_checked=550+sum(x['checked_cases'] for x in weeks),
        preserved_prefix_reports=150,prefix_note='The original three-week reports are retained byte-for-byte and checked by the main audit; this additional reconstruction covers new reports only.',
        failures=sum(len(x['failures']) for x in weeks),
        maximum_passed_difference_cny=max([prior['maximum_passed_difference_cny']]+[x['maximum_passed_difference_cny'] for x in weeks]),
        elapsed_seconds=time.monotonic()-started,gurobi_optimizer_calls=0,external_api_calls=0,
        scored_week_data_used=False,original_reports_modified=False)
    write_json(dest/'summary.json',report)
    require(report['failures']==0, 'Attribution reference differences require review; retain all reports and policies')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--through-week',type=int,default=52)
    print(verify(parser.parse_args().through_week))

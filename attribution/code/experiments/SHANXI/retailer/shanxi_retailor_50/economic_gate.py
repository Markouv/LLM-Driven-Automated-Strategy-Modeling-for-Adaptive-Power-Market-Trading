"""Past-only economic acceptance for a free-form model-generated strategy."""
import numpy as np
from economic_revision import RULES, FIXED, ROLLING, solve_policy
from trading import parameters, validate_decision, settle, dispose


def validate_generated_economics(solver, validation_params):
    hf=np.asarray(validation_params.get('history_forecast',[]))
    ha=np.asarray(validation_params.get('history_actual',[]))
    if hf.shape!=(7,24,3) or ha.shape!=hf.shape:
        return dict(passed=False,reason='Insufficient seven-day validation history',daily=[])
    daily=[]
    for day in range(3,7):
        p=parameters(hf[day],hf[:day],ha[:day]);result=None
        try:
            result=solver(p);validate_decision(result,p)
            candidate=settle(result,ha[day])['profit']
        except Exception as error:
            return dict(passed=False,reason=f'Historical execution failed: {type(error).__name__}: {error}',daily=daily)
        finally:
            if result is not None:dispose(result)
        fixed=settle(solve_policy(FIXED,hf[day],hf[:day],ha[:day]),ha[day])['profit']
        rolling=settle(solve_policy(ROLLING,hf[day],hf[:day],ha[:day]),ha[day])['profit']
        daily.append(dict(history_day_index=day,prior_days=day,profit=candidate,
            fixed_profit=fixed,rolling_profit=rolling,gain_vs_fixed=candidate-fixed))
    gains=np.array([x['gain_vs_fixed'] for x in daily]);tol=RULES['monetary_tolerance_cny']
    count=int((gains>=-tol).sum())
    passed=bool(gains.sum()>tol and count>=RULES['acceptance_noninferior_days'])
    return dict(passed=passed,reason='positive cumulative gain and at least 3 of 4 noninferior days' if passed
        else 'failed the historical economic criterion',gain_vs_fixed=float(gains.sum()),
        noninferior_days=count,daily=daily,validation_is_future_profit_selection=False)

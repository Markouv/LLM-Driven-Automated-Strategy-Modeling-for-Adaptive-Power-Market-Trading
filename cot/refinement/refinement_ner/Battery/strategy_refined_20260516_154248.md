# Refined BESS Dual-Market Bidding Optimisation Model

Below is the refined strategy logic obtained by applying the recommendation report exactly and traceably. I keep the original **forecast-input form** of the strategy as the base model, and apply only the changes explicitly supported by recommendations. Unchanged parts are marked **unchanged**.

---

# 1. Refinement Scope and Recommendation Mapping

The refined strategy incorporates the following recommendation-driven changes:

- **[Rec 1]** Gate or remove the spot-arbitrage objective term under invalid forecast quality  
- **[Rec 2]** Add a terminal SOC target or terminal SOC penalty  
- **[Rec 3]** Add SOC operating buffers  
- **[Rec 4]** Replace the single-path deterministic optimization with a robust / rolling multi-scenario optimization  
- **[Rec 5]** Increase the degradation penalty when forecast quality is poor  

Per the report’s dependency note, **Rec 4 should follow after Rec 1**, and **Rec 5 may have limited incremental effect if Rec 1 sets the energy objective weight to zero**. Nevertheless, because the task requires a complete refined strategy and Rec 5 is explicitly recommended, it is retained in the model.

---

# 2. Refined Strategy Overview

## Before refinement
The current model is a **single-scenario deterministic MILP** that maximizes:
- spot arbitrage revenue using point forecast \(\hat{\rho}_t\),
- FCAS revenue using point forecast \(\hat{\alpha}_{t,f}\),
- minus fixed degradation cost.

It uses the full physical SOC range \([\underline{E},\bar{E}]\), and has no terminal SOC treatment.

## After refinement
The refined model becomes a **scenario-based robust/stochastic day-ahead bidding model with rolling re-optimization**, in which:
1. the spot-arbitrage term is **quality-gated** by weight \(w_E\), with immediate setting \(w_E=0\) under the current invalid forecast condition **[Rec 1]**;
2. end-of-day stored energy is assigned value through a **soft terminal SOC target penalty** **[Rec 2]**;
3. the dispatch uses **buffered economic SOC bounds** instead of the full physical bounds **[Rec 3]**;
4. spot-price uncertainty is handled through a **multi-scenario robust/stochastic objective** with first-stage bids and scenario-wise profit evaluation, together with **rolling re-optimization** as forecasts update **[Rec 4]**;
5. the degradation coefficient is replaced by a **forecast-reliability-adjusted effective degradation cost** \(c^{\mathrm{deg,eff}}\) **[Rec 5]**.

FCAS forecast treatment, physical battery limits, mutual exclusivity logic, and FCAS headroom logic remain **unchanged unless explicitly modified below**.

---

# 3. Updated Notation and Definitions

## 3.1 Sets and Indices

### Unchanged
- \(\mathcal{T} = \{1,\dots,48\}\): 30-minute intervals in a trading day
- \(\mathcal{F} = \{0,\dots,9\}\): FCAS services
- \(\mathcal{F}^+\): raise services
- \(\mathcal{F}^-\): lower services

### New
- \(\Omega\): set of spot-price scenarios, indexed by \(\omega\)

This is introduced by **[Rec 4]** to replace the single-path deterministic treatment with multi-scenario evaluation.

---

## 3.2 Input Parameters

## 3.2.1 Existing parameters

### Unchanged
All original plant and market parameters remain unchanged unless noted:
\[
\bar{P}^d,\ \bar{P}^c,\ \bar{E},\ \underline{E},\ \eta^d,\ \eta^c,\ E_0,\ LF,\ \Delta t,\ UEL_f,\ LEL_f,\ \tau_f
\]
and the FCAS forecast input \(\hat{\alpha}_{t,f}\).

---

## 3.2.2 Revised and new forecast-related inputs

### Replacing the single spot-price path with scenario inputs — [Rec 4]
Instead of one deterministic spot-price path \(\hat{\rho}_t\), use:
- \(\rho_{t,\omega}\): spot-price scenario at interval \(t\) under scenario \(\omega\), in \$/MWh
- \(p_\omega\): probability weight of scenario \(\omega\), with
\[
p_\omega \ge 0,\qquad \sum_{\omega\in\Omega} p_\omega = 1
\]

This change is required by **[Rec 4]** because the deterministic single-path formulation was identified as structurally mismatched to heavy-tailed forecast error.

### Energy objective weight — [Rec 1]
- \(w_E \in [0,1]\): quality gate on the energy-arbitrage objective term

Recommended immediate setting from the report:
\[
w_E = 0
\]

Causal logic: **[Rec 1]** states that the spot-price forecast is invalid, so the energy-arbitrage profit signal should be structurally disabled or gated.

### Forecast-error calibration inputs for robust width / reliability — [Rec 4], [Rec 5]
- \(MAE\): recent spot-price forecast mean absolute error
- \(RMSE\): recent spot-price forecast root mean squared error
- \(\Delta_t\): uncertainty width used for robust scenario construction or interval range calibration

Recommended initial calibration basis from **[Rec 4]**:
\[
\Delta_t \approx 38\text{ to }44\ \$/\text{MWh}
\]

### Robustness penalty parameter — [Rec 4]
- \(\lambda_{\mathrm{rob}} \ge 0\): penalty weight on downside profit shortfall across scenarios

### Reference profit level — [Rec 4]
- \(\bar{\Pi}\): reference profit used in the downside shortfall penalty

The recommendation gives the robust form
\[
\max \sum_{\omega\in\Omega} p_\omega \Pi_\omega - \lambda_{\mathrm{rob}}\sum_{\omega\in\Omega} p_\omega \max(0,\bar{\Pi}-\Pi_\omega)
\]
so \(\bar{\Pi}\) is introduced exactly for that purpose.

---

## 3.2.3 Terminal SOC parameters — [Rec 2]
- \(E^{\mathrm{term}}\): target end-of-day SOC  
- \(c^{\mathrm{term}} \ge 0\): penalty on deviation from the terminal target

Recommended starting values from the report:
\[
E^{\mathrm{term}} = E_0 = 25\ \text{MWh},\qquad c^{\mathrm{term}} = 30\ \$/\text{MWh}
\]

Causal logic: **[Rec 2]** identifies missing terminal SOC discipline as a structural source of end-of-horizon instability.

---

## 3.2.4 SOC buffer parameters — [Rec 3]
- \(\delta^{low} \ge 0\): lower SOC operating buffer
- \(\delta^{high} \ge 0\): upper SOC operating buffer

Recommended starting values:
\[
\delta^{low}=5\ \text{MWh},\qquad \delta^{high}=5\ \text{MWh}
\]

Optional asymmetric setting noted in the report:
\[
\delta^{low}=7.5\ \text{MWh},\qquad \delta^{high}=5\ \text{MWh}
\]

Causal logic: **[Rec 3]** aims to reduce interval-0 binding flips by shrinking the usable economic SOC range.

---

## 3.2.5 Reliability-adjusted degradation parameters — [Rec 5]
- \(c^{\mathrm{deg}}\): base degradation cost, unchanged as the physical/economic baseline
- \(\kappa \ge 0\): scaling coefficient linking forecast error to effective degradation cost
- \(q^{err}\in[0,1]\): normalized forecast-error index
- \(c^{\mathrm{deg,eff}}\): effective degradation cost used in the refined objective

Defined exactly as recommended:
\[
q^{err} = \min\left(1,\frac{MAE}{40}\right)
\]
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}}\left(1+\kappa q^{err}\right)
\]

Recommended initial calibration from **[Rec 5]**:
with \(MAE=38.04\), \(\kappa=0.5\),
\[
q^{err}=0.951,\qquad c^{\mathrm{deg,eff}}\approx 29.51\ \$/\text{MWh}
\]

Causal logic: if energy-price signals are poor, cycling should face a higher hurdle.

---

# 4. Updated Decision Variables

## 4.1 First-stage bidding / dispatch variables

Under **[Rec 4]**, bids remain first-stage decisions shared across scenarios.

### Unchanged in role
- \(P_t^d \in [0,\bar{P}^d]\): discharge power at interval \(t\)
- \(P_t^c \in [0,\bar{P}^c]\): charge power at interval \(t\)
- \(A_{t,f} \ge 0\): FCAS quantity for service \(f\) at interval \(t\)
- \(u_t \in \{0,1\}\): discharge mode indicator

These remain day-ahead decision variables.

---

## 4.2 Scenario-dependent state variables — [Rec 4]

Because profit is now evaluated over multiple spot-price realizations, the **state trajectory must be feasible in every scenario covered by the robust/stochastic model**. The recommendation says to “keep bid variables first-stage, evaluate profit over multiple price realizations.” To make the decision flow complete and executable, define:

- \(E_{t,\omega}\): state of charge at end of interval \(t\) in scenario \(\omega\)

This is a minimal structural extension needed to cover all scenarios.

---

## 4.3 Terminal deviation variables — [Rec 2]
- \(s_\omega^+ \ge 0\): positive deviation above terminal target in scenario \(\omega\)
- \(s_\omega^- \ge 0\): negative deviation below terminal target in scenario \(\omega\)

These implement the recommended soft terminal target:
\[
E_{48,\omega} - E^{\mathrm{term}} = s_\omega^+ - s_\omega^-
\]

---

## 4.4 Downside-risk auxiliary variables — [Rec 4]
To express
\[
\max(0,\bar{\Pi}-\Pi_\omega)
\]
linearly, define:
- \(z_\omega \ge 0\): downside profit shortfall under scenario \(\omega\)

with
\[
z_\omega \ge \bar{\Pi} - \Pi_\omega,\qquad z_\omega \ge 0
\]

This is the natural linear reformulation of the recommendation’s robust/stochastic objective.

---

# 5. Updated Intermediate Expressions

## 5.1 Adjusted gross energy

### Unchanged
\[
AGE_t = (P_t^d - P_t^c)\Delta t
\]

---

## 5.2 Scenario-wise profit components

For each scenario \(\omega\in\Omega\):

### Energy revenue — modified by [Rec 1] and [Rec 4]
\[
\Pi_\omega^E = \sum_{t\in\mathcal{T}} (P_t^d - P_t^c)\Delta t \, LF \,\rho_{t,\omega}
\]

Compared with the original:
- \(\hat{\rho}_t\) is replaced by \(\rho_{t,\omega}\) **[Rec 4]**
- this term will be multiplied by \(w_E\) **[Rec 1]**

### FCAS revenue — unchanged except for scenario accounting structure
\[
\Pi^A = \sum_{t\in\mathcal{T}} \sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
\]

The FCAS forecast remains as in the original model because the recommendations do not call for changing FCAS forecast treatment.

### Degradation cost — modified by [Rec 5]
\[
C^{\mathrm{deg}} = c^{\mathrm{deg,eff}} \sum_{t\in\mathcal{T}} (P_t^d + P_t^c)\Delta t
\]

### Terminal SOC penalty — [Rec 2]
For each scenario \(\omega\):
\[
C_{\omega}^{\mathrm{term}} = c^{\mathrm{term}}(s_\omega^+ + s_\omega^-)
\]

### Total scenario profit — [Rec 2], [Rec 4], [Rec 5]
\[
\Pi_\omega = w_E \Pi_\omega^E + \Pi^A - C^{\mathrm{deg}} - C_\omega^{\mathrm{term}}
\]

Note:
- FCAS revenue and degradation cost are first-stage quantities and therefore scenario-invariant.
- Terminal penalty is scenario-dependent because \(E_{48,\omega}\) is scenario-dependent.

---

# 6. Updated Objective Function

## 6.1 Refined robust/stochastic objective — [Rec 1], [Rec 4], [Rec 2], [Rec 5]

The refined objective is:

\[
\max \quad \sum_{\omega\in\Omega} p_\omega \Pi_\omega - \lambda_{\mathrm{rob}}\sum_{\omega\in\Omega} p_\omega z_\omega
\]

subject to
\[
z_\omega \ge \bar{\Pi} - \Pi_\omega,\qquad z_\omega \ge 0,\qquad \forall \omega\in\Omega
\]

Substituting \(\Pi_\omega\):

\[
\max \quad \sum_{\omega\in\Omega} p_\omega
\left[
w_E \sum_{t\in\mathcal{T}} (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,\omega}
+\sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-c^{\mathrm{deg,eff}}\sum_{t\in\mathcal{T}}(P_t^d+P_t^c)\Delta t
-c^{\mathrm{term}}(s_\omega^+ + s_\omega^-)
\right]
-\lambda_{\mathrm{rob}}\sum_{\omega\in\Omega} p_\omega z_\omega
\]

Since \(\sum_\omega p_\omega = 1\), the scenario-invariant terms can be interpreted as entering once in expectation.

---

## 6.2 Immediate operating setting under current report — [Rec 1]
Because the report explicitly states the spot-price forecast is **INVALID**, the immediate setting is:
\[
w_E = 0
\]

So, in the current operating regime, the energy-arbitrage term is disabled in the objective:
\[
\Pi_\omega = \Pi^A - C^{\mathrm{deg}} - C_\omega^{\mathrm{term}}
\]

This is the direct implementation of **[Rec 1]**.

### Why this change is made
- **Why modified:** the deterministic arbitrage term was the dominant source of instability under unusable spot forecasts.
- **What changed:** the spot revenue term is no longer trusted unconditionally; it is gated by \(w_E\), with current value zero.
- **Expected effect:** reduced transmission of forecast error into dispatch, lower dual volatility, and lower bad-day realized profit loss.

---

# 7. Updated Constraint Set

## C1 — Charge/Discharge Mutual Exclusivity

### Unchanged
\[
P_t^d \le \bar{P}^d u_t,\qquad \forall t\in\mathcal{T}
\]
\[
P_t^c \le \bar{P}^c (1-u_t),\qquad \forall t\in\mathcal{T}
\]

No recommendation requires changing this logic.

---

## C2 — Power Bounds

### Unchanged
\[
0 \le P_t^d \le \bar{P}^d,\qquad \forall t\in\mathcal{T}
\]
\[
0 \le P_t^c \le \bar{P}^c,\qquad \forall t\in\mathcal{T}
\]

---

## C3 — Joint Energy–FCAS Power Capacity Constraint

### Unchanged
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar{P}^d,\qquad \forall t\in\mathcal{T}
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar{P}^c,\qquad \forall t\in\mathcal{T}
\]

---

## C4 — FCAS Enablement Limits

### Unchanged
For raise services:
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall t\in\mathcal{T},\ f\in\mathcal{F}^+
\]

For lower services:
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall t\in\mathcal{T},\ f\in\mathcal{F}^-
\]

Non-negativity:
\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal{T},\ f\in\mathcal{F}
\]

---

## C5 — SOC Dynamics

## Before
The original model had one deterministic SOC trajectory:
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

## After — scenario-indexed state dynamics [Rec 4]
\[
E_{t,\omega} = E_{t-1,\omega} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal{T},\ \forall \omega\in\Omega
\]

with initial condition
\[
E_{0,\omega} = E_0,\qquad \forall \omega\in\Omega
\]

### Why this change is made
- **Source:** [Rec 4]
- **Why modified:** once the optimization is evaluated across scenarios, the state trajectory must be explicitly represented for every scenario.
- **What changed:** a single deterministic SOC state \(E_t\) becomes scenario-dependent \(E_{t,\omega}\).
- **Expected effect:** decisions are chosen for feasibility and stability across multiple spot-price realizations rather than one fragile path.

---

## C6 — SOC Bounds

## Before
\[
\underline{E} \le E_t \le \bar{E},\qquad \forall t
\]

## After — buffered economic bounds [Rec 3]
\[
\underline{E} + \delta^{low} \le E_{t,\omega} \le \bar{E} - \delta^{high},
\qquad \forall t\in\mathcal{T},\ \forall \omega\in\Omega
\]

Recommended starting values:
\[
\delta^{low}=5,\qquad \delta^{high}=5 \quad \text{MWh}
\]

### Why this change is made
- **Source:** [Rec 3]
- **Why modified:** the original model used the full physical SOC range as the dispatch range, which made interval-0 binding flips frequent under forecast error.
- **What changed:** hard physical bounds are kept as plant knowledge, but the optimization uses narrower economic bounds.
- **Expected effect:** less operation at SOC edges, fewer active-set flips, lower SOC volatility, and more stable day-wide schedules.

---

## C7 — Terminal SOC balance

### New constraint — [Rec 2]
For each scenario:
\[
E_{48,\omega} - E^{\mathrm{term}} = s_\omega^+ - s_\omega^-,
\qquad \forall \omega\in\Omega
\]
\[
s_\omega^+ \ge 0,\qquad s_\omega^- \ge 0,\qquad \forall \omega\in\Omega
\]

### Why this change is made
- **Source:** [Rec 2]
- **Why modified:** the original model assigned zero continuation value to end-of-day stored energy.
- **What changed:** terminal SOC is anchored to a target through deviation variables and an objective penalty.
- **Expected effect:** reduced end-of-horizon over-discharge/over-charge and more stable intertemporal energy valuation.

---

## C8 — Downside-risk shortfall constraints

### New constraints — [Rec 4]
For each scenario:
\[
z_\omega \ge \bar{\Pi} - \Pi_\omega,\qquad \forall \omega\in\Omega
\]
\[
z_\omega \ge 0,\qquad \forall \omega\in\Omega
\]

### Why this change is made
- **Source:** [Rec 4]
- **Why modified:** the recommendation explicitly adds a robust downside penalty across scenarios.
- **What changed:** the model now penalizes profit shortfall relative to a reference level.
- **Expected effect:** reduced tail-loss sensitivity and less dependence on one extreme forecast path.

---

# 8. Complete Refined Optimization Model

The complete refined model is:

\[
\max \quad \sum_{\omega\in\Omega} p_\omega \Pi_\omega - \lambda_{\mathrm{rob}}\sum_{\omega\in\Omega} p_\omega z_\omega
\]

where
\[
\Pi_\omega =
w_E \sum_{t\in\mathcal{T}} (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,\omega}
+\sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-c^{\mathrm{deg,eff}}\sum_{t\in\mathcal{T}}(P_t^d+P_t^c)\Delta t
-c^{\mathrm{term}}(s_\omega^+ + s_\omega^-)
\]

and
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}}\left(1+\kappa q^{err}\right),\qquad
q^{err}=\min\left(1,\frac{MAE}{40}\right)
\]

subject to, for all \(t\in\mathcal{T}\), \(f\in\mathcal{F}\), \(\omega\in\Omega\):

### Power-mode constraints
\[
P_t^d \le \bar{P}^d u_t
\]
\[
P_t^c \le \bar{P}^c (1-u_t)
\]
\[
0 \le P_t^d \le \bar{P}^d
\]
\[
0 \le P_t^c \le \bar{P}^c
\]

### Joint energy-FCAS capacity
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar{P}^d
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar{P}^c
\]

### FCAS enablement
\[
A_{t,f} \le UEL_f - P_t^d,\qquad f\in\mathcal{F}^+
\]
\[
A_{t,f} \le P_t^c - LEL_f,\qquad f\in\mathcal{F}^-
\]
\[
A_{t,f}\ge 0
\]

### Scenario-wise SOC dynamics
\[
E_{0,\omega}=E_0
\]
\[
E_{t,\omega} = E_{t-1,\omega} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### Buffered SOC bounds
\[
\underline{E} + \delta^{low} \le E_{t,\omega} \le \bar{E} - \delta^{high}
\]

### Terminal SOC treatment
\[
E_{48,\omega} - E^{\mathrm{term}} = s_\omega^+ - s_\omega^-
\]
\[
s_\omega^+ \ge 0,\qquad s_\omega^- \ge 0
\]

### Downside-risk auxiliary constraints
\[
z_\omega \ge \bar{\Pi} - \Pi_\omega
\]
\[
z_\omega \ge 0
\]

### Variable domains
\[
u_t \in \{0,1\}
\]

---

# 9. Rolling Decision Flow

This is required by **[Rec 4]**, which recommends robust / rolling optimization rather than a one-shot single-path solution.

## Day-ahead / D-2 optimization step
At each optimization run:
1. collect scenario set \(\{\rho_{t,\omega}\}_{\omega\in\Omega}\), probabilities \(p_\omega\), and FCAS point forecasts \(\hat{\alpha}_{t,f}\);
2. compute forecast reliability statistics \(MAE\), \(q^{err}\), and \(c^{\mathrm{deg,eff}}\);
3. set the energy objective gate \(w_E\):
   - under the current report condition:  
     \[
     w_E=0
     \]
4. solve the robust/stochastic optimization above;
5. submit the resulting first-stage quantities \(\{P_t^d,P_t^c,A_{t,f}\}\).

## Rolling refresh step
When updated forecast/scenario information becomes available before later intervals:
1. update \(\rho_{t,\omega}\), \(p_\omega\), and error diagnostics;
2. retain the same refined model structure;
3. re-solve over the remaining horizon using the current realized SOC as the new initial condition.

### Why this is included
- **Source:** [Rec 4]
- **Why modified:** the report explicitly states that single-path deterministic optimization is structurally mismatched to heavy-tailed forecast error.
- **Expected effect:** continual adaptation to new information and lower exposure to stale forecast errors.

---

# 10. Comparative Summary: Before vs After

## 10.1 Spot-price treatment
### Before
\[
\Pi^E = \sum_t (P_t^d-P_t^c)\Delta t \, LF\, \hat{\rho}_t
\]

### After — [Rec 1], [Rec 4]
\[
\Pi_\omega^E = \sum_t (P_t^d-P_t^c)\Delta t \, LF\, \rho_{t,\omega},
\qquad \text{weighted by } w_E
\]

Immediate current setting:
\[
w_E=0
\]

### Difference
The spot-arbitrage signal is no longer fully trusted. It is both:
- scenario-based rather than single-path, and
- gated off under invalid forecast quality.

---

## 10.2 Optimization paradigm
### Before
Single-scenario deterministic MILP.

### After — [Rec 4]
Scenario-based robust/stochastic optimization with downside-risk penalty and rolling re-optimization.

### Difference
The model is no longer optimized for one forecast path; it is optimized for stability across multiple possible price realizations.

---

## 10.3 SOC operating range
### Before
\[
\underline{E}\le E_t\le \bar{E}
\]

### After — [Rec 3]
\[
\underline{E}+\delta^{low}\le E_{t,\omega}\le \bar{E}-\delta^{high}
\]

### Difference
The refined strategy uses an economic SOC range narrower than the physical range to reduce boundary-induced instability.

---

## 10.4 End-of-day energy treatment
### Before
No terminal SOC condition.

### After — [Rec 2]
\[
E_{48,\omega} - E^{\mathrm{term}} = s_\omega^+ - s_\omega^-,
\qquad
c^{\mathrm{term}}(s_\omega^+ + s_\omega^-)
\text{ penalized in the objective}
\]

### Difference
Stored energy at the end of the horizon now has explicit economic value, which stabilizes horizon-end dispatch.

---

## 10.5 Degradation cost
### Before
\[
C^{\mathrm{deg}} = c^{\mathrm{deg}}\sum_t (P_t^d+P_t^c)\Delta t
\]

### After — [Rec 5]
\[
C^{\mathrm{deg}} = c^{\mathrm{deg,eff}}\sum_t (P_t^d+P_t^c)\Delta t
\]
with
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}}(1+\kappa q^{err}),\qquad
q^{err}=\min(1,MAE/40)
\]

### Difference
The throughput penalty is raised when forecast quality is poor, making cycling less aggressive under uncertainty.

---

## 10.6 Unchanged logic
The following components are **unchanged** because the recommendations do not call for modifying them:
- charge/discharge mutual exclusivity;
- discharge and charge power limits;
- FCAS joint power-capacity sharing logic;
- FCAS enablement structure;
- FCAS forecast input form \(\hat{\alpha}_{t,f}\);
- response-time energy deduction form for raise FCAS in SOC dynamics;
- binary operating mode variable \(u_t\).

---

# 11. Practical Parameter Settings from the Report

For immediate use under the current report:

- **[Rec 1]**  
  \[
  w_E = 0
  \]

- **[Rec 2]**  
  \[
  E^{\mathrm{term}} = 25\ \text{MWh},\qquad c^{\mathrm{term}} = 30\ \$/\text{MWh}
  \]

- **[Rec 3]**  
  \[
  \delta^{low}=5\ \text{MWh},\qquad \delta^{high}=5\ \text{MWh}
  \]

- **[Rec 4]**  
  use scenario-based spot-price inputs \(\rho_{t,\omega}\) and probabilities \(p_\omega\), with uncertainty widths initially calibrated around
  \[
  38\text{ to }44\ \$/\text{MWh}
  \]

- **[Rec 5]**  
  with \(MAE=38.04\), \(\kappa=0.5\),
  \[
  q^{err}=0.951,\qquad c^{\mathrm{deg,eff}}\approx 29.51\ \$/\text{MWh}
  \]

---

# 12. Final Refined Strategy Description in Plain Language

The refined strategy still co-optimizes energy and FCAS bidding for every trading interval, but it no longer relies on a single deterministic spot-price forecast. Instead, it evaluates decisions across multiple spot-price scenarios, penalizes downside outcomes, keeps SOC away from hard physical edges, and gives end-of-day energy an explicit value. Because the current report says the spot forecast is invalid, the strategy immediately sets the energy-arbitrage objective weight to zero, so the optimizer stops chasing unreliable spread forecasts. FCAS revenue remains active, battery throughput is penalized more heavily when forecast quality is poor, and the model is re-solved on a rolling basis as updated information arrives.

If you want, I can next present this as a clean **“final model specification”** section only, with no commentary, suitable for direct inclusion in a report.
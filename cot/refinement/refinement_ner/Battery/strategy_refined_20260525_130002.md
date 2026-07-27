# Refined Strategy Logic for the BESS Dual-Market Bidding Model

Below is the refined strategy description that follows the recommendation report exactly, with each change traceable to its recommendation ID. I describe the **complete executable decision logic** in its refined form, while clearly marking which parts are **unchanged** and which parts are **modified**.

---

# 1. Refinement Scope and Strategy Mode

The recommendation report explicitly states that:

- **Rec 1** is the immediate production change: remove deterministic spot arbitrage from the day-ahead objective and operate in **FCAS-first / rule-based energy mode**.
- **Rec 2** should be implemented in parallel as forecast preprocessing groundwork for any future reintroduction of spot optimization.
- **Rec 3** is a medium-term **alternative production mode** to Rec 1, not to be run simultaneously with it.
- **Rec 4** is an additional enhancement layer that becomes operationally useful after either Rec 1 or Rec 3, and is especially valuable after Rec 3.

Therefore, the refined strategy is best expressed as a **two-mode complete strategy architecture**:

1. **Immediate production mode (active now): FCAS-first / rule-based energy mode**  
   - Implements **Rec 1**
   - Prepares **Rec 2** parameters but does not use them in the active objective because deterministic spot arbitrage is removed
   - May incorporate **Rec 4** terminal SOC protection and rolling re-optimization as an operational enhancement when deployed

2. **Future validated replacement mode (not simultaneous with mode 1): robust scenario/CVaR spot mode**  
   - Implements **Rec 3**
   - Depends on **Rec 2**
   - Can also incorporate **Rec 4**

This respects the report statement that **Rec 1 and Rec 3 are alternative production modes rather than permanent simultaneous strategies**.

---

# 2. Updated Symbol Definitions

## 2.1 Sets and indices

### Unchanged
All original sets and indices remain **unchanged**:

- Trading intervals: \(t \in \mathcal{T} = \{1,\dots,48\}\)
- FCAS services: \(f \in \mathcal{F} = \{0,\dots,9\}\)
- Raise FCAS set: \(\mathcal{F}^+\)
- Lower FCAS set: \(\mathcal{F}^-\)

### New for robust scenario mode only — [Rec 3]
Introduce a scenario set:

- \(\mathcal{S}\): set of spot-price scenarios, indexed by \(s\)
- Recommended starting size: \(|\mathcal{S}| = 5\)

This set is used only in the **future robust scenario/CVaR mode**.

---

## 2.2 Parameters

## Original parameters

### Unchanged
The following original parameters remain **unchanged** unless noted otherwise:

- \(\hat{\alpha}_{t,f}\): FCAS price forecast
- \(\bar{P}^d,\bar{P}^c\): maximum discharge/charge power
- \(\bar{E},\underline{E}\): SOC bounds
- \(\eta^d,\eta^c\): efficiencies
- \(E_0\): initial SOC
- \(c^{\mathrm{deg}}\): degradation cost
- \(\Delta t\), \(LF\), \(\bar{\lambda}\), \(\underline{\lambda}\), \(UEL_f\), \(LEL_f\), \(\tau_f\)

## Spot forecast input

### Modified preprocessing parameterization — [Rec 2]
The original raw spot forecast \(\hat{\rho}_t\) is retained as an input, but a corrected version is defined for any future use:

\[
\tilde{\rho}_t = \gamma \, (\hat{\rho}_t + b)
\]

where:

- \(b\): rolling spot forecast bias correction in \$/MWh  
  Recommended starting value:  
  \[
  b = 34.9
  \]
- \(\gamma\): shrinkage coefficient  
  Recommended starting value:  
  \[
  \gamma = 0.6
  \]

Optional clipping is also introduced exactly as recommended:

\[
\tilde{\rho}_t \in [Q_{05}, Q_{95}]
\]

where \(Q_{05}\) and \(Q_{95}\) are lower and upper empirical quantiles from recent realized spot prices.

### Causal logic — [Rec 2]
- **Why modified:** raw \(\hat{\rho}_t\) has strong negative bias (\(MBE=-34.90\)).
- **What changed:** define a bias-corrected and shrunk forecast \(\tilde{\rho}_t\).
- **Expected effect:** if spot arbitrage is later reintroduced, the marginal valuation of charge/discharge becomes less distorted.

### Important usage note
In the **active Rec 1 production mode**, deterministic spot arbitrage is removed from the objective, so \(\tilde{\rho}_t\) is **defined but not used in the active objective**. This is consistent with the roadmap: Rec 2 is groundwork for Rec 3.

---

## New rule-based operating parameters — [Rec 1]
Introduce the neutral SOC band required by the FCAS-first / rule-based energy strategy:

- \(E^{\mathrm{band}}_{\min}\): lower neutral SOC target
- \(E^{\mathrm{band}}_{\max}\): upper neutral SOC target

Recommended starting values:

\[
E^{\mathrm{band}}_{\min} = 20 \text{ MWh}, \qquad
E^{\mathrm{band}}_{\max} = 30 \text{ MWh}
\]

These parameters define the rule-based energy positioning band for a 50 MWh battery.

---

## New terminal-SOC protection parameters — [Rec 4]
Introduce:

- \(E^{\mathrm{target}}\): terminal SOC target  
  Recommended:
  \[
  E^{\mathrm{target}} = E_0
  \]
  or equivalently the midpoint \(0.5(\underline{E}+\bar{E})\) if adopted later; the report recommends \(E_0\) as the primary default.
- \(\kappa^{-}\): penalty for ending below target  
  Recommended:
  \[
  \kappa^- = 80 \text{ \$/MWh}
  \]
- \(\kappa^{+}\): penalty for ending above target  
  Recommended:
  \[
  \kappa^+ = 40 \text{ \$/MWh}
  \]

---

## New robust-risk parameters — [Rec 3]
For the robust scenario/CVaR mode only:

- \(\rho_{t,s}\): scenario spot price in interval \(t\), scenario \(s\)
- \(p_s\): probability weight of scenario \(s\), with
  \[
  p_s \ge 0,\qquad \sum_{s\in\mathcal{S}} p_s = 1
  \]
- \(\beta\): CVaR confidence level  
  Recommended:
  \[
  \beta = 0.90
  \]
- \(\lambda_{\mathrm{risk}}\): CVaR risk aversion coefficient  
  Recommended range:
  \[
  \lambda_{\mathrm{risk}} \in [0.2,0.4]
  \]

The report states these scenarios should be centered on the **bias-corrected forecast from Rec 2**.

---

# 3. Updated Decision Variables

## Original decision variables

### Unchanged
The following remain **unchanged** in both refined modes:

- \(P_t^d\): discharge power
- \(P_t^c\): charge power
- \(A_{t,f}\): FCAS offered quantity
- \(u_t\): charge/discharge mode binary
- \(E_t\): end-of-interval SOC

---

## New variables for terminal SOC protection — [Rec 4]
Introduce terminal slack variables:

- \(s^- \ge 0\): shortfall below terminal target
- \(s^+ \ge 0\): surplus above terminal target

These are used to soften the terminal SOC target.

---

## New variables for CVaR mode only — [Rec 3]
For the robust scenario/CVaR mode, introduce standard downside-risk auxiliary variables:

- \(\zeta\): VaR-like threshold variable
- \(\xi_s \ge 0\): excess loss variable for scenario \(s\)

These variables are used only in the **robust scenario mode**.

---

# 4. Refined Objective Function

# 4.1 Immediate production objective: FCAS-first / rule-based energy mode

## Before
Original objective:

\[
\max \Pi = \sum_{t=1}^{48}\left[
(P_t^d-P_t^c)\Delta t\,LF\,\hat{\rho}_t
+ \sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
\]

## After — [Rec 1]
Remove deterministic spot arbitrage from the day-ahead objective:

\[
\max \Pi^{\mathrm{FCAS}} =
\sum_{t=1}^{48}\left[
\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
\]

If terminal SOC protection is activated per Rec 4, the refined active objective becomes:

\[
\max \Pi^{\mathrm{FCAS\text{-}term}} =
\sum_{t=1}^{48}\left[
\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
- \kappa^- s^- - \kappa^+ s^+
\]

### Causal logic — [Rec 1]
- **Why modified:** the report classifies the spot forecast as **INVALID** and identifies it as the dominant source of realized losses.
- **What changed:** the term
  \[
  (P_t^d-P_t^c)\Delta t\,LF\,\hat{\rho}_t
  \]
  is removed from the day-ahead optimization objective.
- **Expected effect:** charge/discharge and SOC choices are no longer directly driven by an unusable spot forecast; this cuts the dominant forecast-to-decision error channel.

### Unchanged
- FCAS revenue term remains **unchanged**
- Degradation cost term remains **unchanged**

---

# 4.2 Future replacement objective: robust scenario/CVaR spot mode

This is the report’s medium-term replacement mode and should not run simultaneously with the Rec 1 production mode.

## After — [Rec 3], dependent on [Rec 2]
Define scenario profit:

\[
\Pi_s =
\sum_{t=1}^{48}
\left[
(P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
\right]
+
\sum_{t=1}^{48}\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
\sum_{t=1}^{48} c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\]

Let scenario loss be:

\[
L_s = -\Pi_s
\]

Then the robust objective is:

\[
\max \;
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
\]

If terminal SOC protection is also active under Rec 4:

\[
\max \;
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
- \kappa^- s^- - \kappa^+ s^+
\]

### Causal logic — [Rec 3]
- **Why modified:** the single-path spot objective is brittle under heavy tails and serial correlation.
- **What changed:** replace a deterministic point-forecast spot term with a scenario expectation penalized by downside tail risk.
- **Expected effect:** reduces overcommitment to one unreliable spot path and lowers tail regret.

### Dependency on Rec 2
Scenario centers should be based on the corrected forecast \(\tilde{\rho}_t\), not raw \(\hat{\rho}_t\).

---

# 5. Refined Constraint Set

# 5.1 Original physical and market constraints

The report does **not** recommend removing or altering the physical feasibility structure of the model. Therefore the following constraints remain **unchanged**:

## C1 — Charge/discharge mutual exclusivity
### Unchanged
\[
P^{d}_{t} \leq \bar{P}^{d} u_t,\qquad \forall t
\]
\[
P^{c}_{t} \leq \bar{P}^{c}(1-u_t),\qquad \forall t
\]

## C2 — Power bounds
### Unchanged
\[
0 \le P_t^d \le \bar{P}^d,\qquad \forall t
\]
\[
0 \le P_t^c \le \bar{P}^c,\qquad \forall t
\]

## C3 — Joint energy–FCAS power capacity
### Unchanged
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar{P}^d,\qquad \forall t
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar{P}^c,\qquad \forall t
\]

## C4 — FCAS enablement limits
### Unchanged
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall t,\ f\in\mathcal{F}^+
\]
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall t,\ f\in\mathcal{F}^-
\]
\[
A_{t,f}\ge 0,\qquad \forall t,\ f\in\mathcal{F}
\]

## C5 — State of charge dynamics
### Unchanged core dynamics
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t
\]

with \(E_0\) given.

## C6 — State of charge bounds
### Unchanged
\[
\underline{E} \le E_t \le \bar{E},\qquad \forall t
\]

---

# 5.2 New rule-based energy logic for the active FCAS-first mode

The recommendation report says that after removing spot arbitrage from the objective, energy dispatch should be governed by **external rule-based energy logic**, for example:
- maintain SOC in a neutral operating band
- allow discretionary energy dispatch only under fixed operational triggers, not \(\hat{\rho}_t\)

To make the strategy complete and executable, this rule-based layer is stated explicitly as follows.

## R1 — Neutral-band operating rule — [Rec 1]

For each interval \(t\), the energy dispatch instruction is determined by SOC position relative to the neutral band:

### If SOC is below the neutral band:
\[
E_{t-1} < E^{\mathrm{band}}_{\min}
\quad \Longrightarrow \quad
P_t^d = 0
\]
and charging is allowed subject to C1–C6.

Interpretation: when the battery is too empty, the strategy should not discretionary-discharge; it should preserve or rebuild SOC.

### If SOC is above the neutral band:
\[
E_{t-1} > E^{\mathrm{band}}_{\max}
\quad \Longrightarrow \quad
P_t^c = 0
\]
and discharging is allowed subject to C1–C6.

Interpretation: when the battery is too full, the strategy should not discretionary-charge; it should preserve or reduce SOC.

### If SOC is inside the neutral band:
\[
E^{\mathrm{band}}_{\min} \le E_{t-1} \le E^{\mathrm{band}}_{\max}
\]
then discretionary energy dispatch is permitted only under fixed operational triggers and **not** based on \(\hat{\rho}_t\).

Because the recommendation does not specify additional mathematical trigger conditions beyond “fixed operational triggers, not \(\hat{\rho}_t\),” the minimal exact implementation is:

- within the neutral band, energy dispatch remains feasible under C1–C6,
- but the optimizer has no spot arbitrage reward, so it will naturally avoid unnecessary cycling except where needed to support FCAS positioning and other rule-based operating requirements.

### Causal logic — [Rec 1]
- **Why modified:** once spot revenue is removed, energy movement should no longer be forecast-driven.
- **What changed:** SOC-neutral-band rules govern when charging or discharging is directionally allowed.
- **Expected effect:** the battery stays near a neutral FCAS-ready SOC region and avoids fragile spot bets.

---

# 5.3 New terminal SOC protection constraint

## C7 — Soft terminal SOC target — [Rec 4]

Add the end-of-horizon condition:

\[
E_T + s^- - s^+ = E^{\mathrm{target}}
\]

with

\[
s^- \ge 0,\qquad s^+ \ge 0
\]

### Causal logic — [Rec 4]
- **Why modified:** without terminal protection, early interval errors can leave SOC badly mispositioned late in the day.
- **What changed:** a soft terminal target is added using asymmetric penalty slacks.
- **Expected effect:** preserves intertemporal optionality and reduces late-day SOC boundary pressure.

### Unchanged
- C5 and C6 remain in place; C7 adds end-of-day discipline rather than replacing SOC dynamics or SOC bounds.

---

# 5.4 Additional CVaR constraints for robust scenario mode only

## C8 — Scenario loss excess constraints — [Rec 3]

For all \(s \in \mathcal{S}\):

\[
\xi_s \ge L_s - \zeta
\]

\[
\xi_s \ge 0
\]

where \(L_s = -\Pi_s\).

These constraints are required to represent the CVaR term in the robust objective.

### Causal logic — [Rec 3]
- **Why modified:** the original model lacks any downside-risk mechanism.
- **What changed:** introduce CVaR auxiliary constraints.
- **Expected effect:** the optimizer explicitly prices tail losses rather than ignoring them.

---

# 6. Complete Refined Decision Flow

# 6.1 Active immediate strategy: FCAS-first / rule-based energy mode

This is the recommended immediate production strategy.

## Step 1 — Inputs
Use:

- FCAS point forecasts \(\hat{\alpha}_{t,f}\)
- Original physical and market parameters
- Initial SOC \(E_0\)
- Neutral SOC band \([E^{\mathrm{band}}_{\min},E^{\mathrm{band}}_{\max}] = [20,30]\) MWh
- Optional terminal target \(E^{\mathrm{target}} = E_0\)

The raw spot forecast \(\hat{\rho}_t\) may still be received as data, but it is **not used in the active day-ahead objective**.

## Step 2 — Optimize FCAS-first schedule
Solve:

\[
\max
\sum_{t=1}^{48}\left[
\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
- \kappa^- s^- - \kappa^+ s^+
\]

subject to:

- C1–C6 unchanged
- R1 neutral-band operating rule
- C7 terminal SOC protection if activated

## Step 3 — Operational interpretation
- The battery prioritizes FCAS enablement.
- Energy charging/discharging is used only to maintain feasible SOC and satisfy the neutral-band operating rule.
- No deterministic day-ahead spot arbitrage bet is taken.

## Step 4 — Rolling re-optimization enhancement — [Rec 4]
Re-solve every 4–6 intervals, i.e. every 2–3 hours, using:
- updated actual SOC,
- refreshed forecasts,
- the same FCAS-first objective and terminal protection logic.

This rolling re-solve is an **operational layer**, not a change to the mathematical core.

---

# 6.2 Future validated strategy: robust scenario/CVaR spot mode

This is the medium-term replacement mode after validation.

## Step 1 — Forecast preprocessing — [Rec 2]
Construct corrected center forecast:

\[
\tilde{\rho}_t = \gamma(\hat{\rho}_t+b)
\]

optionally clipped to \([Q_{05},Q_{95}]\).

## Step 2 — Scenario generation — [Rec 3]
Generate scenarios \(\rho_{t,s}\) around \(\tilde{\rho}_t\), preserving heavy tails and serial dependence.

## Step 3 — Optimize robust joint spot+FCAS schedule
Solve:

\[
\max \;
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
- \kappa^- s^- - \kappa^+ s^+
\]

subject to:

- C1–C6 unchanged
- C7 terminal SOC protection if activated
- C8 CVaR constraints

where:

\[
\Pi_s =
\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
+ \sum_{t,f} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- \sum_t c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\]

## Step 4 — Rolling re-optimization — [Rec 4]
Re-solve every 2–3 hours with updated SOC and refreshed scenario set.

---

# 7. Comparative Summary: Before vs After

## 7.1 Objective function

### Before
\[
\max \Pi^E + \Pi^A - C^{\mathrm{deg}}
\]
with deterministic point-forecast spot arbitrage term:
\[
\Pi^E = \sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat{\rho}_t
\]

### After in active production mode — [Rec 1]
\[
\max \Pi^A - C^{\mathrm{deg}}
\]
optionally minus terminal SOC penalties under Rec 4.

### Difference
The deterministic spot arbitrage term is **removed**, while FCAS revenue and degradation cost are **unchanged**.

---

## 7.2 Spot forecast treatment

### Before
Raw \(\hat{\rho}_t\) used directly in the objective.

### After — [Rec 2]
Define corrected signal:
\[
\tilde{\rho}_t = \gamma(\hat{\rho}_t+b)
\]
with \(b=34.9\), \(\gamma=0.6\), optional clipping.

### Difference
Spot forecast preprocessing is added, but in the active Rec 1 mode the corrected forecast is only prepared for future use and not used in the objective.

---

## 7.3 Uncertainty handling

### Before
Single deterministic spot path only.

### After in future robust mode — [Rec 3]
Replace point-forecast spot arbitrage with:
\[
\max \mathbb{E}[\Pi_s] - \lambda_{\mathrm{risk}} CVaR_\beta(\text{loss})
\]

### Difference
The model becomes scenario-based and downside-risk aware.

---

## 7.4 SOC horizon protection

### Before
Only pathwise SOC dynamics and bounds:
- C5
- C6

No terminal protection and no recourse.

### After — [Rec 4]
Add:
\[
E_T + s^- - s^+ = E^{\mathrm{target}}
\]
and penalize \(s^-,s^+\) in the objective, plus rolling re-optimization every 2–3 hours.

### Difference
The refined strategy adds explicit end-of-day SOC discipline and operational recourse.

---

## 7.5 Physical feasibility constraints

### Before
C1–C6

### After
C1–C6 remain **unchanged**

### Difference
No physical dispatch feasibility constraints are removed or structurally rewritten, except for the addition of terminal protection and risk constraints where recommended.

---

# 8. Final Complete Refined Model Statement

## Active immediate production model: FCAS-first / rule-based energy strategy
Supported by **Rec 1** and optionally **Rec 4**, with **Rec 2** prepared in parallel.

\[
\max
\sum_{t=1}^{48}\left[
\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
- \kappa^- s^- - \kappa^+ s^+
\]

subject to:

- **C1–C6 unchanged**
- **R1 neutral-band operating rule** using
  \[
  E^{\mathrm{band}}_{\min}=20,\quad E^{\mathrm{band}}_{\max}=30
  \]
- **C7 soft terminal SOC target**
  \[
  E_T + s^- - s^+ = E^{\mathrm{target}}
  \]
  with \(E^{\mathrm{target}}=E_0\), \(s^-,s^+\ge 0\)

Operationally, re-solve every 2–3 hours using updated actual SOC.

---

## Future validated replacement model: robust scenario/CVaR joint spot+FCAS strategy
Supported by **Rec 2 + Rec 3**, and optionally **Rec 4**.

Preprocess spot forecast:
\[
\tilde{\rho}_t = \gamma(\hat{\rho}_t+b),\qquad b=34.9,\ \gamma=0.6
\]

Generate scenarios \(\rho_{t,s}\) around \(\tilde{\rho}_t\). Then solve:

\[
\max \;
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
- \kappa^- s^- - \kappa^+ s^+
\]

with

\[
\Pi_s =
\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
+ \sum_{t,f} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- \sum_t c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\]

subject to:

- **C1–C6 unchanged**
- **C7 terminal SOC protection**
- **C8 CVaR auxiliary constraints**
  \[
  \xi_s \ge -\Pi_s - \zeta,\qquad \xi_s \ge 0,\quad \forall s
  \]

with recommended parameters:
\[
|\mathcal{S}|=5,\quad \beta=0.90,\quad \lambda_{\mathrm{risk}}\in[0.2,0.4]
\]

---

If you want, I can next rewrite this into a **formal “Section 1–3 optimization model” format** matching the style of your original document exactly, including a clean updated notation table and numbered constraints C1–C8.
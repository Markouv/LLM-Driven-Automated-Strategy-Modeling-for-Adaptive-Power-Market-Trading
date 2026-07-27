# Refined BESS Dual-Market Bidding Optimisation Strategy  
## Based strictly on Recommendations R1, R2, R3, R4, R5

Below is the **complete refined optimization logic** of the current strategy, with each modification explicitly traced to its recommendation ID.  
Per the **Minimal Modification Principle**, any part not changed by the recommendations is marked **unchanged**.

---

# 1. Overall refinement logic

The original strategy remains a **D-2 daily fixed-quantity optimization model** for a BESS participating in the **spot energy market and 10 FCAS services**. Its physical structure, time resolution, and co-optimization framework remain **unchanged** unless explicitly modified below.

The refined strategy introduces five recommendation-driven changes:

- **[R1]** Add a **reliability gate** on the spot arbitrage objective term, so spot arbitrage can be partially weighted or fully shut off on low-reliability days.
- **[R5]** Preprocess the spot-price input via **bias correction and tail clipping** before it enters the objective.
- **[R2]** Replace physical SOC bounds in the optimization with an **internal operating SOC band**, and add an **early-interval reserve floor**.
- **[R3]** Replace single-path deterministic spot-price optimization with a **scenario-based robust energy objective**.
- **[R4]** Add explicit **FCAS SOC reservation variables and constraints** so FCAS offers consume a dedicated SOC buffer.

These five changes are complementary and are applied on top of the existing MILP structure.

---

# 2. Sets and indices

## Unchanged

The following sets and indices remain **unchanged**:

- Trading intervals:
\[
\mathcal{T}=\{1,\dots,48\}
\]
- FCAS service set:
\[
\mathcal{F}=\{0,\dots,9\}
\]
- Raise FCAS:
\[
\mathcal{F}^+=\{0,2,4,6,8\}
\]
- Lower FCAS:
\[
\mathcal{F}^-=\{1,3,5,7,9\}
\]

## New set introduced by [R3]

To support scenario-based robust optimization:

\[
\mathcal{S}=\{1,\dots,S\}
\]

where \(s \in \mathcal{S}\) indexes spot-price scenarios.

---

# 3. Parameters

## 3.1 Unchanged parameters

The following parameters remain **unchanged**:

- \(\bar P^d, \bar P^c\): maximum discharge and charge power
- \(\bar E, \underline E\): physical maximum and minimum SOC
- \(\eta^d, \eta^c\): discharge and charge efficiency
- \(E_0\): initial SOC
- \(c^{\mathrm{deg}}\): degradation cost
- \(\Delta t\): interval duration
- \(LF\): loss factor
- \(\bar\lambda, \underline\lambda\): market cap/floor
- \(UEL_f, LEL_f\): FCAS enablement limits
- \(\tau_f\): FCAS response time
- \(\hat\alpha_{t,f}\): FCAS price forecast

---

## 3.2 Modified and new spot-price input parameters

### [R5] Bias-corrected and clipped point forecast

The original raw spot price forecast \(\hat\rho_t\) is no longer used directly.  
Instead define the **processed spot-price point forecast**:

\[
\tilde\rho_t = \mathrm{clip}(\hat\rho_t - b_t,\; q^{\rho}_{low},\; q^{\rho}_{high})
\]

where:

- \(b_t\): bias correction term  
- \(q^{\rho}_{low}\): lower clipping threshold
- \(q^{\rho}_{high}\): upper clipping threshold

Initial implementation per recommendation [R5]:

\[
b_t = b = -7.39 \quad \forall t
\]
\[
q^{\rho}_{low}=-34.91,\qquad q^{\rho}_{high}=29.63
\]

and

\[
\mathrm{clip}(x,a,b)=\min\{\max(x,a),b\}
\]

**Causal logic [R5]:** the report identifies systematic forecast bias and heavy tails in \(P_E\_hat\). Bias correction reduces persistent misvaluation of arbitrage spreads; clipping limits the leverage of extreme forecast errors.

---

### [R1] Energy objective reliability weights

Introduce interval-specific spot-arbitrage reliability weights:

\[
w_t^E \in [0,1],\qquad \forall t\in\mathcal T
\]

Interpretation:

- \(w_t^E=0\): spot arbitrage term is removed in interval \(t\)
- \(0<w_t^E<1\): spot arbitrage term is down-weighted
- \(w_t^E=1\): full spot arbitrage weight retained

For low-reliability days, recommendation [R1] explicitly allows:

\[
w_t^E = 0,\qquad \forall t
\]

**Causal logic [R1]:** because the report classifies the spot forecast as **invalid**, the strategy should not always give full weight to the energy arbitrage signal.

---

## 3.3 New scenario parameters for robust spot optimization [R3]

To replace deterministic spot optimization, introduce scenario-based processed spot prices:

\[
\tilde\rho_{t,s},\qquad \forall t\in\mathcal T,\ s\in\mathcal S
\]

These scenario prices should be constructed from the **bias-corrected framework** of [R5], consistent with the dependency note in the report.

Also introduce scenario probabilities:

\[
\pi_s \ge 0,\qquad \sum_{s\in\mathcal S}\pi_s=1
\]

and a robust objective weight:

\[
\beta \in [0,1]
\]

with recommended initial value:

\[
\beta = 0.3
\]

**Causal logic [R3]:** the report shows heavy-tailed and serially correlated spot-price error, so a single deterministic path is structurally fragile. Scenario-based optimization reduces dependence on one forecast realization.

---

## 3.4 New SOC operating-band parameters [R2]

Introduce internal SOC margins:

\[
m^{low} \ge 0,\qquad m^{high} \ge 0
\]

with recommended initial values:

\[
m^{low}=5.0\ \text{MWh},\qquad m^{high}=5.0\ \text{MWh}
\]

Define the internal operating SOC bounds:

\[
\underline E^{op}=\underline E + m^{low}
\]
\[
\bar E^{op}=\bar E - m^{high}
\]

Introduce early-interval reserve-band parameters:

- \(H^{init}\): number of initial intervals under reserve protection  
- \(E^{reserve}_{init}\): minimum required SOC during those intervals

Recommended initial values:

\[
H^{init}=4,\qquad E^{reserve}_{init}=15.0\ \text{MWh}
\]

**Causal logic [R2]:** interval-0 SOC decisions were too sensitive to forecast error. An internal SOC buffer and early reserve floor reduce binding flips at the start of the day.

---

## 3.5 New FCAS SOC reservation parameters [R4]

Introduce FCAS SOC reservation coefficients:

\[
\gamma_f^{raise} \ge 0,\qquad \forall f\in\mathcal F^+
\]
\[
\gamma_f^{lower} \ge 0,\qquad \forall f\in\mathcal F^-
\]

These convert FCAS enablement into explicit SOC reserve requirements.

**Interpretation:**

- \(\gamma_f^{raise}\): MWh of upward SOC reserve required per MW of raise FCAS enablement
- \(\gamma_f^{lower}\): MWh of downward SOC headroom reserve required per MW of lower FCAS enablement

**Causal logic [R4]:** the original model only debited raise FCAS energy in the SOC dynamics, but did not impose explicit robust SOC reservations for FCAS deliverability.

---

# 4. Decision variables

## 4.1 Unchanged decision variables

The following variables remain **unchanged**:

- \(P_t^d\): discharge power
- \(P_t^c\): charge power
- \(A_{t,f}\): FCAS enablement quantity
- \(u_t\): charge/discharge mode binary
- \(E_t\): end-of-interval SOC

Domains remain unchanged except that \(E_t\) now uses revised operating-band constraints rather than the original direct physical bounds.

---

## 4.2 New decision variables introduced by [R3] and [R4]

### [R4] FCAS reserve-buffer variables

\[
R_t^{raise} \ge 0,\qquad \forall t\in\mathcal T
\]
\[
R_t^{lower} \ge 0,\qquad \forall t\in\mathcal T
\]

where:

- \(R_t^{raise}\): explicit SOC reserve above the lower operating bound needed to support raise FCAS
- \(R_t^{lower}\): explicit SOC headroom below the upper operating bound needed to support lower FCAS

### [R3] Scenario profit auxiliary variable

To express the robust objective compactly, define scenario-wise total profit:

\[
\Pi_s,\qquad \forall s\in\mathcal S
\]

and a worst-case profit floor variable:

\[
\Pi^{wc}
\]

with constraints ensuring

\[
\Pi^{wc} \le \Pi_s,\qquad \forall s\in\mathcal S
\]

So \(\Pi^{wc}\) represents the minimum scenario profit in the optimization.

---

# 5. Auxiliary expressions

## 5.1 Unchanged auxiliary expression

Adjusted gross energy remains **unchanged**:

\[
AGE_t = (P_t^d - P_t^c)\Delta t
\]

---

## 5.2 Scenario-wise energy revenue [R1, R3, R5]

For each scenario \(s\), define energy-market revenue:

\[
\Pi_s^E = \sum_{t\in\mathcal T} w_t^E (P_t^d - P_t^c)\Delta t \, LF \, \tilde\rho_{t,s}
\]

This combines:

- **[R5]** processed price input \(\tilde\rho_{t,s}\),
- **[R1]** reliability gate \(w_t^E\),
- **[R3]** scenario structure \(s\in\mathcal S\).

If the day is classified as low reliability under [R1], then typically:

\[
w_t^E=0\quad \forall t
\Rightarrow \Pi_s^E=0\quad \forall s
\]

---

## 5.3 FCAS revenue — unchanged

FCAS revenue remains deterministic and unchanged in form:

\[
\Pi^A = \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
\]

---

## 5.4 Degradation cost — unchanged

Degradation cost remains unchanged:

\[
C^{deg} = c^{deg}\sum_{t\in\mathcal T}(P_t^d + P_t^c)\Delta t
\]

---

## 5.5 Scenario total profit [R3]

For each scenario:

\[
\Pi_s = \Pi_s^E + \Pi^A - C^{deg},\qquad \forall s\in\mathcal S
\]

Note that FCAS revenue and degradation cost are here-and-now terms and therefore common across scenarios, while spot energy revenue varies by scenario through \(\tilde\rho_{t,s}\).

---

# 6. Objective function

## 6.1 Original objective — for comparison

Originally:

\[
\max \sum_{t\in\mathcal T}\left[(P_t^d-P_t^c)\Delta t LF \hat\rho_t + \sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t - c^{deg}(P_t^d+P_t^c)\Delta t\right]
\]

This was a **single-scenario deterministic objective** using raw spot-price forecast \(\hat\rho_t\) with full weight.

---

## 6.2 Refined objective [R1, R3, R5]

The refined objective is:

\[
\max \ (1-\beta)\sum_{s\in\mathcal S}\pi_s \Pi_s + \beta \Pi^{wc}
\]

subject to

\[
\Pi^{wc}\le \Pi_s,\qquad \forall s\in\mathcal S
\]

Expanding \(\Pi_s\):

\[
\max \ (1-\beta)\sum_{s\in\mathcal S}\pi_s
\left[
\sum_{t\in\mathcal T} w_t^E (P_t^d-P_t^c)\Delta t LF \tilde\rho_{t,s}
+ \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
- c^{deg}\sum_{t\in\mathcal T}(P_t^d+P_t^c)\Delta t
\right]
+ \beta \Pi^{wc}
\]

with

\[
\Pi^{wc}\le
\sum_{t\in\mathcal T} w_t^E (P_t^d-P_t^c)\Delta t LF \tilde\rho_{t,s}
+ \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
- c^{deg}\sum_{t\in\mathcal T}(P_t^d+P_t^c)\Delta t,
\quad \forall s\in\mathcal S
\]

### Interpretation of the refined objective

- **[R5]** The raw spot-price forecast is replaced by a **bias-corrected, clipped** price input.
- **[R1]** The spot arbitrage term is **conditionally weighted** by \(w_t^E\), allowing partial or zero energy participation on low-reliability days.
- **[R3]** The model no longer optimizes against one single forecast path; instead it balances:
  - expected profit across scenarios, and
  - downside protection through worst-case profit.

### Special cases

- If spot-price reliability is low:
\[
w_t^E=0\quad \forall t
\]
then the objective reduces to maximizing FCAS revenue net of degradation, subject to all constraints.

- If only one scenario is used and \(\beta=0\), the formulation collapses back to a deterministic form, but still with [R1] and [R5] preprocessing.

---

# 7. Constraints

---

## C1 — Charge/discharge mutual exclusivity

### Unchanged

\[
P_t^d \le \bar P^d u_t,\qquad \forall t\in\mathcal T
\]

\[
P_t^c \le \bar P^c (1-u_t),\qquad \forall t\in\mathcal T
\]

---

## C2 — Power bounds

### Unchanged

\[
0 \le P_t^d \le \bar P^d,\qquad \forall t\in\mathcal T
\]

\[
0 \le P_t^c \le \bar P^c,\qquad \forall t\in\mathcal T
\]

---

## C3 — Joint energy–FCAS power capacity constraint

### Unchanged

Raise services share discharge headroom:

\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d,\qquad \forall t\in\mathcal T
\]

Lower services share charge headroom:

\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c,\qquad \forall t\in\mathcal T
\]

---

## C4 — FCAS enablement limits

### Unchanged

For raise FCAS:

\[
A_{t,f}\le UEL_f - P_t^d,\qquad \forall t\in\mathcal T,\ \forall f\in\mathcal F^+
\]

For lower FCAS:

\[
A_{t,f}\le P_t^c - LEL_f,\qquad \forall t\in\mathcal T,\ \forall f\in\mathcal F^-
\]

\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal T,\ \forall f\in\mathcal F
\]

---

## C5 — State of charge dynamics

### Unchanged in form

The SOC transition equation itself remains **unchanged**:

\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal T
\]

with given \(E_0\).

### Explanation

Per [R4], the report does **not** recommend deleting the existing raise-FCAS energy debit term; it recommends **adding** explicit reserve-buffer constraints. Therefore this SOC dynamics equation is retained.

---

## C6 — SOC operating-band bounds

### Modified by [R2]

### Before
\[
\underline E \le E_t \le \bar E
\]

### After
\[
\underline E^{op} \le E_t \le \bar E^{op},\qquad \forall t\in\mathcal T
\]

where

\[
\underline E^{op}=\underline E + m^{low}
\]
\[
\bar E^{op}=\bar E - m^{high}
\]

### Causal logic [R2]

The model no longer optimizes directly at the physical SOC boundaries.  
Instead, it operates within an internal band to absorb forecast error and reduce interval-0 sensitivity.

---

## C7 — Early-interval SOC reserve band

### New constraint from [R2]

For the first \(H^{init}\) intervals:

\[
E_t \ge E^{reserve}_{init},\qquad t=1,\dots,H^{init}
\]

### Causal logic [R2]

This directly protects interval-0 and early-interval decisions from being pushed too low by unreliable spot arbitrage signals, stabilizing the starting SOC trajectory.

---

## C8 — FCAS raise reserve-buffer linkage

### New constraint from [R4]

\[
R_t^{raise} \ge \sum_{f\in\mathcal F^+}\gamma_f^{raise} A_{t,f},
\qquad \forall t\in\mathcal T
\]

This defines the explicit SOC reserve required to support raise FCAS.

---

## C9 — FCAS lower reserve-buffer linkage

### New constraint from [R4]

\[
R_t^{lower} \ge \sum_{f\in\mathcal F^-}\gamma_f^{lower} A_{t,f},
\qquad \forall t\in\mathcal T
\]

This defines the explicit SOC headroom reservation required to support lower FCAS.

---

## C10 — SOC feasibility with FCAS reserve buffers

### New constraint from [R4]

\[
\underline E^{op} + R_t^{raise} \le E_t \le \bar E^{op} - R_t^{lower},
\qquad \forall t\in\mathcal T
\]

### Interpretation

- If raise FCAS is offered, SOC must sit sufficiently above the lower operating bound.
- If lower FCAS is offered, SOC must sit sufficiently below the upper operating bound.

### Causal logic [R4]

This converts implicit FCAS deliverability into an explicit robust SOC reservation mechanism, which was missing in the original formulation.

---

## C11 — Scenario worst-case profit constraints

### New constraint from [R3]

For every scenario \(s\in\mathcal S\):

\[
\Pi^{wc}\le \Pi_s
\]

or expanded:

\[
\Pi^{wc}\le
\sum_{t\in\mathcal T} w_t^E (P_t^d-P_t^c)\Delta t LF \tilde\rho_{t,s}
+ \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
- c^{deg}\sum_{t\in\mathcal T}(P_t^d+P_t^c)\Delta t
,\qquad \forall s\in\mathcal S
\]

These constraints are required for the robust objective.

---

# 8. Complete refined optimization model

The refined strategy is:

\[
\max \ (1-\beta)\sum_{s\in\mathcal S}\pi_s \Pi_s + \beta \Pi^{wc}
\]

subject to, for all \(t\in\mathcal T\), \(f\in\mathcal F\), \(s\in\mathcal S\):

### Profit definitions
\[
\Pi_s =
\sum_{t\in\mathcal T} w_t^E (P_t^d-P_t^c)\Delta t LF \tilde\rho_{t,s}
+ \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
- c^{deg}\sum_{t\in\mathcal T}(P_t^d+P_t^c)\Delta t
\]

\[
\Pi^{wc}\le \Pi_s,\qquad \forall s\in\mathcal S
\]

### Physical and market constraints
\[
P_t^d \le \bar P^d u_t
\]
\[
P_t^c \le \bar P^c(1-u_t)
\]
\[
0\le P_t^d\le \bar P^d
\]
\[
0\le P_t^c\le \bar P^c
\]
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]
\[
A_{t,f}\le UEL_f-P_t^d,\qquad \forall f\in\mathcal F^+
\]
\[
A_{t,f}\le P_t^c-LEL_f,\qquad \forall f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0,\qquad \forall f\in\mathcal F
\]

### SOC dynamics
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### Internal SOC operating-band constraints [R2]
\[
\underline E^{op} \le E_t \le \bar E^{op}
\]

### Early reserve band [R2]
\[
E_t \ge E^{reserve}_{init},\qquad t=1,\dots,H^{init}
\]

### FCAS reserve buffers [R4]
\[
R_t^{raise} \ge \sum_{f\in\mathcal F^+}\gamma_f^{raise}A_{t,f}
\]
\[
R_t^{lower} \ge \sum_{f\in\mathcal F^-}\gamma_f^{lower}A_{t,f}
\]
\[
\underline E^{op}+R_t^{raise}\le E_t \le \bar E^{op}-R_t^{lower}
\]

### Variable domains
\[
u_t\in\{0,1\}
\]
\[
R_t^{raise}\ge 0,\qquad R_t^{lower}\ge 0
\]
\[
E_t \text{ continuous}
\]

with initial condition \(E_0\) given.

---

# 9. Comparative explanation: before vs after

## 9.1 Spot-price input treatment

### Before
The raw point forecast \(\hat\rho_t\) entered the objective directly.

### After
Per **[R5]**, it is first transformed into a processed value:

\[
\tilde\rho_t=\mathrm{clip}(\hat\rho_t-b_t, q_{low}^{\rho}, q_{high}^{\rho})
\]

and per **[R3]**, this is generalized to scenario prices \(\tilde\rho_{t,s}\).

### Effect
This reduces systematic bias and dampens the impact of extreme price forecast errors.

---

## 9.2 Spot arbitrage objective weight

### Before
The energy term always had full weight 1.

### After
Per **[R1]**, each interval receives a reliability weight \(w_t^E\in[0,1]\), with:

\[
w_t^E=0
\]

on low-reliability days if required.

### Effect
This prevents the optimizer from overreacting to an invalid energy arbitrage signal.

---

## 9.3 Deterministic vs robust spot optimization

### Before
One deterministic spot path \(\hat\rho_t\) drove the energy schedule.

### After
Per **[R3]**, spot revenue is evaluated over scenarios \(s\in\mathcal S\), and the objective becomes:

\[
\max (1-\beta)\mathbb E[\Pi_s] + \beta \min_s \Pi_s
\]

implemented through \(\Pi^{wc}\).

### Effect
This reduces active-set fragility under heavy-tailed and serially correlated price uncertainty.

---

## 9.4 SOC limits

### Before
The optimizer used physical SOC bounds:

\[
\underline E \le E_t \le \bar E
\]

### After
Per **[R2]**, it uses internal operating bounds:

\[
\underline E^{op}=\underline E+m^{low},\qquad \bar E^{op}=\bar E-m^{high}
\]

so that

\[
\underline E^{op}\le E_t\le \bar E^{op}
\]

and additionally

\[
E_t\ge E^{reserve}_{init},\quad t=1,\dots,H^{init}
\]

### Effect
This buffers interval-0 and early-day SOC decisions against forecast error.

---

## 9.5 FCAS deliverability treatment

### Before
FCAS affected SOC only through the raise-service energy debit in the SOC dynamics.

### After
Per **[R4]**, that original logic is **unchanged**, but explicit reserve-buffer variables are added:

\[
R_t^{raise},\ R_t^{lower}
\]

with

\[
R_t^{raise} \ge \sum_{f\in\mathcal F^+}\gamma_f^{raise}A_{t,f}
\]
\[
R_t^{lower} \ge \sum_{f\in\mathcal F^-}\gamma_f^{lower}A_{t,f}
\]
\[
\underline E^{op}+R_t^{raise}\le E_t\le \bar E^{op}-R_t^{lower}
\]

### Effect
FCAS offers now require explicit SOC support, improving robust deliverability.

---

# 10. Decision flow of the refined strategy

The full daily decision logic is now:

1. **Input raw forecasts**:
   - spot price forecast \(\hat\rho_t\),
   - FCAS price forecast \(\hat\alpha_{t,f}\).

2. **Preprocess spot-price input [R5]**:
   - apply bias correction \(b_t\),
   - apply tail clipping to obtain \(\tilde\rho_t\),
   - generate scenario prices \(\tilde\rho_{t,s}\) for robust optimization [R3].

3. **Set reliability gate [R1]**:
   - determine \(w_t^E\),
   - on low-reliability days, set \(w_t^E=0\) for all \(t\).

4. **Set internal SOC policy [R2]**:
   - compute \(\underline E^{op}\) and \(\bar E^{op}\),
   - impose early reserve floor \(E^{reserve}_{init}\) for \(t=1,\dots,H^{init}\).

5. **Set FCAS reservation policy [R4]**:
   - choose \(\gamma_f^{raise}\) and \(\gamma_f^{lower}\),
   - require explicit SOC reserve variables \(R_t^{raise}, R_t^{lower}\).

6. **Solve the refined MILP**:
   - choose \(P_t^d, P_t^c, A_{t,f}, u_t, E_t, R_t^{raise}, R_t^{lower}\),
   - maximize robust scenario-weighted total profit.

7. **Submit fixed D-2 daily bids/quantities**:
   - same daily fixed-quantity submission structure as before.

---

# 11. Traceability summary

| Change | Recommendation ID | What changed |
|---|---|---|
| Spot arbitrage term weighted by \(w_t^E\) | **R1** | Energy objective can be partially or fully shut off on low-reliability days |
| Raw \(\hat\rho_t\) replaced by bias-corrected, clipped \(\tilde\rho_t\) | **R5** | Input calibration before optimization |
| Single-path objective replaced by scenario-based robust objective | **R3** | Expected + worst-case spot-profit optimization |
| Physical SOC bounds replaced by internal operating band | **R2** | Internal SOC margins added |
| Early-interval SOC floor added | **R2** | Interval-0 / early-period reserve protection |
| FCAS reserve variables \(R_t^{raise},R_t^{lower}\) added | **R4** | Explicit SOC buffering for FCAS deliverability |
| SOC-reserve linkage to FCAS enablement added | **R4** | FCAS offers now consume reserved SOC space |

---

If you want, I can next convert this into a **clean “final model specification” format** with only the final equations and no explanatory prose.
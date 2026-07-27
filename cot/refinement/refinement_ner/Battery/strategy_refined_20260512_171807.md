# Refined BESS Dual-Market Bidding Strategy Logic

Below is the **refined complete strategy logic** obtained by applying the improvement recommendations.  
I follow the report’s recommendations exactly, mark each change with its **source recommendation ID**, and explicitly state which parts are **unchanged**.

---

# 1. Refinement scope and implementation structure

Because the recommendation report contains both:
- a **forecast-quality gate / fallback requirement** when the energy forecast is **INVALID** (**Rec 1**, **Rec 5**), and
- a **scenario-based robust optimization upgrade** for energy arbitrage (**Rec 3**),

the refined strategy is a **two-mode complete decision logic**:

## Mode A — Invalid energy forecast: FCAS-first fallback optimization
Used when the energy-price forecast grade is **INVALID**.  
In this mode:
- the deterministic spot-arbitrage term is **removed by setting its weight to zero** (**Rec 1**),
- the strategy still optimizes FCAS offers and battery feasibility,
- SOC safety buffers are added (**Rec 2**),
- lower-side derating is added (**Rec 4**),
- and if the strategy is operated in rolling form, the invalid-grade branch uses a **fallback rule-based control overlay** (**Rec 5**).

## Mode B — Non-invalid energy forecast: robust scenario-based optimization
Used when the energy-price forecast grade is **not INVALID**.  
In this mode:
- the original deterministic single-price-path energy term is replaced by a **scenario-based robust objective** (**Rec 3**),
- the energy term is still weighted by a partial trust factor \( \bar w_E \in (0,1) \) and uses a bias-corrected price input as specified in **Rec 1**,
- SOC safety buffers remain active (**Rec 2**),
- lower-side derating remains active (**Rec 4**).

## Decision architecture
The recommendation report also requires replacing the fixed all-day one-shot architecture with **rolling optimization or fallback rule-based control** (**Rec 5**). Therefore, the complete refined strategy is:

1. At each decision epoch \(k\), observe realized SOC \(E^{\mathrm{real}}_{k-1}\).
2. Assess energy forecast quality.
3. If forecast grade is **INVALID**, use the **fallback branch**:
   - optimization is FCAS-first with energy objective gated off (**Rec 1**),
   - and operational dispatch follows the fallback posture described in Section 6 (**Rec 5**).
4. Otherwise, solve the **robust scenario-based optimization** over the remaining horizon (**Rec 3**, **Rec 5**).
5. Implement only the current-interval decision, then roll forward with updated state (**Rec 5**).

This preserves the original optimization-based structure, but adds the required forecast-quality gate, robustness, and recourse.

---

# 2. Updated notation and definitions

---

## 2.1 Sets and indices

The original sets remain, and one new set is added.

### Unchanged
- \( \mathcal{T} = \{1,\dots,48\} \): 30-minute intervals in a day
- \( \mathcal{F} = \{0,\dots,9\} \): FCAS service set
- \( \mathcal{F}^+ \subset \mathcal{F} \): raise services
- \( \mathcal{F}^- \subset \mathcal{F} \): lower services

### New
- \( \mathcal{S} \): set of energy-price scenarios, indexed by \(s\) (**Rec 3**)

If rolling optimization is used, then at decision epoch \(k\) the optimization horizon is the remaining set:
\[
\mathcal{T}_k = \{k,k+1,\dots,48\}
\]
(**Rec 5**)

---

## 2.2 Known parameters

### 2.2.1 Original parameters unchanged unless noted
The following remain **unchanged**:
- \( \hat{\alpha}_{t,f} \): FCAS price forecast
- \( \bar P^d, \bar P^c, \bar E, \underline E, \eta^d, \eta^c, c^{\mathrm{deg}}, LF, \Delta t, UEL_f, LEL_f, \tau_f \)

### 2.2.2 Energy forecast quality and gating parameters
**Added from Rec 1**
- \(G_E\): energy forecast quality grade; in particular \(G_E = \mathrm{INVALID}\) triggers energy-term removal
- \(\bar w_E \in (0,1)\): base weight on the energy arbitrage term when forecast is usable; recommended initial value \(0.25\)
- \(w_E\): effective energy-term weight
\[
w_E =
\begin{cases}
0, & \text{if } G_E=\mathrm{INVALID} \\
\bar w_E, & \text{otherwise}
\end{cases}
\]
- \(\rho^{\mathrm{bias}}\): additive bias correction for the energy-price forecast; recommended initial value \(+34.9\) \$/MWh
- \(\tilde \rho_t\): bias-corrected point forecast
\[
\tilde \rho_t = \hat \rho_t + \rho^{\mathrm{bias}}
\]

### 2.2.3 Scenario-based robust optimization parameters
**Added from Rec 3**
- \(\rho_{t,s}\): energy price in scenario \(s\) at interval \(t\)
- \(p_s\): probability of scenario \(s\), satisfying
\[
p_s \ge 0,\qquad \sum_{s\in\mathcal S} p_s = 1
\]
- \(\lambda_{\mathrm{risk}}\): downside-risk penalty weight; recommended initial value \(0.2\)
- \(\beta = 90\%\): CVaR confidence level from the recommendation

### 2.2.4 SOC safety-margin parameters
**Added from Rec 2**
- \(m^{\mathrm{low}}_t\): lower SOC safety margin
- \(m^{\mathrm{high}}_t\): upper SOC safety margin

with
\[
m^{\mathrm{low}}_t =
\begin{cases}
5, & t=1,\dots,6\\
2.5, & t=7,\dots,48
\end{cases}
\qquad
m^{\mathrm{high}}_t =
\begin{cases}
5, & t=1,\dots,6\\
2.5, & t=7,\dots,48
\end{cases}
\]
in MWh.

### 2.2.5 Lower-side derating parameters
**Added from Rec 4**
- \(\delta^{\mathrm{low}} = 5\) MW: lower-side headroom margin
- \(\kappa^{\mathrm{low}} = 0.85\): lower-side enablement derating factor

### 2.2.6 Rolling/fallback control parameters
**Added from Rec 5**
- \(\theta^{\mathrm{chg}} = -20\) \$/MWh: charging threshold in fallback control
- \(\theta^{\mathrm{dis}} = 80\) \$/MWh: discharging threshold in fallback control
- \(s^{\mathrm{tar}}_{\mathrm{low}} = 0.35\): lower SOC target fraction
- \(s^{\mathrm{tar}}_{\mathrm{high}} = 0.65\): upper SOC target fraction

Equivalent target-band energies:
\[
E^{\mathrm{tar}}_{\mathrm{low}} = s^{\mathrm{tar}}_{\mathrm{low}} \bar E,\qquad
E^{\mathrm{tar}}_{\mathrm{high}} = s^{\mathrm{tar}}_{\mathrm{high}} \bar E
\]

---

## 2.3 Decision variables

### 2.3.1 Core dispatch variables
These remain **unchanged**:
- \(P^d_t \in [0,\bar P^d]\): discharge power
- \(P^c_t \in [0,\bar P^c]\): charge power
- \(A_{t,f} \ge 0\): FCAS offered quantity
- \(u_t \in \{0,1\}\): discharge/charge mode
- \(E_t\): end-of-interval SOC

### 2.3.2 New risk variables for robust optimization
**Added from Rec 3**, only used in Mode B:
- \(\Pi_s\): profit in scenario \(s\)
- \(\zeta\): CVaR auxiliary threshold variable
- \(\xi_s \ge 0\): excess-loss auxiliary variable for scenario \(s\)

These satisfy the usual CVaR representation on downside profit risk.

---

# 3. Updated objective function

The original objective is **not deleted wholesale**; instead, it is modified exactly as recommended:
- energy arbitrage is **gated** by forecast quality (**Rec 1**),
- deterministic single-path energy valuation is replaced by **scenario-based robust valuation** when the forecast is usable (**Rec 3**),
- FCAS revenue term is **unchanged**,
- degradation cost term is **unchanged**.

---

## 3.1 Common unchanged terms

### FCAS revenue — unchanged
\[
\Pi^A = \sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat{\alpha}_{t,f}\Delta t
\]

### Degradation cost — unchanged
\[
C^{\mathrm{deg}} = c^{\mathrm{deg}}\sum_{t\in\mathcal T}(P^d_t+P^c_t)\Delta t
\]

These two terms remain exactly in the same forecast-input form as before.

---

## 3.2 Mode A objective: INVALID forecast branch
**Change source: Rec 1; architecture source: Rec 5**

When \(G_E=\mathrm{INVALID}\), set
\[
w_E=0
\]
so the energy arbitrage term contributes nothing.

Therefore the optimization objective becomes:
\[
\max \ \Pi^{\mathrm{INV}} = \Pi^A - C^{\mathrm{deg}}
\]

If a point forecast is still carried in the model, it is mathematically harmless because:
\[
w_E \sum_t (P^d_t-P^c_t)\Delta t\,LF\,\tilde\rho_t = 0
\]

### Why this change is made
The report explicitly states that the energy-price forecast is **INVALID** and “the arbitrage logic cannot be trusted.”  
So the refined strategy **removes monetization of spot arbitrage** under invalid forecast conditions rather than continuing to optimize against a misleading signal.

### Expected effect
This should reduce unstable SOC shadow values and avoid charging/discharging positions driven by unreliable price forecasts.

---

## 3.3 Mode B objective: non-invalid robust branch
**Change source: Rec 1 + Rec 3**

When \(G_E \neq \mathrm{INVALID}\), the model uses a scenario-based robust objective.

### Scenario profit
For each scenario \(s \in \mathcal S\):
\[
\Pi_s =
w_E \sum_{t\in\mathcal T} (P^d_t-P^c_t)\Delta t \, LF \, \rho_{t,s}
+ \Pi^A - C^{\mathrm{deg}}
\]
with
\[
w_E = \bar w_E
\]

This follows **Rec 3** (scenario-based energy term) and **Rec 1** (partial weighting of energy trust).

### CVaR downside-risk term
Define downside loss as \(-\Pi_s\). Then:
\[
\xi_s \ge -\Pi_s - \zeta,\qquad \xi_s \ge 0 \qquad \forall s\in\mathcal S
\]

The CVaR of downside loss at confidence level \(\beta=0.9\) is:
\[
\mathrm{CVaR}_{0.9}(-\Pi_s)
=
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal S} p_s \xi_s
\]

### Robust objective
\[
\max \ \Pi^{\mathrm{ROB}}
=
\sum_{s\in\mathcal S} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal S} p_s \xi_s
\right)
\]

This is the complete robust objective recommended in **Rec 3**.

### Role of bias correction
For the non-robust point-forecast energy signal mentioned in **Rec 1**, the bias-corrected quantity is:
\[
\tilde \rho_t = \hat\rho_t + \rho^{\mathrm{bias}}
\]
In the robust branch, this recommendation is interpreted as applying forecast correction upstream when generating scenario paths, i.e. the scenario set \(\rho_{t,s}\) should be built consistently with the corrected forecast basis.  
This preserves traceability to **Rec 1** without reintroducing a deterministic single-path objective.

---

# 4. Updated constraints

---

## 4.1 Constraints unchanged from the original model

The following constraints remain **unchanged unless modified below**:

### C1 — Charge/discharge mutual exclusivity — unchanged
\[
P^d_t \le \bar P^d u_t,\qquad \forall t
\]
\[
P^c_t \le \bar P^c (1-u_t),\qquad \forall t
\]

### C2 — Power bounds — unchanged
\[
0 \le P^d_t \le \bar P^d,\qquad \forall t
\]
\[
0 \le P^c_t \le \bar P^c,\qquad \forall t
\]

### Raise-side part of C3 — unchanged
\[
P^d_t + \sum_{f\in\mathcal F^+} A_{t,f} \le \bar P^d,\qquad \forall t
\]

### Raise-side part of C4 — unchanged
\[
A_{t,f} \le UEL_f - P^d_t,\qquad \forall t,\ \forall f\in\mathcal F^+
\]

### SOC dynamics C5 — unchanged
\[
E_t = E_{t-1}
+ \left(\eta^c P^c_t - \frac{P^d_t}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t
\]

The structure is retained because **Rec 2** explicitly says the SOC balance structure is correct; only the operating buffer is changed.

---

## 4.2 Modified SOC bounds with operating reserve
**Change source: Rec 2**

### Before
\[
\underline E \le E_t \le \bar E
\]

### After
\[
\underline E + m^{\mathrm{low}}_t \le E_t \le \bar E - m^{\mathrm{high}}_t,
\qquad \forall t\in\mathcal T
\]
with
\[
m^{\mathrm{low}}_t =
\begin{cases}
5, & t=1,\dots,6\\
2.5, & t=7,\dots,48
\end{cases}
,\qquad
m^{\mathrm{high}}_t =
\begin{cases}
5, & t=1,\dots,6\\
2.5, & t=7,\dots,48
\end{cases}
\]

### Why changed
The report diagnoses repeated interval-0 binding flips and fragile early-horizon SOC usage.  
The refined model therefore replaces the full physical SOC range with a **buffered effective operating range**, especially in the first six intervals.

### Expected effect
This should reduce early-horizon active-set instability and preserve flexibility for later intervals.

---

## 4.3 Modified lower-side joint headroom constraint
**Change source: Rec 4**

### Before
\[
P^c_t + \sum_{f\in\mathcal F^-} A_{t,f} \le \bar P^c
\]

### After
\[
P^c_t + \sum_{f\in\mathcal F^-} A_{t,f} \le \bar P^c - \delta^{\mathrm{low}},
\qquad \forall t
\]
with
\[
\delta^{\mathrm{low}} = 5\ \text{MW}
\]

### Why changed
The report shows repeated over-aggressive charging/lower-side positioning under negatively biased energy forecasts.  
So the lower-side headroom is explicitly derated.

### Expected effect
This leaves reserve charging headroom and reduces brittle lower-side saturation early in the day.

---

## 4.4 Modified lower-side FCAS enablement limit
**Change source: Rec 4**

### Before
\[
A_{t,f} \le P^c_t - LEL_f,\qquad \forall t,\ \forall f\in\mathcal F^-
\]

### After
\[
A_{t,f} \le \kappa^{\mathrm{low}} (P^c_t - LEL_f),
\qquad \forall t,\ \forall f\in\mathcal F^-
\]
with
\[
\kappa^{\mathrm{low}} = 0.85
\]

### Nonnegativity — unchanged
\[
A_{t,f} \ge 0,\qquad \forall t,\forall f
\]

### Why changed
The recommendation explicitly calls for a lower-side enablement derating to reduce overcommitment of lower FCAS when energy-price forecasts are poor.

### Expected effect
This should reduce repeated early binding of lower-side constraints and lower the need for later unwinding.

---

## 4.5 Robust-objective auxiliary constraints
**Change source: Rec 3**

These constraints are added only in **Mode B**.

For each scenario \(s\):
\[
\Pi_s =
w_E \sum_{t\in\mathcal T}(P^d_t-P^c_t)\Delta t\,LF\,\rho_{t,s}
+\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-c^{\mathrm{deg}}\sum_{t\in\mathcal T}(P^d_t+P^c_t)\Delta t
\]

CVaR linearization:
\[
\xi_s \ge -\Pi_s - \zeta,\qquad \forall s\in\mathcal S
\]
\[
\xi_s \ge 0,\qquad \forall s\in\mathcal S
\]

### Why added
The original single-path deterministic optimization had no explicit heavy-tail risk management.  
These constraints implement the scenario-based downside-risk handling required by **Rec 3**.

---

# 5. Complete refined optimization model

---

## 5.1 Mode A: INVALID forecast FCAS-first optimization

### Use condition
\[
G_E = \mathrm{INVALID}
\]

### Objective
\[
\max \ \Pi^{\mathrm{INV}}
=
\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{\mathrm{deg}}\sum_{t\in\mathcal T}(P^d_t+P^c_t)\Delta t
\]

### Subject to
- C1 mutual exclusivity — unchanged
- C2 power bounds — unchanged
- Raise-side C3 — unchanged
- Lower-side C3 — **modified by Rec 4**
\[
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-\delta^{\mathrm{low}}
\]
- Raise-side C4 — unchanged
- Lower-side C4 — **modified by Rec 4**
\[
A_{t,f}\le \kappa^{\mathrm{low}}(P^c_t-LEL_f),\quad f\in\mathcal F^-
\]
- C5 SOC dynamics — unchanged
- C6 SOC bounds — **modified by Rec 2**
\[
\underline E+m_t^{\mathrm{low}}\le E_t\le \bar E-m_t^{\mathrm{high}}
\]

This is a complete optimization model even with the energy term removed.

---

## 5.2 Mode B: Non-invalid robust scenario-based optimization

### Use condition
\[
G_E \neq \mathrm{INVALID}
\]

### Objective
\[
\max \ 
\sum_{s\in\mathcal S} p_s \Pi_s
-
\lambda_{\mathrm{risk}}
\left(
\zeta+\frac{1}{1-\beta}\sum_{s\in\mathcal S}p_s\xi_s
\right)
\]
where
\[
\Pi_s =
\bar w_E \sum_{t\in\mathcal T}(P^d_t-P^c_t)\Delta t\,LF\,\rho_{t,s}
+\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-c^{\mathrm{deg}}\sum_{t\in\mathcal T}(P^d_t+P^c_t)\Delta t
\]

### Subject to
- C1 mutual exclusivity — unchanged
- C2 power bounds — unchanged
- Raise-side C3 — unchanged
- Lower-side C3 — **modified by Rec 4**
- Raise-side C4 — unchanged
- Lower-side C4 — **modified by Rec 4**
- C5 SOC dynamics — unchanged
- C6 buffered SOC bounds — **modified by Rec 2**
- CVaR auxiliary constraints — **added by Rec 3**
\[
\xi_s \ge -\Pi_s - \zeta,\quad \forall s
\]
\[
\xi_s \ge 0,\quad \forall s
\]

This is the complete robust optimization model.

---

# 6. Rolling optimization and fallback control architecture

**Change source: Rec 5**

The original strategy was “submitted on D-2, fixed for the entire day.”  
That logic is **replaced** by the following decision architecture.

---

## 6.1 Rolling horizon decision flow

At each decision epoch \(k\in\mathcal T\):

1. Observe realized SOC \(E^{\mathrm{real}}_{k-1}\).
2. Reset the initial state of the remaining-horizon problem to:
\[
E_{k-1}=E^{\mathrm{real}}_{k-1}
\]
3. Re-evaluate energy forecast quality \(G_E\).
4. If \(G_E=\mathrm{INVALID}\), solve the remaining-horizon problem using **Mode A**.
5. If \(G_E\neq\mathrm{INVALID}\), solve the remaining-horizon problem using **Mode B**.
6. Implement only interval-\(k\) decisions \(P^d_k, P^c_k, A_{k,f}, u_k\).
7. Advance to \(k+1\) and repeat.

### Mathematical statement
At epoch \(k\), solve:
\[
\max \Pi_k(P^d,P^c,A,E \mid E^{\mathrm{real}}_{k-1})
\]
over \(t\in\mathcal T_k\).

### Why changed
The report attributes large losses to lack of recourse: early bad decisions propagate through the entire day.  
Rolling re-optimization truncates that error propagation chain.

---

## 6.2 Fallback rule-based dispatch posture for INVALID forecast days

**Required by Rec 5, consistent with Rec 1**

When \(G_E=\mathrm{INVALID}\), the strategy uses an **FCAS-priority + SOC target band + threshold-based energy dispatch** posture.

The fallback energy-dispatch logic is:

### SOC target band
Keep SOC within:
\[
E^{\mathrm{tar}}_{\mathrm{low}} = 0.35\bar E,\qquad
E^{\mathrm{tar}}_{\mathrm{high}} = 0.65\bar E
\]

### Threshold-based energy action
Using the available energy-price signal only as a weak operational trigger, not as a profit-maximizing arbitrage driver:

- If \( \tilde\rho_t \le \theta^{\mathrm{chg}} \) and \(E_t < E^{\mathrm{tar}}_{\mathrm{high}}\), permit charging posture.
- If \( \tilde\rho_t \ge \theta^{\mathrm{dis}} \) and \(E_t > E^{\mathrm{tar}}_{\mathrm{low}}\), permit discharging posture.
- Otherwise, prioritize FCAS capacity and preserve SOC flexibility.

With the recommended values:
\[
\theta^{\mathrm{chg}}=-20,\qquad \theta^{\mathrm{dis}}=80
\]

### Interpretation
This does **not** reintroduce the removed arbitrage objective.  
It is a fallback operating rule for physical dispatch posture under invalid forecasts, exactly as recommended.

---

# 7. Comparative explanation: before vs after

---

## 7.1 Objective function

### Before
\[
\max \sum_t (P^d_t-P^c_t)\Delta t LF \hat\rho_t
+\sum_{t,f}A_{t,f}\hat\alpha_{t,f}\Delta t
-c^{\mathrm{deg}}\sum_t(P^d_t+P^c_t)\Delta t
\]

### After
Two conditional cases:

#### If forecast is INVALID
\[
\max \sum_{t,f}A_{t,f}\hat\alpha_{t,f}\Delta t
-c^{\mathrm{deg}}\sum_t(P^d_t+P^c_t)\Delta t
\]
**Changed by Rec 1**

#### If forecast is not INVALID
\[
\max \sum_{s}p_s\Pi_s
-\lambda_{\mathrm{risk}}\mathrm{CVaR}_{0.9}(-\Pi_s)
\]
with scenario-based \(\Pi_s\).  
**Changed by Rec 3**, with energy weighting logic from **Rec 1**.

### Unchanged pieces
- FCAS revenue term: unchanged
- Degradation cost term: unchanged

---

## 7.2 SOC feasibility region

### Before
\[
\underline E \le E_t \le \bar E
\]

### After
\[
\underline E + m_t^{\mathrm{low}} \le E_t \le \bar E - m_t^{\mathrm{high}}
\]
with larger margins in intervals \(1\)–\(6\).  
**Changed by Rec 2**

### Causal logic
This reduces the fragility caused by operating too close to SOC boundaries early in the day.

---

## 7.3 Lower-side charging and lower FCAS exposure

### Before
\[
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]
\[
A_{t,f}\le P^c_t-LEL_f
\]

### After
\[
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-\delta^{\mathrm{low}}
\]
\[
A_{t,f}\le \kappa^{\mathrm{low}}(P^c_t-LEL_f)
\]
with \(\delta^{\mathrm{low}}=5\) MW and \(\kappa^{\mathrm{low}}=0.85\).  
**Changed by Rec 4**

### Causal logic
This directly addresses repeated early overcommitment on the lower side.

---

## 7.4 Optimization paradigm

### Before
Single deterministic one-shot day-ahead solve with one price path.

### After
- robust multi-scenario optimization when forecast is usable (**Rec 3**),
- rolling re-solve over remaining horizon (**Rec 5**),
- fallback FCAS-priority rule-based posture when forecast is invalid (**Rec 5**).

### Causal logic
This adds explicit risk handling and recourse, which the original formulation lacked.

---

# 8. Final refined strategy summary

The refined strategy is:

1. **Keep the physical BESS model unchanged** except for explicitly recommended safety modifications.
2. **Add forecast-quality gating** to the energy arbitrage objective (**Rec 1**):
   - if energy forecast grade is **INVALID**, set \(w_E=0\) and remove the arbitrage incentive.
3. **Add SOC operating reserves** with larger early-horizon buffers (**Rec 2**):
   \[
   \underline E+m_t^{\mathrm{low}} \le E_t \le \bar E-m_t^{\mathrm{high}}
   \]
4. **Derate lower-side charging and lower FCAS exposure** (**Rec 4**):
   \[
   P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-5
   \]
   \[
   A_{t,f}\le 0.85(P^c_t-LEL_f)
   \]
5. **Replace deterministic single-path energy valuation with robust scenario-based valuation** when the forecast is usable (**Rec 3**):
   \[
   \max \mathbb E[\Pi_s] - \lambda_{\mathrm{risk}}\mathrm{CVaR}_{0.9}(-\Pi_s)
   \]
6. **Replace fixed all-day scheduling with rolling re-optimization** (**Rec 5**):
   \[
   \max \Pi_k(\cdot \mid E^{\mathrm{real}}_{k-1})
   \]
   over the remaining horizon at each epoch \(k\).
7. **On invalid-forecast days, use fallback FCAS-priority control** with SOC target band and threshold triggers (**Rec 5**).

This is the complete refined strategy logic, with each change traceable to the recommendation report and all non-recommended logic left unchanged.
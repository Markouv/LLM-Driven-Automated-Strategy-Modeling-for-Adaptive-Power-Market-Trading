# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete optimization logic** obtained by applying the recommendation report **exactly and only where recommended**.  
The original model remains a **point-forecast-based deterministic optimization model**; this input form is **unchanged**. The refinements introduce **robustness margins, soft constraints, and smoothing penalties** around the existing forecast-driven structure.

---

# 1. Refinement summary and traceability

The following changes are made, each directly mapped to a recommendation ID:

- **[Rec 1]** Replace the hard deterministic forecast-clearing rule with a **robust soft-clearing mechanism** for:
  - energy load-up bids,
  - energy load-down bids,
  - FCAS bids.
- **[Rec 2]** Soften the **energy load-up bid monotonicity** constraint with a small penalized tolerance.
- **[Rec 3]** Add an **intertemporal smoothness penalty** by introducing ramp-usage variables.
- **[Rec 4]** Add an explicit **energy-side robustness margin** in FCAS-energy co-optimization constraints.

Everything not explicitly modified by these recommendations is **unchanged**.

---

# 2. Updated notation and definitions

## 2.1 Sets and indices

All sets and indices are **unchanged**:

- Units: \(\mathcal{I}=\{1,2,3,4\}\)
- Time intervals: \(\mathcal{T}=\{1,\dots,288\}\)
- Energy bid bands: \(\mathcal{P}=\{1,\dots,10\}\)
- FCAS bid bands: \(\mathcal{Q}=\{1,\dots,10\}\)
- FCAS services: \(\mathcal{F}\), with raise/lower subsets \(\mathcal{F}^{\text{raise}}, \mathcal{F}^{\text{lower}}\)

---

## 2.2 Decision variables

All original decision variables remain **unchanged**, and the following new variables are added.

### A. Soft-clearing slack variables for forecast-price clearing  
**Source: [Rec 1]**

\[
s^{\text{load}}_{i,t,p} \ge 0
\]
Slack for load-up bid clearing of unit \(i\), interval \(t\), band \(p\).

\[
s^{\text{off}}_{i,t,p} \ge 0
\]
Slack for load-down bid clearing of unit \(i\), interval \(t\), band \(p\).

\[
s^{\text{AS}}_{i,t,q,f} \ge 0
\]
Slack for FCAS bid clearing of unit \(i\), interval \(t\), FCAS band \(q\), service \(f\).

These variables allow a bid to remain effectively clearable even if its offer exceeds the conservative forecast threshold, but only by paying a penalty in the objective.

---

### B. Monotonicity slack variable for energy load-up prices  
**Source: [Rec 2]**

\[
\epsilon^{\text{mono}}_{i,p} \ge 0
\]

Slack that permits a small violation of the load-up bid monotonicity condition between adjacent price bands \(p\) and \(p+1\).

Recommended calibration: bounded above by a small tolerance, e.g.
\[
0 \le \epsilon^{\text{mono}}_{i,p} \le \bar{\epsilon}^{\text{mono}}
\]
with \(\bar{\epsilon}^{\text{mono}}\) typically 2–3 USD/MWh.

---

### C. Ramp-usage variables  
**Source: [Rec 3]**

\[
r^{\text{up}}_{i,t} \ge 0, \qquad \forall i,\ t\ge 2
\]

Upward dispatch movement used by unit \(i\) between \(t-1\) and \(t\).

\[
r^{\text{dn}}_{i,t} \ge 0, \qquad \forall i,\ t\ge 2
\]

Downward dispatch movement used by unit \(i\) between \(t-1\) and \(t\).

These variables do **not** replace physical ramp constraints; they measure ramp usage and are penalized to reduce aggressive redispatch.

---

## 2.3 New parameters

### A. Energy-price robustness margin  
**Source: [Rec 1]**

\[
\rho_t^{E} \ge 0, \qquad \forall t \in \mathcal{T}
\]

A conservative downward adjustment to the forecast energy price used in clearing logic.  
Interpretation: the model behaves as if the effective clearing price were \(\hat P_t^E - \rho_t^E\).

Recommended initial calibration:
\[
\rho_t^E \in [10,20] \text{ USD/MWh}
\]
based on rolling historical absolute energy-price forecast error.

---

### B. Clearing-slack penalty coefficient  
**Source: [Rec 1]**

\[
\lambda_{\text{clear}} > 0
\]

Penalty coefficient applied to all clearing slacks:
\[
s^{\text{load}},\ s^{\text{off}},\ s^{\text{AS}}
\]

Recommended initial calibration:
\[
\lambda_{\text{clear}} \in [30,80]
\]

---

### C. Monotonicity-slack penalty coefficient and bound  
**Source: [Rec 2]**

\[
\lambda_{\text{mono}} > 0
\]

Penalty on \(\epsilon^{\text{mono}}_{i,p}\).

Recommended initial calibration:
\[
\lambda_{\text{mono}} \in [3,10]
\]

Upper bound parameter:
\[
\bar{\epsilon}^{\text{mono}} > 0
\]
recommended around 2–3 USD/MWh.

---

### D. Ramp smoothness penalty coefficient  
**Source: [Rec 3]**

\[
\lambda_{\text{ramp}} > 0
\]

Penalty coefficient for ramp-usage variables.

Recommended initial calibration:
\[
\lambda_{\text{ramp}} \in [0.3,1.0] \text{ USD/MW-change}
\]

---

### E. FCAS-energy robustness margin  
**Source: [Rec 4]**

\[
h^{\text{raise}}_{i,t} \ge 0,\qquad h^{\text{lower}}_{i,t} \ge 0
\]

Robustness margins reserved on the energy side before allocating FCAS raise and lower capacity.

Per the recommendation, these may be:
- exogenous rolling-risk parameters, or
- explicit reserve values supplied from a rolling energy-risk metric.

A simple recommended initial setting is:
\[
h^{\text{raise}}_{i,t}=h^{\text{lower}}_{i,t}=h_t^{E,\text{rob}}
\]
with
\[
h_t^{E,\text{rob}} \in [10,30] \text{ MW per unit}
\]

---

# 3. Updated objective function

## 3.1 Original revenue-cost structure: unchanged

The original components remain:

1. Energy revenue  
2. FCAS revenue  
3. Variable cost (PWL)  
4. Startup cost

These are **unchanged**.

## 3.2 New penalty terms

The refined objective adds three penalty groups:

- clearing-slack penalty **[Rec 1]**
- monotonicity-slack penalty **[Rec 2]**
- ramp-usage penalty **[Rec 3]**

## 3.3 Complete refined objective

\[
\boxed{
\begin{aligned}
\max \quad \Pi^{\text{ref}} = \sum_{i \in \mathcal{I}} \Bigg[
&\Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E}_t \cdot LF_i \cdot Q^{E}_{i,t} \\
&+ \Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\text{AS}}_{f,t} \cdot Q^{\text{AS}}_{i,t,f} \\
&- \sum_{t \in \mathcal{T}} C^{\text{var,PWL}}_{i,t} \\
&- \sum_{t \in \mathcal{T}} C^{\text{SU}}_i \cdot v_{i,t}
\Bigg]
\\
&- \lambda_{\text{clear}}
\left(
\sum_{i,t,p} s^{\text{load}}_{i,t,p}
+
\sum_{i,t,p} s^{\text{off}}_{i,t,p}
+
\sum_{i,t,q,f} s^{\text{AS}}_{i,t,q,f}
\right)
\\
&- \lambda_{\text{mono}} \sum_{i,p} \epsilon^{\text{mono}}_{i,p}
\\
&- \lambda_{\text{ramp}} \sum_{i}\sum_{t=2}^{288}
\left(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t}\right)
\end{aligned}
}
\]

### Why this change is made
- **[Rec 1]** The hard binary acceptance threshold was identified as the root driver of discontinuous dispatch changes under energy-price forecast error. Penalized slacks preserve feasibility while discouraging excessive threshold violations.
- **[Rec 2]** Small local flexibility in bid-stack ordering avoids unnecessary repricing-induced band switching.
- **[Rec 3]** Penalizing ramp usage discourages repeatedly operating at ramp boundaries and preserves intertemporal flexibility.

### Expected effect
- Smoother acceptance decisions,
- lower sensitivity of dispatch to small forecast error,
- fewer downstream ramp/FCAS boundary hits,
- improved realized profit robustness.

---

# 4. Updated constraint set

Below, each changed block is shown with explicit before/after logic. Unmentioned constraints remain **unchanged**.

---

## 4.1 Energy bidding structure constraints

### (C1)–(C3b): unchanged
The following remain **unchanged**:

- (C1) Price band mutual exclusivity
- (C2) Shared 10-band limit
- (C3a) Inactive band quantity forced to zero
- (C3b) Uncleared band quantity forced to zero

---

### (C3c) Load-up price clearing condition: modified to robust soft-clearing  
**Source: [Rec 1]**

### Original
\[
p^{\text{load}}_{i,p} \leq \hat{P}^{E}_t \cdot LF_i + M(1-\alpha^{\text{load}}_{i,t,p}), \qquad \forall i,t,p
\]

### Refined
\[
\boxed{
p^{\text{load}}_{i,p}
\leq
(\hat{P}^{E}_t-\rho_t^{E})\cdot LF_i
+ M(1-\alpha^{\text{load}}_{i,t,p})
+ s^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
}
\]

### Causal logic
- **Why modified:** the hard threshold at \(\hat P_t^E\) caused binary clearing flips under forecast noise.
- **What changed:** the effective threshold is made more conservative using \(\rho_t^E\), and any excess over that conservative threshold must be paid for via slack \(s^{\text{load}}_{i,t,p}\).
- **Expected effect:** fewer abrupt flips in \(\alpha^{\text{load}}_{i,t,p}\), hence smoother \(Q^E\) and \(Q^{\text{self}}\).

---

### (C3d) Load-down price clearing condition: modified to robust soft-clearing  
**Source: [Rec 1]**

### Original
\[
p^{\text{off}}_{i,p} \leq \hat{P}^{E}_t \cdot LF_i + M(1-\alpha^{\text{off}}_{i,t,p}), \qquad \forall i,t,p
\]

### Refined
\[
\boxed{
p^{\text{off}}_{i,p}
\leq
(\hat{P}^{E}_t-\rho_t^{E})\cdot LF_i
+ M(1-\alpha^{\text{off}}_{i,t,p})
+ s^{\text{off}}_{i,t,p},
\qquad \forall i,t,p
}
\]

### Causal logic
Same as for load-up clearing: the rule remains forecast-based, but now becomes conservative and penalized rather than brittle and discontinuous.

---

### (C4)–(C10): unchanged
The following remain **unchanged**:

- (C4) Self-dispatch level and unit commitment
- (C5) Intermediate variable definitions
- quantity aggregation logic
- all unchanged physical consistency relations not explicitly modified below

---

### (C5e): unchanged
\[
q^{\text{AS}}_{i,t,q,f} \le \overline{Q}^E_i \cdot \alpha^{\text{AS}}_{i,t,q,f}
\]
remains **unchanged**.

---

### (C5f) FCAS price clearing condition: modified to robust soft-clearing  
**Source: [Rec 1]**

Although the recommendation emphasizes energy-price robustness as the main issue, Problem P1 explicitly identified the root mechanism as \(C3c/C3d/C5f\). Therefore, to satisfy the **Exact Correspondence Principle**, the FCAS forecast-clearing condition is modified analogously by replacing the hard threshold with a soft-clearing slack, while keeping the forecast-input form unchanged.

### Original
\[
p^{\text{AS}}_{i,q,f} \leq \hat{P}^{\text{AS}}_{f,t} + M(1-\alpha^{\text{AS}}_{i,t,q,f}), \qquad \forall i,t,q,f
\]

### Refined
\[
\boxed{
p^{\text{AS}}_{i,q,f}
\leq
\hat{P}^{\text{AS}}_{f,t}
+ M(1-\alpha^{\text{AS}}_{i,t,q,f})
+ s^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
}
\]

### Causal logic
- **Why modified:** the root diagnostic explicitly included \(C5f\) in the brittle forecast-clearing mechanism.
- **What changed:** a nonnegative penalized slack \(s^{\text{AS}}_{i,t,q,f}\) is added. No energy-price robustness margin is inserted here because the recommendation only introduced \(\rho_t^E\) for energy-price clearing.
- **Expected effect:** reduce discontinuities in FCAS bid acceptance caused by hard thresholding, while preserving the original forecast-price structure.

---

### (C6)–(C10): unchanged
- (C6) Dispatched output physical bounds
- (C7) Load-up quantity upper bound
- (C8) Load-down quantity equals SDL
- any omitted unchanged structural relations

remain **unchanged**.

---

### (C11) Load-up price monotonicity: softened with tolerance  
**Source: [Rec 2]**

### Original
\[
p^{\text{load}}_{i,p+1} \ge p^{\text{load}}_{i,p}, \qquad \forall i,\ p=1,\dots,9
\]

### Refined
\[
\boxed{
p^{\text{load}}_{i,p+1} + \epsilon^{\text{mono}}_{i,p} \ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
}
\]

with
\[
\boxed{
0 \le \epsilon^{\text{mono}}_{i,p} \le \bar{\epsilon}^{\text{mono}},
\qquad \forall i,\ p=1,\dots,9
}
\]

The companion band-activation upper bound remains **unchanged**:
\[
p^{\text{load}}_{i,p} \le \overline{P}^{\text{MPC}}\cdot LF_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i,p
\]

### Causal logic
- **Why modified:** adjacent-band repricing was too rigid under noisy energy-price forecasts.
- **What changed:** monotonicity is still enforced in spirit, but a small paid tolerance is allowed.
- **Expected effect:** fewer unnecessary \(\delta^{\text{load}}\) changes and smoother \(p^{\text{load}}\) profiles.

---

### (C12), (C13): unchanged
The following remain **unchanged**:

- (C12) Load-down price monotonicity and range
- (C13) Load-up price floor based on marginal cost

The report did **not** recommend softening load-down monotonicity, so it is left unchanged.

---

## 4.2 Unit physical operation constraints

### (C15) Ramp-up physical limit: unchanged  
### (C16) Ramp-down physical limit: unchanged

Per **[Rec 3]**, the report explicitly states that relaxing ramp parameters would be physically incorrect. Therefore the physical ramp constraints remain intact:

\[
Q^{E}_{i,t} - Q^{E}_{i,t-1} \le R^{\text{up}}_i \cdot 5, \qquad \forall i,\ t\ge 2
\]

\[
Q^{E}_{i,t-1} - Q^{E}_{i,t} \le R^{\text{dn}}_i \cdot 5, \qquad \forall i,\ t\ge 2
\]

### New ramp-usage definition constraints  
**Source: [Rec 3]**

\[
\boxed{
r^{\text{up}}_{i,t} \ge Q^{E}_{i,t} - Q^{E}_{i,t-1},
\qquad \forall i,\ t\ge 2
}
\]

\[
\boxed{
r^{\text{dn}}_{i,t} \ge Q^{E}_{i,t-1} - Q^{E}_{i,t},
\qquad \forall i,\ t\ge 2
}
\]

with
\[
r^{\text{up}}_{i,t} \ge 0,\qquad r^{\text{dn}}_{i,t} \ge 0
\]

### Causal logic
- **Why modified:** the model previously had no economic cost for consuming ramp flexibility, so it often moved dispatch until physical ramp constraints bound.
- **What changed:** ramp movement is explicitly measured and penalized.
- **Expected effect:** dispatch remains farther from ramp boundaries on average, improving intertemporal robustness without altering physical plant limits.

---

## 4.3 Unit commitment constraints

All unit commitment constraints remain **unchanged**:

- (C26a) Startup/shutdown logic
- (C26b) Startup/shutdown mutual exclusivity
- (C27) Minimum up time
- (C28) Minimum down time

This is consistent with the report, which states that commitment variables were not the main source of robustness weakness.

---

## 4.4 FCAS technical feasibility constraints

### (C19), (C21), (C22), (C23): unchanged

The following remain **unchanged**:

- (C19) FCAS enablement price monotonicity
- (C21) FCAS response capability upper bound
- (C22) FCAS enablement limit constraints
- (C23) Response-time-implied ramp capability constraints

The report identified these as sensitive downstream constraints, but did **not** recommend altering their mathematical structure directly. Instead, robustness is added through co-optimization margins in the shared-capacity constraints.

---

## 4.5 Co-optimisation capacity sharing constraints

### (C24) Raise FCAS headroom constraint: modified with robustness margin  
**Source: [Rec 4]**

### Original
\[
Q^{E}_{i,t} + \sum_{f\in\mathcal{F}^{\text{raise}}} Q^{\text{AS}}_{i,t,f}
\le \overline{Q}^{E}_i \cdot u_{i,t},
\qquad \forall i,t
\]

### Refined
\[
\boxed{
Q^{E}_{i,t}
+ \sum_{f\in\mathcal{F}^{\text{raise}}} Q^{\text{AS}}_{i,t,f}
+ h^{\text{raise}}_{i,t}
\le \overline{Q}^{E}_i \cdot u_{i,t},
\qquad \forall i,t
}
\]

### Causal logic
- **Why modified:** FCAS allocations were being driven to technical limits without retaining a buffer for energy redispatch caused by energy-price forecast error.
- **What changed:** an explicit headroom reserve \(h^{\text{raise}}_{i,t}\) is reserved before FCAS raise capacity is allocated.
- **Expected effect:** better robustness of FCAS schedules when energy dispatch needs to move upward unexpectedly.

---

### (C25) Lower FCAS footroom constraint: modified with robustness margin  
**Source: [Rec 4]**

### Original
\[
Q^{E}_{i,t} - \sum_{f\in\mathcal{F}^{\text{lower}}} Q^{\text{AS}}_{i,t,f}
\ge \underline{Q}^{E}_i \cdot u_{i,t},
\qquad \forall i,t
\]

### Refined
\[
\boxed{
Q^{E}_{i,t}
- \sum_{f\in\mathcal{F}^{\text{lower}}} Q^{\text{AS}}_{i,t,f}
- h^{\text{lower}}_{i,t}
\ge \underline{Q}^{E}_i \cdot u_{i,t},
\qquad \forall i,t
}
\]

### Causal logic
- **Why modified:** lower FCAS allocation was also consuming too much flexibility near minimum loading when energy redispatch uncertainty remained.
- **What changed:** an explicit downward robustness reserve \(h^{\text{lower}}_{i,t}\) is withheld.
- **Expected effect:** more resilient lower FCAS scheduling under energy-side uncertainty.

---

# 5. Complete refined decision flow

This section restates the full executable logic after refinement.

## Step 1: Inputs
For every interval \(t\), the model takes as inputs:
- point forecast energy price \(\hat P_t^E\),
- point forecast FCAS prices \(\hat P^{\text{AS}}_{f,t}\),
- all physical, cost, startup, and rule parameters from the original model,
- plus new calibrated robustness parameters:
  - \(\rho_t^E\),
  - \(\lambda_{\text{clear}}\),
  - \(\lambda_{\text{mono}}\),
  - \(\bar{\epsilon}^{\text{mono}}\),
  - \(\lambda_{\text{ramp}}\),
  - \(h^{\text{raise}}_{i,t}\), \(h^{\text{lower}}_{i,t}\).

## Step 2: Choose bid prices, bid quantities, self-dispatch, commitment, and FCAS offers
The model jointly optimizes:
- energy bid prices and quantities,
- FCAS prices and quantities,
- self-dispatch levels,
- commitment/startup/shutdown decisions,
- plus new slack and ramp-usage variables.

## Step 3: Enforce bid-band and clearing logic
- Shared 10-band NEM structure remains unchanged.
- Quantities can only be offered through activated bands.
- Clearing binaries still control whether a band may clear.
- But under **[Rec 1]**, clearing now depends on a **conservative forecast threshold plus penalized slack**, rather than a hard threshold alone.

## Step 4: Enforce output, ramping, and commitment feasibility
- Unit output bounds, ramp limits, minimum up/down time, and startup logic remain unchanged.
- Under **[Rec 3]**, any upward or downward movement also generates ramp-usage variables that are penalized in the objective.

## Step 5: Enforce FCAS feasibility and energy-FCAS sharing
- FCAS enablement and response capability constraints remain unchanged.
- Under **[Rec 4]**, FCAS allocation must leave explicit energy-side robustness margins in both raise and lower directions.

## Step 6: Profit maximization with robustness penalties
The optimizer maximizes forecast gross margin net of:
- variable generation cost,
- startup cost,
- clearing-slack penalties,
- monotonicity-slack penalties,
- ramp-usage penalties.

---

# 6. Comparative explanation: before vs after

## 6.1 Forecast-clearing mechanism
### Before
Energy and FCAS clearing were controlled by hard binary thresholds against forecast prices:
- if offer price slightly exceeded the forecast price, clearing could switch off abruptly;
- this made dispatch highly sensitive to forecast error.

### After
**[Rec 1]**
Clearing remains forecast-based, but is now:
- **conservative** via \(\rho_t^E\) for energy,
- **soft** via penalized slacks \(s^{\text{load}}, s^{\text{off}}, s^{\text{AS}}\).

### Expected effect
Reduce discontinuous acceptance flips and the resulting large changes in \(Q^E_t\), \(Q^{\text{self}}_t\), and related FCAS decisions.

---

## 6.2 Energy bid monotonicity
### Before
\[
p^{\text{load}}_{i,p+1} \ge p^{\text{load}}_{i,p}
\]
held exactly.

### After
**[Rec 2]**
\[
p^{\text{load}}_{i,p+1} + \epsilon^{\text{mono}}_{i,p} \ge p^{\text{load}}_{i,p}
\]
with small bounded and penalized \(\epsilon^{\text{mono}}_{i,p}\).

### Expected effect
Preserve ordered bidding while absorbing small forecast-induced repricing differences.

---

## 6.3 Ramp handling
### Before
Only hard physical ramp constraints existed. There was no economic signal discouraging the model from using nearly all ramp flexibility.

### After
**[Rec 3]**
Physical ramp constraints remain unchanged, but ramp usage is measured and penalized through:
\[
r^{\text{up}}_{i,t},\ r^{\text{dn}}_{i,t}
\]

### Expected effect
A smoother dispatch trajectory with fewer extra ramp-binding intervals.

---

## 6.4 FCAS-energy co-optimization
### Before
FCAS raise/lower allocations could consume all technical headroom/footroom left by the energy schedule.

### After
**[Rec 4]**
The model reserves explicit margins:
\[
h^{\text{raise}}_{i,t},\ h^{\text{lower}}_{i,t}
\]
inside the co-optimization constraints.

### Expected effect
FCAS schedules become less fragile to energy redispatch caused by energy-price uncertainty.

---

# 7. Full refined model statement

For completeness, the refined model is:

## Maximize
\[
\Pi^{\text{ref}}
\]
as defined in Section 3.3.

## Subject to
- all original constraints **unchanged**, except where replaced below;
- replaced and added constraints are:

### Robust soft-clearing constraints
\[
p^{\text{load}}_{i,p}
\le
(\hat{P}^{E}_t-\rho_t^{E})LF_i + M(1-\alpha^{\text{load}}_{i,t,p}) + s^{\text{load}}_{i,t,p}
\]

\[
p^{\text{off}}_{i,p}
\le
(\hat{P}^{E}_t-\rho_t^{E})LF_i + M(1-\alpha^{\text{off}}_{i,t,p}) + s^{\text{off}}_{i,t,p}
\]

\[
p^{\text{AS}}_{i,q,f}
\le
\hat{P}^{\text{AS}}_{f,t} + M(1-\alpha^{\text{AS}}_{i,t,q,f}) + s^{\text{AS}}_{i,t,q,f}
\]

with
\[
s^{\text{load}}_{i,t,p},\ s^{\text{off}}_{i,t,p},\ s^{\text{AS}}_{i,t,q,f}\ge 0
\]

### Soft load-up monotonicity
\[
p^{\text{load}}_{i,p+1} + \epsilon^{\text{mono}}_{i,p} \ge p^{\text{load}}_{i,p}
\]

\[
0 \le \epsilon^{\text{mono}}_{i,p} \le \bar{\epsilon}^{\text{mono}}
\]

### Ramp-usage definition constraints
\[
r^{\text{up}}_{i,t} \ge Q^{E}_{i,t} - Q^{E}_{i,t-1}, \qquad t\ge 2
\]

\[
r^{\text{dn}}_{i,t} \ge Q^{E}_{i,t-1} - Q^{E}_{i,t}, \qquad t\ge 2
\]

\[
r^{\text{up}}_{i,t},\ r^{\text{dn}}_{i,t}\ge 0
\]

### FCAS-energy robustness-margin constraints
\[
Q^{E}_{i,t}
+ \sum_{f\in\mathcal{F}^{\text{raise}}} Q^{\text{AS}}_{i,t,f}
+ h^{\text{raise}}_{i,t}
\le \overline{Q}^{E}_i u_{i,t}
\]

\[
Q^{E}_{i,t}
- \sum_{f\in\mathcal{F}^{\text{lower}}} Q^{\text{AS}}_{i,t,f}
- h^{\text{lower}}_{i,t}
\ge \underline{Q}^{E}_i u_{i,t}
\]

and all other original constraints remain unchanged.

---

# 8. Final implementation interpretation

This refined strategy is still a **forecast-driven joint energy-FCAS bidding optimization** for Bayswater, but it is no longer brittle at the forecast-clearing boundary.

- **[Rec 1]** makes acceptance logic conservative and soft rather than discontinuous.
- **[Rec 2]** preserves monotone bidding while allowing tiny paid deviations.
- **[Rec 3]** preserves physical ramp limits but discourages consuming all ramp flexibility.
- **[Rec 4]** reserves explicit headroom and footroom for energy uncertainty before FCAS is committed.

In short, the refined strategy does **not** change the core market design assumptions, unit commitment structure, PWL production-cost model, or point-forecast input form. It instead adds targeted robustness devices exactly where the recommendation report identified the main fragilities.
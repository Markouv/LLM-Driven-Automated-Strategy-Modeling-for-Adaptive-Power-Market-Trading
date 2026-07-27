# Refined BESS Dual-Market Bidding Optimisation Strategy

Below is the **refined complete optimisation logic** obtained by applying the recommendation report **exactly and only** where requested.  
I mark each modification with its source recommendation ID and explicitly state what remains **unchanged**.

---

# 1. Model Scope and Execution Structure

## 1.1 Overall structure

### Change from original
- **Original:** one deterministic 48-interval MILP solved once on D-2 and fixed for the whole day.
- **Refined:** the strategy is upgraded to a **rolling-horizon robust optimisation / recourse framework**. At each decision step, the model solves over a shorter forward horizon, implements only the first interval decision, updates the battery state and refreshed forecasts, and then re-solves.  
- **Source:** **[Rec 5]**

### Causal logic
- The recommendation report identifies the absence of recourse as a structural weakness under invalid spot-price forecasts.
- Therefore, the strategy is modified to reduce exposure to stale full-day forecasts and prevent an interval-0 error from contaminating the entire day.
- Expected effect: lower downside tail and less widespread binding-set instability.

---

## 1.2 Refined execution timeline

Let:

- $\mathcal{K}=\{1,\dots,K\}$ be the set of rolling decision steps within the operating day.
- At step $k\in\mathcal{K}$, define a forward optimisation horizon
  \[
  \mathcal{H}_k = \{k, k+1, \dots, \min(k+H-1,48)\},
  \]
  where $H$ is the rolling look-ahead length in intervals.
- Only the first-step decisions at interval $k$ are implemented after solving the optimisation over $\mathcal{H}_k$.

### Unchanged
- The strategy still uses the same **forecast-input form** as the original strategy: **point forecasts** for spot and FCAS prices.
- The physical battery model and market participation variables remain optimisation-based.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

### Unchanged
- Trading intervals:
  \[
  \mathcal{T}=\{1,\dots,48\}
  \]
- FCAS services:
  \[
  \mathcal{F}=\{0,\dots,9\}
  \]
- Raise services:
  \[
  \mathcal{F}^+=\{0,2,4,6,8\}
  \]
- Lower services:
  \[
  \mathcal{F}^-=\{1,3,5,7,9\}
  \]

## 2.2 Existing parameters

### Unchanged
All original plant and market parameters remain unchanged unless explicitly modified below:
\[
\bar P^d,\;\bar P^c,\;\bar E,\;\underline E,\;\eta^d,\;\eta^c,\;LF,\;\Delta t,\;\tau_f,\;UEL_f,\;LEL_f,\;E_0
\]
and the point forecasts
\[
\hat\rho_t,\qquad \hat\alpha_{t,f}.
\]

---

## 2.3 New parameters

The following new parameters are introduced exactly per recommendations.

### [Rec 1] Energy-objective reliability gating and bias correction
- $w_E \in [0,1]$: reliability gate on the spot-energy objective term  
  - recommended initial setting:
    \[
    w_E = 0
    \]
    while the spot forecast remains classified as INVALID.
- $b_\rho$ : additive spot-price bias correction, in \$/MWh  
  - recommended initial setting:
    \[
    b_\rho = -33.67
    \]
- Bias-corrected spot-price forecast:
  \[
  \tilde\rho_t = \hat\rho_t + b_\rho
  \]

### [Rec 2] Terminal SOC stabilisation
- $E^{\text{target}}$: terminal SOC target  
  - recommended initial setting:
    \[
    E^{\text{target}} = E_0 = 25\text{ MWh}
    \]
- $\kappa_T \ge 0$: terminal SOC deviation penalty coefficient, in \$/MWh  
  - recommended initial setting:
    \[
    \kappa_T = 60
    \]

### [Rec 3] Opening-interval safety margins
- $m_0^d \ge 0$: discharge-side opening margin, MW  
  - recommended initial setting:
    \[
    m_0^d = 5
    \]
- $m_0^c \ge 0$: charge-side opening margin, MW  
  - recommended initial setting:
    \[
    m_0^c = 5
    \]

### [Rec 4] Robustness-adjusted degradation penalty
- $c^{\text{risk}} \ge 0$: additional risk penalty on throughput, \$/MWh  
  - recommended initial setting:
    \[
    c^{\text{risk}} = 15
    \]
- Effective degradation penalty:
  \[
  c^{\mathrm{deg,eff}} = c^{\mathrm{deg}} + c^{\text{risk}}
  \]
  so initially
  \[
  c^{\mathrm{deg,eff}} = 20 + 15 = 35 \text{ \$/MWh}.
  \]

### [Rec 5] Rolling horizon parameter
- $H$: forward look-ahead length, measured in trading intervals.

---

## 2.4 Decision variables

For each rolling solve at step $k$, decisions are defined for all $t\in\mathcal{H}_k$.

### Unchanged
- $P_t^d \in [0,\bar P^d]$: discharge power
- $P_t^c \in [0,\bar P^c]$: charge power
- $A_{t,f} \ge 0$: FCAS offered quantity
- $u_t \in \{0,1\}$: mode variable
- $E_t \in [\underline E,\bar E]$: end-of-interval state of charge

### [Rec 2] New terminal slack variables
For each rolling optimisation subproblem, add:
- $s_T^+ \ge 0$
- $s_T^- \ge 0$

These represent positive and negative deviation of terminal SOC from the target.

---

# 3. Refined Objective Function

## 3.1 Original objective

The original model maximised:
\[
\Pi = \Pi^E + \Pi^A - C^{\mathrm{deg}}
\]
with
\[
\Pi^E = \sum_t (P_t^d-P_t^c)\Delta t \, LF \,\hat\rho_t,
\]
\[
\Pi^A = \sum_t\sum_f A_{t,f}\hat\alpha_{t,f}\Delta t,
\]
\[
C^{\mathrm{deg}} = c^{\mathrm{deg}}\sum_t(P_t^d+P_t^c)\Delta t.
\]

---

## 3.2 Refined objective

At each rolling step $k$, solve:

\[
\max \; \Pi_k
\]
where
\[
\Pi_k
=
\Pi_k^{E,\text{rob}}
+
\Pi_k^{A}
-
C_k^{\mathrm{deg,eff}}
-
C_k^{\mathrm{term}}.
\]

### [Rec 1] Robust energy objective
Replace the original spot arbitrage term by the reliability-gated and bias-corrected form:
\[
\Pi_k^{E,\text{rob}}
=
\sum_{t\in\mathcal{H}_k}
w_E (P_t^d-P_t^c)\Delta t \, LF \,\tilde\rho_t
\]
with
\[
\tilde\rho_t = \hat\rho_t + b_\rho.
\]

**Initial operating mode required by recommendation:** while the forecast remains INVALID,
\[
w_E = 0.
\]
Therefore, the spot-arbitrage term is effectively removed from monetisation in that regime.

### [Rec 4] Effective throughput penalty
Replace the original degradation term with:
\[
C_k^{\mathrm{deg,eff}}
=
c^{\mathrm{deg,eff}}
\sum_{t\in\mathcal{H}_k}
(P_t^d+P_t^c)\Delta t
\]
where
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}} + c^{\text{risk}}.
\]

### Unchanged FCAS revenue term
The FCAS revenue term remains:
\[
\Pi_k^A
=
\sum_{t\in\mathcal{H}_k}\sum_{f\in\mathcal{F}}
A_{t,f}\hat\alpha_{t,f}\Delta t.
\]

### [Rec 2] Terminal SOC penalty
Add:
\[
C_k^{\mathrm{term}} = \kappa_T(s_T^+ + s_T^-).
\]

Hence, the complete refined objective at rolling step $k$ is:

\[
\max
\sum_{t\in\mathcal{H}_k}
\left[
w_E(P_t^d-P_t^c)\Delta t \, LF \,\tilde\rho_t
+
\sum_{f\in\mathcal{F}} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg,eff}}(P_t^d+P_t^c)\Delta t
\right]
-
\kappa_T(s_T^+ + s_T^-).
\]

---

# 4. Refined Constraints

Below, every original constraint is either marked **unchanged** or modified only where recommended.

---

## C1 — Charge/Discharge Mutual Exclusivity

### Unchanged
For all $t\in\mathcal{H}_k$:
\[
P_t^d \le \bar P^d u_t
\]
\[
P_t^c \le \bar P^c (1-u_t)
\]

No recommendation requested changing this logic.

---

## C2 — Power Bounds

### Unchanged
For all $t\in\mathcal{H}_k$:
\[
0 \le P_t^d \le \bar P^d
\]
\[
0 \le P_t^c \le \bar P^c
\]

No recommendation requested changing these bounds.

---

## C3 — Joint Energy–FCAS Power Capacity Constraint

### Original
For all $t$:
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar P^c
\]

### [Rec 3] Refined opening-interval safety margin
The recommendation requires a **first-interval derating**. In each rolling subproblem, let the first interval of the current solve be denoted by $t=k$.

Then:
- for the first interval $t=k$,
  \[
  P_k^d + \sum_{f\in\mathcal{F}^+} A_{k,f} \le \bar P^d - m_0^d
  \]
  \[
  P_k^c + \sum_{f\in\mathcal{F}^-} A_{k,f} \le \bar P^c - m_0^c
  \]
- for later intervals $t\in\mathcal{H}_k\setminus\{k\}$,
  \[
  P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar P^d
  \]
  \[
  P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar P^c.
  \]

### Causal logic
- Why modified: repeated active-set flips occur at interval 0.
- What changed: a 5 MW opening margin is reserved on both discharge and charge sides.
- Expected effect: reduce first-step brittleness and downstream SOC-path instability.

---

## C4 — FCAS Enablement Limits

### Unchanged
For all $t\in\mathcal{H}_k$ and $f\in\mathcal{F}^+$:
\[
A_{t,f} \le UEL_f - P_t^d
\]

For all $t\in\mathcal{H}_k$ and $f\in\mathcal{F}^-$:
\[
A_{t,f} \le P_t^c - LEL_f
\]

And:
\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal{H}_k,\forall f\in\mathcal{F}.
\]

No recommendation requested changing the FCAS enablement logic itself.  
Only the joint first-interval capacity headroom in C3 is modified.

---

## C5 — State of Charge Dynamics

### Unchanged core SOC recursion
For all $t\in\mathcal{H}_k$:
\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### [Rec 5] Rolling-state implementation detail
The initial SOC entering each rolling optimisation is updated from realised implementation:

- at the first solve, use the known initial state:
  \[
  E_{k-1}^{\text{init}} = E_0
  \]
- at subsequent rolling solves, use the realised SOC carried from the previously implemented interval.

Thus, for the first interval of the rolling subproblem:
\[
E_k
=
E_{k-1}^{\text{init}}
+
\left(\eta^c P_k^c - \frac{P_k^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal{F}^+}\frac{A_{k,f}\tau_f}{\eta^d}.
\]

### Causal logic
- Why modified: the recommendation requires recourse.
- What changed: the SOC recursion is now re-anchored at each rolling solve to the updated actual state.
- Expected effect: forecast errors in early intervals no longer force the remainder of the day to follow an outdated SOC trajectory.

---

## C6 — State of Charge Bounds

### Unchanged
For all $t\in\mathcal{H}_k$:
\[
\underline E \le E_t \le \bar E.
\]

No recommendation requested changing SOC upper/lower bounds.

---

## C7 — Terminal SOC target deviation constraint

### [Rec 2] New constraint
Let $T_k = \max(\mathcal{H}_k)$ be the terminal interval of rolling subproblem $k$.

Introduce:
\[
E_{T_k} - E^{\text{target}} = s_T^+ - s_T^-,
\]
with
\[
s_T^+ \ge 0,\qquad s_T^- \ge 0.
\]

### Causal logic
- Why modified: the report identifies missing terminal SOC value as a source of unstable SOC shadow prices.
- What changed: explicit terminal deviation slacks and a penalty in the objective.
- Expected effect: stabilise late-horizon marginal energy value and reduce dual volatility on SOC-linked constraints.

---

# 5. Complete Refined Rolling Optimisation Problem

At each rolling decision step $k\in\mathcal{K}$, solve over $\mathcal{H}_k$:

\[
\max_{\substack{P_t^d,P_t^c,A_{t,f},u_t,E_t\\ s_T^+,s_T^-}}
\;
\sum_{t\in\mathcal{H}_k}
\left[
w_E(P_t^d-P_t^c)\Delta t \, LF \,(\hat\rho_t+b_\rho)
+
\sum_{f\in\mathcal{F}} A_{t,f}\hat\alpha_{t,f}\Delta t
-
(c^{\mathrm{deg}}+c^{\text{risk}})(P_t^d+P_t^c)\Delta t
\right]
-
\kappa_T(s_T^+ + s_T^-)
\]

subject to:

### Mutual exclusivity
\[
P_t^d \le \bar P^d u_t,\qquad \forall t\in\mathcal{H}_k
\]
\[
P_t^c \le \bar P^c(1-u_t),\qquad \forall t\in\mathcal{H}_k
\]

### Power bounds
\[
0 \le P_t^d \le \bar P^d,\qquad \forall t\in\mathcal{H}_k
\]
\[
0 \le P_t^c \le \bar P^c,\qquad \forall t\in\mathcal{H}_k
\]

### Joint energy–FCAS power constraints
For the first interval:
\[
P_k^d + \sum_{f\in\mathcal{F}^+}A_{k,f} \le \bar P^d - m_0^d
\]
\[
P_k^c + \sum_{f\in\mathcal{F}^-}A_{k,f} \le \bar P^c - m_0^c
\]

For later intervals:
\[
P_t^d + \sum_{f\in\mathcal{F}^+}A_{t,f} \le \bar P^d,\qquad \forall t\in\mathcal{H}_k\setminus\{k\}
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-}A_{t,f} \le \bar P^c,\qquad \forall t\in\mathcal{H}_k\setminus\{k\}
\]

### FCAS enablement limits
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall t\in\mathcal{H}_k,\forall f\in\mathcal{F}^+
\]
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall t\in\mathcal{H}_k,\forall f\in\mathcal{F}^-
\]
\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal{H}_k,\forall f\in\mathcal{F}
\]

### SOC recursion
For the first interval:
\[
E_k
=
E_{k-1}^{\text{init}}
+
\left(\eta^c P_k^c - \frac{P_k^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal{F}^+}\frac{A_{k,f}\tau_f}{\eta^d}
\]

For later intervals:
\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal{H}_k\setminus\{k\}
\]

### SOC bounds
\[
\underline E \le E_t \le \bar E,\qquad \forall t\in\mathcal{H}_k
\]

### Terminal SOC target
\[
E_{T_k} - E^{\text{target}} = s_T^+ - s_T^-
\]
\[
s_T^+ \ge 0,\qquad s_T^- \ge 0
\]

### Variable domains
\[
u_t\in\{0,1\},\qquad \forall t\in\mathcal{H}_k.
\]

After solving, only the decisions for interval $k$ are executed:
\[
P_k^{d,*},\; P_k^{c,*},\; A_{k,f}^*,\; u_k^*.
\]
Then SOC is updated and the next rolling solve begins at $k+1$.

---

# 6. Comparative Summary: Before vs After

## 6.1 Objective function changes

### [Rec 1] Spot arbitrage treatment
- **Before:** full-confidence use of $\hat\rho_t$ in the objective.
- **After:** use
  \[
  w_E(\hat\rho_t+b_\rho)
  \]
  with recommended immediate setting $w_E=0$.
- **Meaning:** the model no longer relies on an invalid spot forecast to monetise arbitrage.

### [Rec 4] Degradation penalty
- **Before:** 
  \[
  c^{\mathrm{deg}}=20
  \]
- **After:** 
  \[
  c^{\mathrm{deg,eff}}=c^{\mathrm{deg}}+c^{\text{risk}}
  \]
  with recommended initial value
  \[
  35\text{ \$/MWh}.
  \]
- **Meaning:** throughput is penalised more strongly to regularise dispatch under uncertainty.

### [Rec 2] Terminal SOC value
- **Before:** no explicit terminal SOC value.
- **After:** add penalty
  \[
  -\kappa_T(s_T^+ + s_T^-)
  \]
  linked to
  \[
  E_T \approx E^{\text{target}}.
  \]
- **Meaning:** end-of-horizon stored energy receives explicit value, stabilising intertemporal decisions.

### Unchanged
- FCAS revenue remains in the objective exactly as before.

---

## 6.2 Constraint changes

### [Rec 3] Opening-interval headroom
- **Before:** standard C3 capacity limits in every interval.
- **After:** first interval of each rolling solve is derated by $m_0^d$ and $m_0^c$.
- **Meaning:** a targeted first-step safety buffer is added.

### [Rec 2] Terminal deviation constraint
- **Before:** none.
- **After:** add
  \[
  E_{T_k} - E^{\text{target}} = s_T^+ - s_T^-.
  \]

### [Rec 5] Rolling-horizon state transition
- **Before:** one daily trajectory anchored once at $E_0$.
- **After:** each solve is re-anchored to updated realised SOC.
- **Meaning:** recourse is created without changing the plant physics.

### Unchanged
- Mutual exclusivity, power bounds, FCAS enablement limits, core SOC dynamics, and SOC bounds remain structurally unchanged.

---

# 7. Refined Decision Logic in Natural Language

1. **At each rolling decision step**, observe the current battery SOC and the latest available point forecasts for spot and FCAS prices over the next $H$ intervals.  
   **Source:** [Rec 5]

2. **Construct the energy objective conservatively**:
   - apply a bias correction to the spot forecast,
     \[
     \tilde\rho_t=\hat\rho_t+b_\rho
     \]
   - multiply the entire energy-arbitrage value by the reliability gate $w_E$.  
   When forecast usability remains INVALID, set
   \[
   w_E=0,
   \]
   so spot arbitrage does not drive dispatch.  
   **Source:** [Rec 1]

3. **Preserve FCAS participation logic unchanged**, so the battery still co-optimises FCAS quantities subject to shared power headroom and enablement limits.  
   **Unchanged**

4. **Increase the effective throughput penalty** from pure wear cost to:
   \[
   c^{\mathrm{deg,eff}}=c^{\mathrm{deg}}+c^{\text{risk}},
   \]
   so low-confidence cycling is discouraged even if forecasts suggest a marginal spread.  
   **Source:** [Rec 4]

5. **Add a terminal SOC anchor** by penalising deviation of end-of-horizon SOC from a target level:
   \[
   E^{\text{target}}=25\text{ MWh initially},
   \]
   using penalty coefficient
   \[
   \kappa_T=60\text{ \$/MWh initially}.
   \]
   This prevents late-horizon inventory value from being determined only by noisy spot forecasts.  
   **Source:** [Rec 2]

6. **Apply a first-interval safety margin** in each rolling solve:
   \[
   m_0^d=m_0^c=5\text{ MW initially},
   \]
   so the immediate interval does not fully consume discharge or charge headroom.  
   **Source:** [Rec 3]

7. **Solve the optimisation over the rolling horizon**, but **implement only the first interval decision**. Then update realised SOC and repeat for the next interval.  
   **Source:** [Rec 5]

---

# 8. Recommended Initial Conservative Operating Settings

Per the report, the refined strategy should start with:

\[
w_E = 0
\]
\[
b_\rho = -33.67 \text{ \$/MWh}
\]
\[
E^{\text{target}} = 25 \text{ MWh}
\]
\[
\kappa_T = 60 \text{ \$/MWh}
\]
\[
m_0^d = 5 \text{ MW},\qquad m_0^c = 5 \text{ MW}
\]
\[
c^{\text{risk}} = 15 \text{ \$/MWh}
\]
\[
c^{\mathrm{deg,eff}} = 35 \text{ \$/MWh}.
\]

These settings are directly traceable to:
- **[Rec 1]**
- **[Rec 2]**
- **[Rec 3]**
- **[Rec 4]**
- with rolling implementation from **[Rec 5]**.

If you want, I can next convert this into a **clean “final model specification” format** suitable for a thesis/report section, with numbered equations and a compact table of “changed vs unchanged” items.
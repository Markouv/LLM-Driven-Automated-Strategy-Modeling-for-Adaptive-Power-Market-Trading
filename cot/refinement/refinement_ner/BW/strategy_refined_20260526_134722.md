# Refined Strategy Logic for Bayswater Power Station  
## Based strictly on Recommendations Rec 1–Rec 4

Below is the **complete refined optimization-based strategy**, written as a full decision logic while making **only the changes explicitly supported by the recommendation report**.  
For traceability, every modification is tagged with its source recommendation ID.

---

# 1. Refinement Overview

## 1.1 What changes

The recommendation report requires four changes:

- **[Rec 2]** Apply explicit bias correction to the energy price forecast before optimization.
- **[Rec 1]** Replace direct use of raw energy price forecast in the energy revenue objective with a **robust downside-aware internal valuation**.
- **[Rec 3]** Remove the hard in-model forecast-based energy clearing logic from the **core dispatch solve** and instead optimize physical dispatch first, then construct energy bids **ex post**.
- **[Rec 4]** Replace the single full-day deterministic solve with a **rolling-horizon optimization**.

## 1.2 What remains unchanged

The following parts of the original strategy are **unchanged** because the recommendations did not request modification:

- Unit physical operating limits, including:
  - minimum and maximum generation
  - ramp-rate limits
  - startup/shutdown logic
  - minimum up/down times
- FCAS bidding variables, FCAS technical feasibility constraints, and FCAS co-optimisation constraints
- Piecewise-linear variable cost representation
- Startup cost treatment
- Use of **point forecasts** as inputs; the strategy remains a point-forecast-based optimization, but with robust adjustment and rolling re-optimization rather than a single raw deterministic solve

This satisfies the **Minimal Modification Principle**.

---

# 2. Refined Strategy Structure

The refined strategy has two layers:

## Layer A: Core rolling optimization for physical dispatch and FCAS co-optimisation
At each rolling decision time, solve for:
- unit commitment
- self-dispatch / actual generation
- FCAS enablement

using a **bias-corrected and robustness-adjusted energy valuation** rather than raw forecast arbitrage.

## Layer B: Ex-post energy bid construction
After solving the physical dispatch problem, construct the actual energy bid bands:
- load-up prices and quantities
- load-down prices and quantities

from the optimized dispatch schedule using a monotone bid ladder rule around robust valuation / marginal cost, as recommended.

This directly implements **[Rec 3]**.

---

# 3. Updated Notation and Definitions

---

## 3.1 Sets and Indices

### Unchanged
- Unit set: \(\mathcal I=\{1,2,3,4\}\)
- Full-day trading interval set: \(\mathcal T=\{1,\dots,48\}\)
- FCAS band set: \(\mathcal Q=\{1,\dots,10\}\)
- FCAS service set: \(\mathcal F\), with raise and lower subsets unchanged

### Modified for rolling optimization — [Rec 4]
Introduce a rolling-horizon structure:

- \(\mathcal D=\{1,\dots,48\}\): all decision epochs in the day
- \(\mathcal H(d)\subseteq \mathcal T\): optimization horizon solved at decision epoch \(d\)

Recommended initial rolling settings from the report:
- re-optimization every 4 intervals
- forward horizon length 16 intervals

So if \(d\) is a re-optimization epoch,
\[
\mathcal H(d)=\{d,d+1,\dots,\min(d+15,48)\}.
\]

Define the set of re-optimization epochs:
\[
\mathcal R=\{1,5,9,\dots,45\}.
\]

---

## 3.2 Decision Variables

## 3.2.1 Energy dispatch variables in the core solve

### Retained
\[
Q^{\text{self}}_{i,t}\ge 0,\qquad u_{i,t}\in\{0,1\},\qquad v_{i,t}\in\{0,1\},\qquad w_{i,t}\in\{0,1\}.
\]

### Retained and used as core physical dispatch variable
\[
Q^E_{i,t}\ge 0 \qquad \text{actual scheduled generation of unit }i\text{ at interval }t.
\]

## 3.2.2 Energy bid variables

### Changed — [Rec 3]
The following variables are **removed from the core dispatch optimization** and become **ex-post bid-construction outputs**:

- \(p^{\text{load}}_{i,p}\)
- \(p^{\text{off}}_{i,p}\)
- \(q^{\text{load}}_{i,t,p}\)
- \(q^{\text{off}}_{i,t,p}\)
- \(\delta^{\text{load}}_{i,p}\)
- \(\delta^{\text{off}}_{i,p}\)
- \(\alpha^{\text{load}}_{i,t,p}\)
- \(\alpha^{\text{off}}_{i,t,p}\)

These are no longer endogenous optimization drivers in the physical solve.

## 3.2.3 FCAS variables

### Unchanged
- \(p^{\text{AS}}_{i,q,f}\)
- \(q^{\text{AS}}_{i,t,q,f}\)
- \(\alpha^{\text{AS}}_{i,t,q,f}\)
- \(Q^{\text{AS}}_{i,t,f}\)
- \(z_{i,t,f}\)

## 3.2.4 Variable cost variable

### Unchanged
\[
C^{\text{var,PWL}}_{i,t}
\]

---

# 4. Updated Parameters

---

## 4.1 Original forecast inputs

### Modified usage
Raw energy price forecast:
\[
\hat P^E_t
\]
still enters as an input, but no longer used directly in the objective or hard energy-clearing constraints.

FCAS forecast:
\[
\hat P^{\text{AS}}_{f,t}
\]
is **unchanged**.

---

## 4.2 New energy-price adjustment parameters

### [Rec 2] Bias correction parameters

Introduce:
- \(b_t\): energy-price bias correction term at interval \(t\)

Immediate implementation:
\[
b_t = 7.39 \qquad \forall t
\]
under pooled correction.

Preferred later implementation, also explicitly recommended:
\[
b_t=b_{h(t),\text{regime}}
\]
where \(h(t)\) denotes interval-of-day or regime class.

Define bias-corrected energy forecast:
\[
\hat P^{E,\text{adj}}_t=\hat P^E_t+b_t.
\]

### [Rec 1] Forecast uncertainty scale and robustness coefficient

Introduce:
- \(\sigma_t\): forecast error scale at interval \(t\)
- \(\lambda_{\text{rob}}\ge 0\): robustness coefficient

Immediate implementation:
\[
\sigma_t = 23.16 \qquad \forall t
\]
and recommended initial setting:
\[
\lambda_{\text{rob}}=0.5.
\]

### [Rec 1] Robust internal energy valuation

Define the conservative internal valuation:
\[
\tilde P^E_t=\max\left\{\underline P^{\text{MFP}},\ \hat P^E_t+b_t-\lambda_{\text{rob}}\sigma_t\right\}.
\]

This is the key replacement for direct deterministic arbitrage against raw \(\hat P^E_t\).

---

## 4.3 New bid-construction parameters

### [Rec 3]
Introduce ex-post bid ladder parameters:

- \(\Delta^{\text{lad}}_p\): ladder price offset for energy band \(p\)
- \(\theta_p\in[0,1]\): ladder quantity share for band \(p\)

with:
\[
\sum_{p\in\mathcal P}\theta_p=1,\qquad \theta_p\ge 0.
\]

These are used only in post-processing to map optimized dispatch into market bid bands.

---

## 4.4 Rolling optimization parameters

### [Rec 4]
Introduce:
- \(L^{\text{step}}=4\): re-optimization step size in intervals
- \(L^{\text{hor}}=16\): look-ahead horizon length in intervals

Also define carried state variables at each re-optimization epoch \(d\):
- prior commitment state \(u_{i,d-1}^{\text{fix}}\)
- prior dispatch \(Q^E_{i,d-1}^{\text{fix}}\)
- residual minimum up/down obligations carried from previous solves

These are necessary for executable rolling logic.

---

# 5. Refined Core Optimization Model

---

# 5.1 Objective Function

## Before
The original model maximized:
\[
\sum_{i,t}\Delta t\,\hat P^E_t LF_i Q^E_{i,t}
\]
plus FCAS revenue minus variable and startup costs.

## After

### [Rec 1] and [Rec 2]
Replace the raw energy forecast in the spot revenue term by the robust internal valuation:
\[
\tilde P^E_t=\max\left\{\underline P^{\text{MFP}},\ \hat P^E_t+b_t-\lambda_{\text{rob}}\sigma_t\right\}.
\]

The rolling-horizon objective at decision epoch \(d\in\mathcal R\) becomes:
\[
\max \ \Pi(d)
=
\sum_{i\in\mathcal I}\Bigg[
\underbrace{\Delta t\sum_{t\in\mathcal H(d)} \tilde P^E_t\,LF_i\,Q^E_{i,t}}_{\text{Energy value, robust and bias-corrected}}
+
\underbrace{\Delta t\sum_{t\in\mathcal H(d)}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}\,Q^{\text{AS}}_{i,t,f}}_{\text{FCAS revenue, unchanged}}
-
\underbrace{\sum_{t\in\mathcal H(d)} C^{\text{var,PWL}}_{i,t}}_{\text{Variable cost, unchanged}}
-
\underbrace{\sum_{t\in\mathcal H(d)} C^{\text{SU}}_i\,v_{i,t}}_{\text{Startup cost, unchanged}}
\Bigg].
\]

## Causal explanation
- **Why modified:** The report identifies direct optimization against raw \(\hat P^E_t\) as the main instability source.
- **What changed:** Raw forecast price in the energy revenue term is replaced by a conservative valuation with explicit bias correction and uncertainty discount.
- **Expected effect:** Lower sensitivity to invalid energy-price forecasts; reduced commitment and dispatch overreaction.

Source: **[Rec 1], [Rec 2]**

---

# 5.2 Constraints in the Core Optimization

---

## 5.2.1 Energy bid-clearing constraints

### Before
The model included:
- energy-band mutual exclusivity
- 10-band shared limit
- band activation
- binary acceptance
- hard price-clearing constraints C3c/C3d linking acceptance to \(\hat P^E_t\)

### After

### [Rec 3] Core change
The following constraints are **removed from the core dispatch optimization**:

- C1 Price Band Mutual Exclusivity
- C2 Shared 10-Band Limit
- C3a Inactive Band Quantity Forced to Zero
- C3b Uncleared Band Quantity Forced to Zero
- C3c Load-up Price Clearing Condition
- C3d Load-down Price Clearing Condition
- C11 Load-up Price Monotonicity
- C12 Load-down Price Monotonicity and Range
- C13 Load-up Price Floor

These constraints are not deleted from the overall strategy; rather, they are no longer part of the physical dispatch solve and are replaced by ex-post bid construction logic.

## Causal explanation
- **Why modified:** The report identifies hard binary acceptance based on forecast thresholds as the central source of active-set instability.
- **What changed:** Physical dispatch is optimized without endogenous energy market acceptance binaries.
- **Expected effect:** Strong reduction in forecast-driven discontinuous dispatch flips.

Source: **[Rec 3]**

---

## 5.2.2 Energy dispatch balance logic

### Before
The original model defined:
\[
Q^{\text{load}}_{i,t}=\sum_p q^{\text{load}}_{i,t,p},\quad
Q^{\text{off}}_{i,t}=\sum_p q^{\text{off}}_{i,t,p},\quad
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t}.
\]

It also imposed:
\[
Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t}.
\]

### After — [Rec 3]
Since bid-band variables are no longer in the core solve, dispatch is represented directly by \(Q^E_{i,t}\).

The physical operating bounds remain:
\[
\underline Q^E_i\,u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,\ t\in\mathcal H(d).
\]

The self-dispatch variable remains, but its role in the core solve is unchanged only where needed operationally:
\[
\underline Q^E_i\,u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,\ t\in\mathcal H(d).
\]

No hard equality between \(Q^{\text{self}}_{i,t}\) and ex-ante load-down quantities is imposed in the core solve, because load-down bands are now post-processed rather than solved endogenously.

## Causal explanation
- **Why modified:** The original dispatch decomposition depended on endogenous energy clearing variables that are removed from the core solve.
- **What changed:** \(Q^E_{i,t}\) becomes the direct generation decision.
- **Expected effect:** Cleaner and more robust physical scheduling.

Source: **[Rec 3]**

---

## 5.2.3 Ramp-rate constraints

### Unchanged
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30,\qquad \forall i,\ t\in\mathcal H(d),\ t>d
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30,\qquad \forall i,\ t\in\mathcal H(d),\ t>d
\]

At the first interval of each rolling solve, the previous fixed dispatch is used:
\[
Q^E_{i,d}-Q^{E,\text{fix}}_{i,d-1}\le R^{\text{up}}_i\cdot 30,
\]
\[
Q^{E,\text{fix}}_{i,d-1}-Q^E_{i,d}\le R^{\text{dn}}_i\cdot 30.
\]

### Causal explanation
- **Why modified:** Only to support rolling state carry-over.
- **What changed:** The first interval references prior fixed dispatch from the previous solve.
- **Expected effect:** Feasible rolling implementation.

Source: **[Rec 4]**

---

## 5.2.4 Unit commitment logic

### Mostly unchanged, with rolling carry-over — [Rec 4]

For \(t\in\mathcal H(d)\):
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1}.
\]

For the first horizon interval:
\[
v_{i,d}-w_{i,d}=u_{i,d}-u^{\text{fix}}_{i,d-1}.
\]

Mutual exclusivity remains unchanged:
\[
v_{i,t}+w_{i,t}\le 1.
\]

Minimum up time remains unchanged in form:
\[
\sum_{s=\max(d,\, t-MUT_i+1)}^{t} v_{i,s} + \Gamma^{\text{up}}_{i,t}(d)\le u_{i,t},
\]
where \(\Gamma^{\text{up}}_{i,t}(d)\) is a fixed carry-over term representing startup decisions before epoch \(d\) whose up-time obligation is still active.

Minimum down time remains unchanged in form:
\[
\sum_{s=\max(d,\, t-MDT_i+1)}^{t} w_{i,s} + \Gamma^{\text{dn}}_{i,t}(d)\le 1-u_{i,t},
\]
where \(\Gamma^{\text{dn}}_{i,t}(d)\) is the carried residual down-time obligation.

## Causal explanation
- **Why modified:** The report requires rolling optimization; commitment constraints must therefore include state carry-over.
- **What changed:** Only the initialization and carry-over treatment.
- **Expected effect:** Commitment decisions become adaptive over time while preserving operational consistency.

Source: **[Rec 4]**

---

## 5.2.5 FCAS constraints

### Unchanged
All FCAS-related constraints remain unchanged:

- FCAS enablement price monotonicity
- FCAS response capability upper bound
- FCAS enablement limit constraints
- response-time-implied ramp capability constraints
- raise headroom constraint
- lower footroom constraint
- FCAS band-clearing constraints using \(\hat P^{\text{AS}}_{f,t}\)

Formally, these remain exactly as in the original model, now applied on each rolling horizon \(\mathcal H(d)\).

## Causal explanation
- **Why unchanged:** The recommendation report explicitly attributes instability to energy-price forecast \(\hat P^E_t\), not FCAS forecasts.
- **Expected effect:** FCAS co-optimization capability is preserved.

Source: **unchanged**

---

## 5.2.6 PWL variable cost constraints

### Unchanged
The PWL approximation remains:
\[
C^{\text{var,PWL}}_{i,t}=\text{PWL}\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^{K}\right).
\]

Breakpoints and cost definitions are unchanged.

Source: **unchanged**

---

# 6. Rolling-Horizon Decision Flow

This section makes the refined strategy **complete and executable**.

### [Rec 4]

For each re-optimization epoch \(d\in\mathcal R=\{1,5,9,\dots,45\}\):

## Step 1: Build adjusted and robust energy valuation
For all \(t\in\mathcal H(d)\),
\[
\hat P^{E,\text{adj}}_t=\hat P^E_t+b_t
\]
\[
\tilde P^E_t=\max\left\{\underline P^{\text{MFP}},\ \hat P^{E,\text{adj}}_t-\lambda_{\text{rob}}\sigma_t\right\}.
\]

Immediate default:
\[
b_t=7.39,\qquad \sigma_t=23.16,\qquad \lambda_{\text{rob}}=0.5.
\]

Sources: **[Rec 2], [Rec 1]**

## Step 2: Solve the core dispatch-and-FCAS optimization
Over \(t\in\mathcal H(d)\), optimize:
- \(u_{i,t},v_{i,t},w_{i,t}\)
- \(Q^E_{i,t},Q^{\text{self}}_{i,t}\)
- FCAS variables

subject to:
- unit operating constraints
- ramp limits
- commitment constraints with carry-over
- FCAS feasibility and sharing constraints

using the refined objective in Section 5.1.

## Step 3: Fix only the first \(L^{\text{step}}=4\) intervals
Implement the first four intervals of the solution:
\[
t=d,d+1,d+2,d+3.
\]

These become fixed operational decisions and state inputs for the next re-optimization epoch.

## Step 4: Advance to next epoch and repeat
At epoch \(d+4\), update:
- latest forecast vector
- latest carried states
- residual minimum up/down obligations

and re-solve over a fresh 16-interval horizon.

## Causal explanation
- **Why modified:** The report identifies serial correlation and heavy-tail path risk as incompatible with a single 48-interval deterministic solve.
- **What changed:** Optimization becomes adaptive.
- **Expected effect:** Reduced lock-in to poor day-ahead commitment trajectories.

Source: **[Rec 4]**

---

# 7. Ex-Post Energy Bid Construction Logic

This replaces the old endogenous energy bid-clearing architecture in the core model.

### [Rec 3]

After obtaining optimized \(Q^{E*}_{i,t}\) and commitment \(u^*_{i,t}\), construct energy bids for each unit \(i\) and interval \(t\).

---

## 7.1 Dispatch target to be represented in bids

Define optimized physical dispatch:
\[
Q^{E*}_{i,t}.
\]

Define upward dispatchable volume:
\[
Q^{\uparrow}_{i,t}=\max\{0,\overline Q^E_i u^*_{i,t}-Q^{E*}_{i,t}\}.
\]

Define downward rebid / withdrawal representation volume:
\[
Q^{\downarrow}_{i,t}=Q^{E*}_{i,t}.
\]

---

## 7.2 Quantity ladder construction

For each band \(p\in\mathcal P\), define:
\[
q^{\text{load}}_{i,t,p}=\theta_p\,Q^{\uparrow}_{i,t},
\qquad
q^{\text{off}}_{i,t,p}=\theta_p\,Q^{\downarrow}_{i,t},
\]
with:
\[
\sum_{p\in\mathcal P}\theta_p=1,\qquad \theta_p\ge 0.
\]

This satisfies the recommendation that ladder quantity shares be monotone and sum to the target quantity.

Source: **[Rec 3]**

---

## 7.3 Price ladder construction

The report recommends constructing monotone bid ladders around robust marginal cost / price quantiles.  
To remain strictly within the recommendation scope, define for each band \(p\):

### Load-up prices
\[
p^{\text{load}}_{i,t,p}= \max\{c^{\text{MC}}_i(Q^{E*}_{i,t}),\ \tilde P^E_t\}\cdot LF_i + \Delta^{\text{lad}}_p
\]

with monotonicity requirement:
\[
\Delta^{\text{lad}}_{p+1}\ge \Delta^{\text{lad}}_p.
\]

### Load-down prices
\[
p^{\text{off}}_{i,t,p}= \min\{-10^{-6},\ \tilde P^E_t\cdot LF_i - \Delta^{\text{lad}}_p\}.
\]

and the ladder is ordered so that:
\[
p^{\text{off}}_{i,t,p+1}\ge p^{\text{off}}_{i,t,p}.
\]

If necessary for compliance, the 10-band total limit remains satisfied by construction because only 10 bands are created.

## Causal explanation
- **Why modified:** Energy bidding is no longer determined through in-model acceptance binaries.
- **What changed:** Bids are reconstructed after physical optimization using monotone ladders anchored to robust valuation and marginal cost.
- **Expected effect:** Much lower active-set fragility while still producing market-submittable bids.

Source: **[Rec 3]**

---

# 8. Complete Refined Objective and Constraint Set

For clarity, the production strategy is now:

---

## 8.1 Core rolling optimization problem at epoch \(d\in\mathcal R\)

\[
\max \ \Pi(d)
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t\in\mathcal H(d)} \tilde P^E_t LF_i Q^E_{i,t}
+
\Delta t\sum_{t\in\mathcal H(d)}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-
\sum_{t\in\mathcal H(d)} C^{\text{var,PWL}}_{i,t}
-
\sum_{t\in\mathcal H(d)} C^{\text{SU}}_i v_{i,t}
\Bigg]
\]
subject to:

### Energy valuation definitions
\[
\hat P^{E,\text{adj}}_t=\hat P^E_t+b_t
\]
\[
\tilde P^E_t=\max\{\underline P^{\text{MFP}},\hat P^{E,\text{adj}}_t-\lambda_{\text{rob}}\sigma_t\}
\qquad \forall t\in\mathcal H(d)
\]

### Generation bounds
\[
\underline Q^E_i u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t}
\qquad \forall i,\ t\in\mathcal H(d)
\]

### Self-dispatch bounds
\[
\underline Q^E_i u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i u_{i,t}
\qquad \forall i,\ t\in\mathcal H(d)
\]

### Ramp constraints
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30
\qquad \forall i,\ t\in\mathcal H(d),\ t>d
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30
\qquad \forall i,\ t\in\mathcal H(d),\ t>d
\]

First interval:
\[
Q^E_{i,d}-Q^{E,\text{fix}}_{i,d-1}\le R^{\text{up}}_i\cdot 30
\]
\[
Q^{E,\text{fix}}_{i,d-1}-Q^E_{i,d}\le R^{\text{dn}}_i\cdot 30
\]

### Startup/shutdown logic
\[
v_{i,d}-w_{i,d}=u_{i,d}-u^{\text{fix}}_{i,d-1}
\]
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1}
\qquad \forall t\in\mathcal H(d),\ t>d
\]
\[
v_{i,t}+w_{i,t}\le 1
\qquad \forall i,t\in\mathcal H(d)
\]

### Minimum up/down times with carry-over
\[
\sum_{s=\max(d,t-MUT_i+1)}^{t} v_{i,s}+\Gamma^{\text{up}}_{i,t}(d)\le u_{i,t}
\qquad \forall i,t\in\mathcal H(d)
\]
\[
\sum_{s=\max(d,t-MDT_i+1)}^{t} w_{i,s}+\Gamma^{\text{dn}}_{i,t}(d)\le 1-u_{i,t}
\qquad \forall i,t\in\mathcal H(d)
\]

### FCAS constraints
All original FCAS constraints C5e, C5f, C19, C21, C22, C23, C24, C25 remain **unchanged**, applied over \(t\in\mathcal H(d)\).

### Variable cost PWL
\[
C^{\text{var,PWL}}_{i,t}=\text{PWL}\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^{K}\right)
\qquad \forall i,t\in\mathcal H(d).
\]

---

# 9. Comparison: Before vs After

---

## 9.1 Energy-price signal treatment

### Before
Raw \(\hat P^E_t\) was used directly in:
- energy revenue objective
- load-up and load-down price-clearing constraints

### After
- **[Rec 2]** first bias-correct:
  \[
  \hat P^{E,\text{adj}}_t=\hat P^E_t+b_t
  \]
- **[Rec 1]** then apply downside robustness:
  \[
  \tilde P^E_t=\max\{\underline P^{\text{MFP}},\hat P^E_t+b_t-\lambda_{\text{rob}}\sigma_t\}
  \]
- use \(\tilde P^E_t\) only as an **internal valuation** in the objective

### Effect
Reduces systematic under-valuation and overreaction to noisy arbitrage signals.

---

## 9.2 Energy-clearing mechanism

### Before
Endogenous binary acceptance variables \(\alpha^{\text{load}},\alpha^{\text{off}}\) were driven by forecast-price thresholds.

### After
- **[Rec 3]** remove hard forecast-based energy clearing from the core solve
- optimize dispatch directly
- reconstruct market bid bands ex post

### Effect
Removes the most brittle forecast-threshold discontinuity.

---

## 9.3 Solve architecture

### Before
One deterministic 48-interval solve.

### After
- **[Rec 4]** rolling optimization:
  - solve every 4 intervals
  - over a 16-interval forward horizon
  - carry forward state and residual MUT/MDT obligations

### Effect
Improves robustness to serially correlated and clustered forecast errors.

---

## 9.4 FCAS treatment

### Before
FCAS optimized jointly with energy.

### After
**Unchanged**.

### Effect
Preserves FCAS value capture while targeting the actual source of instability.

---

# 10. Final Refined Strategy Summary

The refined strategy is:

1. **At each rolling decision epoch** \(d=1,5,9,\dots,45\), take the latest point forecasts.
2. **Bias-correct** the energy-price forecast:
   \[
   \hat P^{E,\text{adj}}_t=\hat P^E_t+b_t
   \]
   with immediate pooled default \(b_t=7.39\).  
   Source: **[Rec 2]**
3. **Convert the adjusted forecast into a conservative internal energy valuation**:
   \[
   \tilde P^E_t=\max\{\underline P^{\text{MFP}},\hat P^{E,\text{adj}}_t-\lambda_{\text{rob}}\sigma_t\}
   \]
   with immediate defaults \(\sigma_t=23.16,\ \lambda_{\text{rob}}=0.5\).  
   Source: **[Rec 1]**
4. **Solve a rolling-horizon co-optimization** of:
   - unit commitment
   - generation dispatch
   - FCAS enablement  
   over the next 16 intervals, implementing only the first 4.  
   Source: **[Rec 4]**
5. In the core solve, **do not use endogenous hard energy-clearing binaries tied to forecast price**.  
   Source: **[Rec 3]**
6. **After solving**, construct the actual energy bid bands ex post from the optimized dispatch target using monotone price and quantity ladders anchored to:
   - robust internal valuation \(\tilde P^E_t\)
   - marginal cost \(c_i^{\text{MC}}(\cdot)\).  
   Source: **[Rec 3]**
7. Keep all **FCAS logic unchanged** unless future recommendations explicitly require otherwise.

---

If you want, I can next rewrite this into a **formal model document format** with sections titled exactly:
- “Updated symbol definitions”
- “Updated objective”
- “Updated constraints”
- “Traceability table by recommendation ID”.
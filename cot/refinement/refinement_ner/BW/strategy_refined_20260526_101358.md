# Refined Strategy Logic for Bayswater Multi-Unit Joint Bidding Model

Below is the **refined complete strategy logic** obtained by applying the recommendation report **strictly and minimally**, with each modification explicitly traced to its source recommendation ID.

---

# 1. Refinement Summary

## 1.1 Core structural changes

### Change A — remove direct forecast-price arbitrage from the energy objective  
**Source:** **[Rec 1]**  
**Why:** The report identifies \(\hat P^E_t\) as `INVALID` and the dominant sensitivity source. Using it directly in the energy revenue objective causes systematic under-commitment and under-dispatch.  
**What changes:** Replace the original forecast-driven spot revenue term
\[
\Delta t \sum_{i,t} \hat P^E_t \, LF_i \, Q^E_{i,t}
\]
with a **robust energy-value proxy**
\[
\Delta t \sum_{i,t} V^{E,\text{robust}}_{i,t}\, Q^E_{i,t},
\]
where \(V^{E,\text{robust}}_{i,t}\) is not the raw energy price forecast.  
**Expected effect:** Dispatch and commitment are no longer ranked by an invalid price forecast; the objective becomes robustness-first rather than speculative.

---

### Change B — remove endogenous forecast-clearing binaries for energy  
**Source:** **[Rec 2]**  
**Why:** Constraints C3c/C3d create binary threshold instability because the model both sets bids and clears them against the same biased forecast.  
**What changes:** Remove:
- energy clearing binaries \(\alpha^{\text{load}}_{i,t,p}, \alpha^{\text{off}}_{i,t,p}\),
- forecast-based energy price-clearing constraints C3c/C3d,
- energy quantity-to-acceptance couplings tied to those binaries.

The optimization now determines only the **physical energy dispatch target** \(Q^E_{i,t}\) and the associated unit commitment decisions.  
**Expected effect:** Eliminates the major discontinuous transmission channel from forecast error to dispatch collapse.

---

### Change C — retain bias-corrected energy forecast only where forecast price is still used  
**Source:** **[Rec 3]**  
**Why:** The report recommends a temporary correction wherever \(\hat P^E_t\) remains in use.  
**What changes:** Define the corrected forecast
\[
\tilde P^E_t = \hat P^E_t + b^{E} + m^{E},
\]
with initial values
\[
b^{E}=34.9\ \text{\$/MWh}, \qquad m^{E}=10.0\ \text{\$/MWh}.
\]
Because [Rec 1] and [Rec 2] remove \(\hat P^E_t\) from the core energy objective and from C3c/C3d, this corrected forecast is used **only in residual modules outside the core optimization**, namely post-processing of energy bids if a forecast anchor is retained there.  
**Expected effect:** Reduces first-order downward bias in any remaining forecast-linked bid construction.

---

### Change D — upgrade from deterministic single-path optimization to rolling robust optimization  
**Source:** **[Rec 4]**  
**Why:** The report shows heavy-tail, non-normal, serially correlated forecast error; a single-path solve is structurally brittle.  
**What changes:** Replace the single deterministic solve with a **multi-scenario rolling robust formulation** over energy-value scenarios.  
**Expected effect:** Commitment and dispatch become less sensitive to one mis-specified path and more stable across adverse and upside conditions.

---

## 1.2 Explicit unchanged components

The following parts are **unchanged**, because the recommendations do not request their removal or redesign:

- Unit set \(\mathcal I\), interval set \(\mathcal T\), FCAS service set \(\mathcal F\)
- Unit commitment variables \(u_{i,t}, v_{i,t}, w_{i,t}\)
- FCAS bidding variables \(p^{\text{AS}}_{i,q,f}, q^{\text{AS}}_{i,t,q,f}\)
- FCAS clearing binaries \(\alpha^{\text{AS}}_{i,t,q,f}\)
- Physical generation bounds
- Ramp constraints
- Minimum up/down time constraints
- FCAS technical feasibility constraints
- FCAS co-optimisation sharing constraints
- PWL variable cost construction
- Startup cost structure
- Point-forecast form for FCAS prices \(\hat P^{\text{AS}}_{f,t}\)

---

# 2. Refined Model Structure

---

## 2.1 Sets and Indices

### Unchanged sets
\[
\mathcal I=\{1,2,3,4\},\qquad
\mathcal T=\{1,\dots,48\},\qquad
\mathcal Q=\{1,\dots,10\},\qquad
\mathcal F
\]
with \(\mathcal F^{\text{raise}}\) and \(\mathcal F^{\text{lower}}\) unchanged.

### New scenario set  
**Source:** **[Rec 4]**
\[
\Omega=\{1,\dots,S\}
\]
where \(S\) is the number of robust energy-value scenarios. The recommendation gives the initial value
\[
S=3.
\]

Interpretation:
- \(\omega=\text{base}\): bias-corrected base scenario
- \(\omega=\text{low}\): adverse low-price scenario
- \(\omega=\text{high}\): upside scenario

---

## 2.2 Decision Variables

## 2.2.1 Energy-side variables

### Removed variables  
**Source:** **[Rec 2]**
The following variables are removed from the optimization model:
\[
\alpha^{\text{load}}_{i,t,p},\qquad
\alpha^{\text{off}}_{i,t,p}.
\]

These were previously used for endogenous forecast-based self-clearing of energy bids.

---

### Retained / simplified physical dispatch variable
To make the model complete after removing endogenous energy-clearing logic, the core energy production variable is the physical dispatch target:
\[
Q^E_{i,t,\omega}\ge 0
\]
= physical dispatched output of unit \(i\) at interval \(t\) under scenario \(\omega\).

This variable is the scenario-specific energy dispatch level used in the rolling robust optimization.  
**Source:** **[Rec 4]**

---

### Removed dependence on load-up/load-down cleared quantities inside optimization  
**Source:** **[Rec 2]**

The variables
\[
q^{\text{load}}_{i,t,p},\quad q^{\text{off}}_{i,t,p},\quad Q^{\text{self}}_{i,t},\quad
Q^{\text{load}}_{i,t},\quad Q^{\text{off}}_{i,t}
\]
are no longer needed as optimization state variables for determining physical dispatch, because energy bid construction is moved outside the optimization.

To remain faithful to [Rec 2], the optimization no longer solves endogenous energy bid clearing. It solves for dispatch targets only.

---

## 2.2.2 Unit commitment variables

### Unchanged decision variables
\[
u_{i,t}\in\{0,1\},\qquad
v_{i,t}\in\{0,1\},\qquad
w_{i,t}\in\{0,1\}.
\]

These remain first-stage rolling-horizon decisions.  
**Source:** unchanged.

---

## 2.2.3 FCAS variables

### Unchanged variables
\[
p^{\text{AS}}_{i,q,f},\qquad
q^{\text{AS}}_{i,t,q,f,\omega},\qquad
\alpha^{\text{AS}}_{i,t,q,f,\omega},\qquad
Q^{\text{AS}}_{i,t,f,\omega},\qquad
z_{i,t,f,\omega}.
\]

Because the model is now scenario-based, FCAS quantities and FCAS clearing states are indexed by scenario \(\omega\).  
**Source:** **[Rec 4]** for scenario extension; FCAS logic itself unchanged.

---

## 2.2.4 Cost variables

### Unchanged in role, scenario-indexed for robust solve
\[
C^{\text{var,PWL}}_{i,t,\omega}
\]
= PWL approximation of variable cost for unit \(i\), interval \(t\), scenario \(\omega\).

**Source:** **[Rec 4]** adds scenario structure; PWL logic itself unchanged.

---

## 2.2.5 Robust optimization auxiliary variables

### New scenario profit variable  
**Source:** **[Rec 4]**
\[
\Pi_\omega \in \mathbb R
\]
= operating profit in scenario \(\omega\).

### New worst-case profit variable  
For the max–min robust form recommended as the simpler robust version:
\[
\eta \in \mathbb R
\]
= guaranteed minimum scenario profit.

---

# 3. Parameters

## 3.1 Original forecast inputs

### FCAS forecast input unchanged
\[
\hat P^{\text{AS}}_{f,t}
\]
remains the FCAS point forecast input.  
**Source:** unchanged.

### Raw energy price forecast retained only as auxiliary input
\[
\hat P^E_t
\]
is retained as an input datum but **no longer used directly in the core objective or energy-clearing constraints**.  
**Source:** **[Rec 1], [Rec 2]**

---

## 3.2 New/updated energy-price preprocessing parameters

### Bias correction and uplift parameters  
**Source:** **[Rec 3]**
\[
b^E = 34.9 \ \text{\$/MWh}, \qquad
m^E = 10.0 \ \text{\$/MWh}.
\]

Define the corrected forecast:
\[
\tilde P^E_t = \hat P^E_t + b^E + m^E.
\]

This corrected forecast is only used in any residual post-processing module that still references an energy forecast anchor.

---

## 3.3 Robust energy-value parameters

### New robust energy-value proxy  
**Source:** **[Rec 1]**
\[
V^{E,\text{robust}}_{i,t,\omega} \quad (\text{\$/MWh})
\]
= robust energy value coefficient for unit \(i\), interval \(t\), scenario \(\omega\).

Per [Rec 1], this coefficient is based on **cost recovery / minimum acceptable contribution margin rather than raw \(\hat P^E_t\)**.

A complete natural-language definition consistent with the recommendation is:
\[
V^{E,\text{robust}}_{i,t,\omega}
=
\max\{c^{\text{MC}}_{i,\min},\ \bar V^{E}_{t,\omega}\} - \rho^E
\]
or, more generally, any fixed robust proxy supplied exogenously to the optimization, where:

- \(\bar V^{E}_{t,\omega}\): scenario-level robust energy value anchor,
- \(\rho^E\): conservative risk penalty.

The model requires these values as input parameters rather than deriving them from raw \(\hat P^E_t\) inside the objective.

### New risk-penalty parameter  
**Source:** **[Rec 1]**
\[
\rho^E \in [15,25] \ \text{\$/MWh}
\]
= conservative energy risk penalty.

---

## 3.4 Robust scenario parameters

### Scenario probabilities  
**Source:** **[Rec 4]**
\[
\pi_\omega \ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1.
\]

Although [Rec 4] mentions both CVaR and max–min forms, it also explicitly presents the simpler robust form
\[
\max \min_{\omega\in\Omega}\Pi_\omega.
\]
To keep the refined logic minimal and complete, the executable model below adopts the **max–min robust form**. Scenario probabilities may still be maintained for monitoring or later extension.

### Scenario construction inputs  
**Source:** **[Rec 4]**
Scenarios are built from report statistics:
- lower-tail shift from \(P5=-79.98\),
- central correction from \(MBE=-34.90\),
- upper-tail shift from \(P95=5.58\).

These define the exogenous scenario inputs used to generate \(V^{E,\text{robust}}_{i,t,\omega}\) or any residual corrected bid anchor.

### Rolling horizon parameter  
**Source:** **[Rec 4]**
\[
H^{\text{roll}} = 4 \text{ intervals}.
\]

The model is re-solved every 4 trading intervals on a rolling basis.

---

## 3.5 Unchanged parameters

All unit physical parameters, startup costs, market price cap/floor, FCAS technical parameters, \(\Delta t\), \(M\), \(K\), and the cubic heat-rate coefficients remain **unchanged**, except that the energy market floor/cap are no longer used inside endogenous energy-clearing constraints because those constraints are removed.  
**Source:** unchanged unless noted above.

---

# 4. Refined Objective Function

---

## 4.1 Original objective term replaced

### Before
The original model maximized
\[
\Pi =
\sum_i\Bigg[
\underbrace{\Delta t\sum_t \hat P^E_t LF_i Q^E_{i,t}}_{\text{Spot revenue}}
+
\underbrace{\Delta t\sum_{t,f}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}}_{\text{FCAS revenue}}
-
\underbrace{\sum_t C^{\text{var,PWL}}_{i,t}}_{\text{Variable cost}}
-
\underbrace{\sum_t C^{SU}_i v_{i,t}}_{\text{Startup cost}}
\Bigg].
\]

### After  
**Source:** **[Rec 1]** and **[Rec 4]**

For each scenario \(\omega\),
\[
\Pi_\omega
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t\in\mathcal T} V^{E,\text{robust}}_{i,t,\omega}\, Q^E_{i,t,\omega}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}\, Q^{\text{AS}}_{i,t,f,\omega}
-
\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t,\omega}
-
\sum_{t\in\mathcal T} C^{SU}_i v_{i,t}
\Bigg].
\]

The robust optimization objective is
\[
\max \eta
\]
subject to
\[
\eta \le \Pi_\omega,\qquad \forall \omega\in\Omega.
\]

This is equivalent to
\[
\max \min_{\omega\in\Omega}\Pi_\omega.
\]

---

## 4.2 Causal interpretation of the change

- **Why modified:** Raw \(\hat P^E_t\) is invalid and should not rank core commitment/dispatch decisions.  
- **What changed:** The direct arbitrage term is replaced by a robust energy-value proxy and the optimization becomes scenario-robust.  
- **Expected effect:** The model seeks dispatch plans that remain acceptable under multiple plausible value paths instead of maximizing exposure to one unreliable forecast.

---

# 5. Refined Constraint Set

---

## 5.1 Energy bidding structure constraints

## 5.1.1 Constraints removed from the optimization

### Removed: energy price-band self-clearing logic  
**Source:** **[Rec 2]**

The following original constraints are deleted from the optimization model:

- C3b uncleared energy band quantity forced to zero
- C3c load-up price clearing condition
- C3d load-down price clearing condition

That is, the following are removed:
\[
q^{\text{load}}_{i,t,p} \le \overline Q^E_i \alpha^{\text{load}}_{i,t,p},
\]
\[
q^{\text{off}}_{i,t,p} \le \overline Q^E_i \alpha^{\text{off}}_{i,t,p},
\]
\[
p^{\text{load}}_{i,p} \le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p}),
\]
\[
p^{\text{off}}_{i,p} \le \hat P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p}).
\]

### Reason for deletion
These are the exact forecast-clearing binaries and couplings identified as structurally brittle in [Rec 2].

---

## 5.1.2 Energy bid-band constraints no longer part of core optimization

### Changed role of C1, C2, C3a, C7, C8, C11, C12, C13  
**Source:** **[Rec 2]**

These original constraints related to endogenous energy bid-band construction are **removed from the core optimization model** and transferred to the **deterministic post-processing bid-construction step** after the dispatch solve.

This includes:
- C1 Price band mutual exclusivity
- C2 Shared 10-band limit
- C3a inactive-band quantity forced to zero
- C7 load-up quantity upper bound
- C8 load-down quantity equals SDL
- C11 load-up price monotonicity
- C12 load-down price monotonicity and range
- C13 load-up price floor

### Why this is valid
[Rec 2] explicitly requires that the optimizer no longer choose and clear energy bids endogenously, and that bid construction be moved outside the optimization.

### Unchanged compliance requirement
The final submitted energy bids must still satisfy all NEM bid-format and monotonicity rules, but now this is enforced in the post-processing rule-based bid-construction step, not in the dispatch optimization.

---

## 5.1.3 New core physical energy constraints

### Physical generation bounds  
**Source:** unchanged in physical content; adapted under **[Rec 2]** and **[Rec 4]**
\[
\underline Q^E_i\, u_{i,t}
\le
Q^E_{i,t,\omega}
\le
\overline Q^E_i\, u_{i,t},
\qquad \forall i,t,\omega.
\]

This replaces the former indirect linkage through load-up/load-down clearing quantities.

---

## 5.2 Unit physical operation constraints

### Ramp-up  
**Unchanged in physical logic; scenario-indexed under [Rec 4]**
\[
Q^E_{i,t,\omega} - Q^E_{i,t-1,\omega}
\le
R_i^{\text{up}}\cdot 30,
\qquad \forall i,\ t\ge 2,\ \omega.
\]

### Ramp-down  
\[
Q^E_{i,t-1,\omega} - Q^E_{i,t,\omega}
\le
R_i^{\text{dn}}\cdot 30,
\qquad \forall i,\ t\ge 2,\ \omega.
\]

### Interpretation
Physical ramp feasibility remains unchanged. Only the source of dispatch determination changes.

---

## 5.3 Unit commitment constraints

These constraints are **unchanged in logic** and remain shared across scenarios as first-stage robust decisions.

### Startup/shutdown logic
\[
v_{i,t} - w_{i,t} = u_{i,t} - u_{i,t-1},
\qquad \forall i,t,\quad (u_{i,0}=1).
\]

### Startup/shutdown mutual exclusivity
\[
v_{i,t} + w_{i,t} \le 1,\qquad \forall i,t.
\]

### Minimum up time
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},
\qquad \forall i,t.
\]

### Minimum down time
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},
\qquad \forall i,t.
\]

---

## 5.4 FCAS constraints

All FCAS logic is **unchanged in economic structure**, but indexed by scenario \(\omega\) where dispatch-dependent.

### FCAS price monotonicity  
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},
\qquad \forall i,q\in\{1,\dots,9\},f.
\]

### FCAS band quantity definition
\[
Q^{\text{AS}}_{i,t,f,\omega}
=
\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f,\omega},
\qquad \forall i,t,f,\omega.
\]

### FCAS uncleared quantity forced to zero  
\[
q^{\text{AS}}_{i,t,q,f,\omega}
\le
\overline Q^E_i \alpha^{\text{AS}}_{i,t,q,f,\omega},
\qquad \forall i,t,q,f,\omega.
\]

### FCAS price clearing condition  
\[
p^{\text{AS}}_{i,q,f}
\le
\hat P^{\text{AS}}_{f,t}
+
M\bigl(1-\alpha^{\text{AS}}_{i,t,q,f,\omega}\bigr),
\qquad \forall i,t,q,f,\omega.
\]

### FCAS response capability upper bound  
\[
Q^{\text{AS}}_{i,t,f,\omega}
\le
\overline R_{i,f} u_{i,t},
\qquad \forall i,t,f,\omega.
\]

### FCAS enablement limits  
\[
Q^E_{i,t,\omega}\ge Q^{\text{en,min}}_{i,f} - M(1-z_{i,t,f,\omega}),
\qquad \forall i,t,f,\omega,
\]
\[
Q^E_{i,t,\omega}\le Q^{\text{en,max}}_{i,f} + M(1-z_{i,t,f,\omega}),
\qquad \forall i,t,f,\omega,
\]
\[
Q^{\text{AS}}_{i,t,f,\omega}\le M z_{i,t,f,\omega},
\qquad \forall i,t,f,\omega.
\]

### Response-time-implied ramp capability  
For raise services:
\[
Q^{\text{AS}}_{i,t,f,\omega}\le R_i^{\text{up}}\tau_{i,f},
\qquad \forall i,t,\omega,\ f\in\mathcal F^{\text{raise}}.
\]

For lower services:
\[
Q^{\text{AS}}_{i,t,f,\omega}\le R_i^{\text{dn}}\tau_{i,f},
\qquad \forall i,t,\omega,\ f\in\mathcal F^{\text{lower}}.
\]

### Co-optimisation sharing constraints  
Raise headroom:
\[
Q^E_{i,t,\omega}
+
\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f,\omega}
\le
\overline Q^E_i u_{i,t},
\qquad \forall i,t,\omega.
\]

Lower footroom:
\[
Q^E_{i,t,\omega}
-
\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f,\omega}
\ge
\underline Q^E_i u_{i,t},
\qquad \forall i,t,\omega.
\]

---

## 5.5 PWL variable cost

### Unchanged in form, scenario-indexed  
For breakpoints
\[
x_i^k=\frac{k}{K}\overline Q^E_i,\qquad k=0,\dots,K
\]
and cost values
\[
y_i^k
=
\Delta t \left[
\frac{c_i^{\text{fuel}}}{LF_i}
\left(a_i x_i^k + b_i (x_i^k)^2 + c_i (x_i^k)^3\right)
+ c_i^{\text{VOC}} x_i^k
\right],
\]
the PWL relation becomes
\[
C^{\text{var,PWL}}_{i,t,\omega}
=
\text{PWL}\!\left(Q^E_{i,t,\omega};\{x_i^k,y_i^k\}_{k=0}^K\right),
\qquad \forall i,t,\omega.
\]

---

## 5.6 Robust constraints

### Scenario profit definition  
**Source:** **[Rec 4]**
\[
\Pi_\omega
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_t V^{E,\text{robust}}_{i,t,\omega}Q^E_{i,t,\omega}
+
\Delta t\sum_t\sum_f \hat P^{AS}_{f,t}Q^{\text{AS}}_{i,t,f,\omega}
-
\sum_t C^{\text{var,PWL}}_{i,t,\omega}
-
\sum_t C^{SU}_i v_{i,t}
\Bigg],
\qquad \forall \omega.
\]

### Worst-case profit guarantee  
\[
\eta \le \Pi_\omega,\qquad \forall \omega\in\Omega.
\]

These constraints implement the robust objective
\[
\max \eta.
\]

---

# 6. Post-Processing Energy Bid Construction Rule

This step is required for completeness because [Rec 2] removes endogenous energy bid construction from the optimization.

## 6.1 Purpose
After solving the robust dispatch optimization, construct a NEM-compliant 10-band energy bid for each unit and interval from the optimized dispatch target.

**Source:** **[Rec 2]**

## 6.2 Inputs
For each unit \(i\) and interval \(t\), use:
- the implemented dispatch target \(Q^{E,*}_{i,t}\) from the rolling robust solve,
- the unit marginal cost curve \(c_i^{MC}(Q)\),
- a deterministic monotone band markup schedule,
- optionally the corrected forecast \(\tilde P^E_t\) if a forecast anchor is retained in bid construction,
- optional bid bias adder:
\[
a^{\text{bid}} = 35\ \text{\$/MWh}
\]
as recommended when any forecast anchor remains in bid construction.

## 6.3 New bid-construction parameter  
**Source:** **[Rec 2]**
\[
\mu_p^{\text{band}}
\]
= monotone marginal-cost adder for energy bid band \(p\), satisfying
\[
\mu_{p+1}^{\text{band}} \ge \mu_p^{\text{band}}.
\]

## 6.4 Rule-based band quantities
Let
\[
\sum_{p\in\mathcal P} q^{E,\text{bid}}_{i,t,p}=Q^{E,*}_{i,t}
\]
for the must-run / target-covered bands, with any remaining available capacity assigned to higher-price discretionary bands up to \(\overline Q_i^E\).

## 6.5 Rule-based band prices
For band \(p\),
\[
p^{E,\text{bid}}_{i,t,p}
=
c_i^{MC}\!\left(\bar Q_{i,t,p}\right)+\mu_p^{\text{band}}
\]
or, if a forecast anchor is still used in post-processing,
\[
p^{E,\text{bid}}_{i,t,p}
=
\max\left\{
c_i^{MC}\!\left(\bar Q_{i,t,p}\right)+\mu_p^{\text{band}},\
\tilde P^E_t + a^{\text{bid}}
\right\},
\]
subject to NEM monotonicity and band-count rules.

This step is outside the optimization and therefore does not reintroduce forecast-clearing binaries.

---

# 7. Rolling Solution Procedure

## 7.1 Rolling horizon
**Source:** **[Rec 4]**
Every
\[
H^{\text{roll}}=4
\]
intervals, solve the robust model over the remaining horizon (or over the planning window used operationally), then implement only the next 4 intervals of decisions.

## 7.2 Scenario construction
**Source:** **[Rec 4]**

At minimum use 3 scenarios:
1. **Base scenario**: bias-corrected central path
2. **Low-value scenario**: adverse lower-tail path
3. **High-value scenario**: upside path

These scenarios are generated from the report’s observed error structure and mapped into \(V^{E,\text{robust}}_{i,t,\omega}\).

## 7.3 Decision timing
- \(u_{i,t}, v_{i,t}, w_{i,t}\): robust commitment decisions shared across scenarios within the solve
- \(Q^E_{i,t,\omega}\), \(Q^{\text{AS}}_{i,t,f,\omega}\): scenario-dependent recourse variables inside the robust solve
- submitted energy bids: deterministic post-processed bids based on the implemented dispatch target

---

# 8. Comparative “Before vs After” Summary

## 8.1 Objective

### Before
\[
\max \left(
\text{forecast-based spot revenue}
+ \text{FCAS revenue}
- \text{variable cost}
- \text{startup cost}
\right)
\]

### After
\[
\max \min_{\omega\in\Omega}
\left(
\text{robust energy value}
+ \text{FCAS revenue}
- \text{variable cost}
- \text{startup cost}
\right)
\]

**Change source:** [Rec 1], [Rec 4]

---

## 8.2 Energy bid clearing

### Before
The optimization:
1. chose energy bid prices and quantities,
2. compared them with \(\hat P^E_t\),
3. activated binaries \(\alpha^{\text{load/off}}\),
4. forced uncleared quantities to zero.

### After
The optimization:
1. chooses only physical dispatch and commitment targets,
2. does **not** self-clear energy bids against forecast prices,
3. constructs NEM-compliant energy bids afterward using deterministic rules.

**Change source:** [Rec 2]

---

## 8.3 Use of \(\hat P^E_t\)

### Before
Used directly in:
- spot revenue objective,
- C3c/C3d energy-clearing constraints.

### After
No direct use in the core optimization for those purposes. If any residual price anchor remains in post-processing, use
\[
\tilde P^E_t=\hat P^E_t+34.9+10.0.
\]

**Change source:** [Rec 1], [Rec 2], [Rec 3]

---

## 8.4 Optimization paradigm

### Before
Single deterministic path.

### After
Rolling robust multi-scenario optimization with \(S=3\) initial scenarios and 4-interval re-optimization.

**Change source:** [Rec 4]

---

# 9. Complete Refined Strategy Logic

The complete executable trading logic is therefore:

1. **Input data**  
   Read unit parameters, FCAS price forecasts \(\hat P^{AS}_{f,t}\), raw energy forecast \(\hat P^E_t\), startup costs, ramp rates, technical limits, and initial unit states.

2. **Bias-correct residual energy forecast usage**  
   Compute
   \[
   \tilde P^E_t=\hat P^E_t+b^E+m^E,
   \quad b^E=34.9,\ m^E=10.0
   \]
   only for residual post-processing usage.  
   **Source:** [Rec 3]

3. **Build robust energy-value scenarios**  
   Construct \(\Omega=\{\text{base},\text{low},\text{high}\}\), and for each scenario generate \(V^{E,\text{robust}}_{i,t,\omega}\) as exogenous robust energy-value coefficients.  
   **Source:** [Rec 1], [Rec 4]

4. **Solve rolling robust physical co-optimization**  
   Every 4 intervals, solve:
   \[
   \max \eta
   \]
   subject to:
   - scenario profit lower bounds \(\eta\le\Pi_\omega\),
   - unit commitment constraints,
   - generation bounds,
   - ramp limits,
   - FCAS feasibility and co-optimisation constraints,
   - PWL variable cost constraints.

   The model chooses robust commitment and dispatch targets without endogenous energy bid self-clearing.  
   **Source:** [Rec 1], [Rec 2], [Rec 4]

5. **Implement near-term schedule**  
   Implement the next rolling block of commitment and dispatch decisions.

6. **Construct NEM-compliant energy bids outside the optimization**  
   Use optimized dispatch targets plus marginal costs and monotone bid markups to create the 10-band bid ladder. If any forecast anchor is retained here, use \(\tilde P^E_t\) and optional \(+35\) \$/MWh bid bias adder.  
   **Source:** [Rec 2], [Rec 3]

7. **Submit FCAS bids from the optimized FCAS decision structure**  
   FCAS logic remains co-optimized and forecast-driven using \(\hat P^{AS}_{f,t}\), unchanged except for the scenario indexing needed by the robust architecture.  
   **Source:** unchanged / [Rec 4]

---

# 10. Final Traceability Table

| Change | Recommendation ID | Modification |
|---|---|---|
| Remove direct \(\hat P^E_t\)-based spot revenue term | **Rec 1** | Replace with robust energy-value proxy \(V^{E,\text{robust}}_{i,t,\omega}\) |
| Remove energy-clearing binaries \(\alpha^{load},\alpha^{off}\) | **Rec 2** | Delete endogenous energy self-clearing from optimization |
| Remove C3c/C3d and related energy acceptance couplings | **Rec 2** | Energy bid clearing moved outside optimization |
| Move energy bid construction to deterministic post-processing | **Rec 2** | Build NEM-compliant 10-band bids after solving dispatch |
| Bias-correct any residual use of energy forecast | **Rec 3** | \(\tilde P^E_t=\hat P^E_t+34.9+10.0\) |
| Replace deterministic one-path solve with rolling robust solve | **Rec 4** | Multi-scenario robust model, re-solved every 4 intervals |
| Use 3 initial scenarios | **Rec 4** | Base / adverse / upside |
| Keep FCAS forecast-based structure unchanged | none; unchanged | No recommendation called for modifying FCAS core logic |
| Keep physical unit constraints, startup logic, and PWL cost unchanged | none; unchanged | Preserved exactly except for scenario indexing under robust solve |

---

If you want, I can next rewrite this into a more formal **“paper-style mathematical model section”** with compact notation and theorem-style structure.
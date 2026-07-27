# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete optimization strategy logic**, modified **only** where required by the recommendation report.  
All modifications are explicitly tagged with their source recommendation IDs.

---

# 1. Refinement Summary and Traceability

The current model remains a **point-forecast-based deterministic optimization model**. This is **unchanged**.  
In line with the **Minimal Modification Principle**, the forecast inputs remain:

- energy price point forecast: \(\hat P^E_t\),
- FCAS price point forecast: \(\hat P^{\text{AS}}_{f,t}\).

The refined model introduces four targeted changes:

1. **[Rec 1]** Replace hard deterministic forecast-clearing for energy bids with a **robust soft-clearing mechanism** using:
   - energy robustness margin \(\rho^E_t\),
   - nonnegative clearing slack variables,
   - objective penalty on slack usage.

2. **[Rec 2]** Soften the load-up bid monotonicity rule using:
   - nonnegative monotonicity slack variables,
   - objective penalty on slack usage.

3. **[Rec 3]** Add an intertemporal dispatch smoothness mechanism using:
   - ramp-usage variables,
   - objective penalty on output movement.

4. **[Rec 4]** Add explicit robustness margins to FCAS-energy co-optimisation capacity sharing:
   - raise-side robustness margin,
   - lower-side robustness margin.

All other logic is **unchanged unless explicitly stated below**.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and Indices

All sets and indices are **unchanged**:

- \(\mathcal I = \{1,2,3,4\}\): generator units
- \(\mathcal T = \{1,\dots,288\}\): 5-minute intervals
- \(\mathcal P = \{1,\dots,10\}\): energy bid bands
- \(\mathcal Q = \{1,\dots,10\}\): FCAS bid bands
- \(\mathcal F\): FCAS services
- \(\mathcal F^{\text{raise}}, \mathcal F^{\text{lower}}\): raise/lower FCAS subsets

---

## 2.2 Decision Variables

### 2.2.1 Existing variables

All original decision variables are **unchanged**, including:

- energy bid prices and quantities:
  \[
  p^{\text{load}}_{i,p},\quad p^{\text{off}}_{i,p},\quad q^{\text{load}}_{i,t,p},\quad q^{\text{off}}_{i,t,p}
  \]
- bid activation binaries:
  \[
  \delta^{\text{load}}_{i,p},\quad \delta^{\text{off}}_{i,p}
  \]
- self-dispatch:
  \[
  Q^{\text{self}}_{i,t}
  \]
- price-clearing binaries:
  \[
  \alpha^{\text{load}}_{i,t,p},\quad \alpha^{\text{off}}_{i,t,p},\quad \alpha^{\text{AS}}_{i,t,q,f}
  \]
- commitment variables:
  \[
  u_{i,t},\ v_{i,t},\ w_{i,t}
  \]
- FCAS bid variables:
  \[
  p^{\text{AS}}_{i,q,f},\ q^{\text{AS}}_{i,t,q,f}
  \]
- auxiliary variables:
  \[
  z_{i,t,f},\ C^{\text{var,PWL}}_{i,t}
  \]

---

### 2.2.2 New variables introduced by recommendations

#### A. Energy soft-clearing slack variables  **[Rec 1]**

\[
s^{\text{load}}_{i,t,p} \ge 0,\qquad \forall i,t,p
\]

- soft slack for load-up clearing rule.

\[
s^{\text{off}}_{i,t,p} \ge 0,\qquad \forall i,t,p
\]

- soft slack for load-down clearing rule.

These variables allow a bid to remain feasible even when it exceeds the robustified forecast-clearing threshold, but only at a penalised cost.

---

#### B. Load-up monotonicity slack variables **[Rec 2]**

\[
\epsilon^{\text{mono}}_{i,p} \ge 0,\qquad \forall i\in\mathcal I,\ p\in\{1,\dots,9\}
\]

- slack allowing a small violation of strict nondecreasing load-up bid prices across adjacent bands.

Optional operational cap from the recommendation:
\[
0 \le \epsilon^{\text{mono}}_{i,p} \le \overline{\epsilon}^{\text{mono}}
\]
where \(\overline{\epsilon}^{\text{mono}}\) is a small calibration parameter.

---

#### C. Ramp-usage variables **[Rec 3]**

For \(t\ge 2\):

\[
r^{\text{up}}_{i,t} \ge 0,\qquad \forall i,t\ge 2
\]
\[
r^{\text{dn}}_{i,t} \ge 0,\qquad \forall i,t\ge 2
\]

- upward and downward output movement proxies used to penalise aggressive intertemporal redispatch.

---

## 2.3 Intermediate Variables

All original intermediate variables remain **unchanged**:

\[
Q^{\text{load}}_{i,t} = \sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p}
\]
\[
Q^{\text{off}}_{i,t} = \sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p}
\]
\[
Q^E_{i,t} = Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}
\]
\[
Q^{\text{AS}}_{i,t,f} = \sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

No new intermediate variable is strictly required.

---

## 2.4 Parameters

### 2.4.1 Existing parameters

All original parameters are **unchanged**, including:

- \(\hat P^E_t\), \(\hat P^{\text{AS}}_{f,t}\),
- \(\overline Q_i^E\), \(\underline Q_i^E\),
- \(R_i^{\text{up}}\), \(R_i^{\text{dn}}\),
- \(LF_i\),
- cost parameters,
- startup parameters,
- market price cap/floor,
- \(\Delta t\), \(M\), \(K\),
- FCAS technical parameters.

---

### 2.4.2 New parameters introduced by recommendations

#### A. Energy robustness margin **[Rec 1]**

\[
\rho^E_t \ge 0,\qquad \forall t\in\mathcal T
\]

- conservative downward adjustment applied to the energy price forecast in the energy clearing rule.
- Interpreted as a rolling estimate of forecast-risk buffer in USD/MWh.

Recommended initial calibration from the report:
\[
\rho^E_t \in [10,20]\ \text{USD/MWh}
\]
but the exact value is a model input, not a decision variable.

---

#### B. Clearing slack penalty coefficient **[Rec 1]**

\[
\lambda_{\text{clear}} > 0
\]

- penalty applied to energy clearing slack usage.

Recommended initial range:
\[
\lambda_{\text{clear}} \in [30,80]
\]

---

#### C. Monotonicity slack upper bound and penalty **[Rec 2]**

\[
\overline{\epsilon}^{\text{mono}} \ge 0
\]

- maximum allowed monotonicity relaxation.

Recommended initial range:
\[
\overline{\epsilon}^{\text{mono}} \in [2,3]\ \text{USD/MWh}
\]

\[
\lambda_{\text{mono}} > 0
\]

- penalty applied to monotonicity slack.

Recommended initial range:
\[
\lambda_{\text{mono}} \in [3,10]
\]

---

#### D. Ramp smoothness penalty **[Rec 3]**

\[
\lambda_{\text{ramp}} > 0
\]

- penalty per MW of intertemporal output movement.

Recommended initial range:
\[
\lambda_{\text{ramp}} \in [0.3,1.0]\ \text{USD/MW\text{-}change}
\]

---

#### E. FCAS-energy robustness margins **[Rec 4]**

\[
h^{\text{raise}}_{i,t} \ge 0,\qquad \forall i,t
\]
\[
h^{\text{lower}}_{i,t} \ge 0,\qquad \forall i,t
\]

These are treated as **input parameters** in the refined strategy, not decision variables, because the recommendation explicitly proposes setting them “from a rolling energy-risk metric” or using an explicit margin input.

They represent reserved headroom and footroom for energy uncertainty before FCAS allocation.

Recommended initial calibration:
\[
h^{\text{raise}}_{i,t},\ h^{\text{lower}}_{i,t} \in [10,30]\ \text{MW per unit}
\]

If the same risk metric is used on both sides, one may set:
\[
h^{\text{raise}}_{i,t} = h^{\text{lower}}_{i,t} = h^E_{i,t}
\]
but this is a calibration choice, not a structural requirement.

---

# 3. Updated Objective Function

## 3.1 Original objective terms

The following original terms are **unchanged**:

1. Spot market revenue
2. FCAS revenue
3. PWL variable cost
4. Startup cost

So the original core remains:

\[
\sum_{i \in \mathcal I}\Bigg[
\Delta t \sum_{t\in\mathcal T}\hat P^E_t LF_i Q^E_{i,t}
+\Delta t \sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
-\sum_{t\in\mathcal T} C_i^{\text{SU}}v_{i,t}
\Bigg]
\]

---

## 3.2 New penalty terms

### A. Energy soft-clearing slack penalty **[Rec 1]**

To penalise reliance on soft-clearing:

\[
-\lambda_{\text{clear}}
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{p\in\mathcal P}
\left(s^{\text{load}}_{i,t,p}+s^{\text{off}}_{i,t,p}\right)
\]

This converts the original hard threshold into a conservative but still flexible mechanism.

---

### B. Monotonicity slack penalty **[Rec 2]**

\[
-\lambda_{\text{mono}}
\sum_{i\in\mathcal I}\sum_{p=1}^{9}\epsilon^{\text{mono}}_{i,p}
\]

This preserves ordered band structure while discouraging excessive local disorder.

---

### C. Ramp smoothness penalty **[Rec 3]**

\[
-\lambda_{\text{ramp}}
\sum_{i\in\mathcal I}\sum_{t=2}^{|\mathcal T|}
\left(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t}\right)
\]

This prices dispatch movement and discourages repeated operation at ramp boundaries.

---

## 3.3 Refined complete objective

Thus the refined objective is:

\[
\boxed{
\begin{aligned}
\max\ \Pi^{\text{ref}} =
\sum_{i \in \mathcal I} \Bigg[
&\Delta t \sum_{t\in\mathcal T}\hat P^E_t LF_i Q^E_{i,t}
+\Delta t \sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f} \\
&-\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
-\sum_{t\in\mathcal T} C_i^{\text{SU}}v_{i,t}
\Bigg] \\
&-\lambda_{\text{clear}}
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{p\in\mathcal P}
\left(s^{\text{load}}_{i,t,p}+s^{\text{off}}_{i,t,p}\right) \\
&-\lambda_{\text{mono}}
\sum_{i\in\mathcal I}\sum_{p=1}^{9}\epsilon^{\text{mono}}_{i,p} \\
&-\lambda_{\text{ramp}}
\sum_{i\in\mathcal I}\sum_{t=2}^{|\mathcal T|}
\left(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t}\right)
\end{aligned}
}
\]

---

# 4. Updated Constraint Set

Below, only the modified constraints are rewritten. All omitted constraints are **unchanged**.

---

## 4.1 Energy bidding structure constraints

### (C1)–(C3b): unchanged

The following remain **unchanged**:

- mutual exclusivity of load-up/load-down bands,
- shared 10-band limit,
- inactive band quantity forced to zero,
- uncleared band quantity forced to zero.

So:

\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,\quad \forall i,p
\]

\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}+\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}\le 10,\quad \forall i
\]

\[
q^{\text{load}}_{i,t,p}\le \overline Q_i^E\delta^{\text{load}}_{i,p},\quad
q^{\text{off}}_{i,t,p}\le \overline Q_i^E\delta^{\text{off}}_{i,p}
\]

\[
q^{\text{load}}_{i,t,p}\le \overline Q_i^E\alpha^{\text{load}}_{i,t,p},\quad
q^{\text{off}}_{i,t,p}\le \overline Q_i^E\alpha^{\text{off}}_{i,t,p}
\]

---

### (C3c) Load-up price clearing condition: modified to robust soft-clearing **[Rec 1]**

### Before
\[
p^{\text{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]

### After
\[
\boxed{
p^{\text{load}}_{i,p}
\le
(\hat P^E_t-\rho^E_t)LF_i
+
M(1-\alpha^{\text{load}}_{i,t,p})
+
s^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
}
\]

**Why modified:**  
Per **[Rec 1]**, the original deterministic forecast threshold was too brittle under high energy-price forecast error.

**What changed:**  
A conservative margin \(\rho_t^E\) is subtracted from the forecast, and slack \(s^{\text{load}}_{i,t,p}\) is allowed but penalised.

**Expected effect:**  
Reduces binary clearing flips and downstream dispatch volatility.

---

### (C3d) Load-down price clearing condition: modified analogously **[Rec 1]**

### Before
\[
p^{\text{off}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p})
\]

### After
\[
\boxed{
p^{\text{off}}_{i,p}
\le
(\hat P^E_t-\rho^E_t)LF_i
+
M(1-\alpha^{\text{off}}_{i,t,p})
+
s^{\text{off}}_{i,t,p},
\qquad \forall i,t,p
}
\]

This is the direct analogue required by **[Rec 1]**.

---

### (C4)–(C10): unchanged

The following remain **unchanged**:

- self-dispatch and commitment link,
- intermediate quantity definitions,
- FCAS uncleared quantity logic,
- FCAS forecast-price clearing condition \(C5f\),
- dispatched output bounds,
- load-up quantity upper bound,
- load-down quantity equals self-dispatch.

In particular, **FCAS forecast-price clearing \(C5f\) is unchanged**, because the recommendation only explicitly modifies the energy-side clearing logic and does not explicitly instruct replacement of \(C5f\).  
This follows the **Exact Correspondence Principle**.

So the original FCAS clearing condition remains:

\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),
\qquad \forall i,t,q,f
\]

---

### (C11) Load-up price monotonicity: softened **[Rec 2]**

### Before
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

### After
\[
\boxed{
p^{\text{load}}_{i,p+1}+\epsilon^{\text{mono}}_{i,p}\ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
}
\]

with optional calibration cap:

\[
\boxed{
0\le \epsilon^{\text{mono}}_{i,p}\le \overline{\epsilon}^{\text{mono}},
\qquad \forall i,\ p=1,\dots,9
}
\]

The associated band-price upper bound remains **unchanged**:

\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}} LF_i \delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

**Why modified:**  
Per **[Rec 2]**, strict monotonicity was causing unnecessary rigidity when adjacent band repricing should only differ slightly.

**What changed:**  
A small penalised slack allows slight local non-monotonicity.

**Expected effect:**  
Less forced band activation switching and smoother bid-stack adaptation.

---

### (C12)–(C13): unchanged

Load-down price monotonicity/range and load-up marginal-cost floor remain **unchanged**.

---

## 4.2 Unit physical operation constraints

### (C15) Ramp-up physical limit: unchanged **[Rec 3]**

\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{\text{up}}\cdot 5,
\qquad \forall i,\ t\ge 2
\]

### (C16) Ramp-down physical limit: unchanged **[Rec 3]**

\[
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{\text{dn}}\cdot 5,
\qquad \forall i,\ t\ge 2
\]

These physical limits are **not relaxed**, exactly as required by **[Rec 3]**.

---

### New intertemporal smoothness constraints **[Rec 3]**

To measure dispatch movement:

\[
\boxed{
r^{\text{up}}_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},
\qquad \forall i,\ t\ge 2
}
\]

\[
\boxed{
r^{\text{dn}}_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t},
\qquad \forall i,\ t\ge 2
}
\]

with nonnegativity:

\[
r^{\text{up}}_{i,t}\ge 0,\qquad r^{\text{dn}}_{i,t}\ge 0,\qquad \forall i,\ t\ge 2
\]

**Why modified:**  
Per **[Rec 3]**, the issue was not incorrect ramp rates, but the absence of an economic cost for consuming ramp flexibility.

**What changed:**  
The model now tracks output movement and penalises it in the objective.

**Expected effect:**  
Dispatch stays farther from ramp boundaries on average, preserving flexibility against forecast misses.

---

## 4.3 Unit commitment constraints

All unit commitment constraints are **unchanged**:

- startup/shutdown logic,
- startup/shutdown mutual exclusivity,
- minimum up time,
- minimum down time.

This is consistent with the report’s finding that commitment variables \(u,v,w\) were stable.

---

## 4.4 FCAS technical feasibility constraints

### (C19), (C21), (C22), (C23): unchanged

The following remain **unchanged**:

- FCAS price monotonicity,
- FCAS response capability limit,
- FCAS enablement limit constraints,
- response-time-implied ramp capability.

This is deliberate: **[Rec 4]** does not recommend direct modification to \(C21\) or \(C22\), but instead adds robustness at the co-optimisation sharing layer.

---

## 4.5 Co-optimisation capacity sharing constraints

### (C24) Raise FCAS headroom constraint: modified with robustness margin **[Rec 4]**

### Before
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
\le \overline Q_i^E u_{i,t}
\]

### After
\[
\boxed{
Q^E_{i,t}
+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
+h^{\text{raise}}_{i,t}
\le \overline Q_i^E u_{i,t},
\qquad \forall i,t
}
\]

**Why modified:**  
Per **[Rec 4]**, FCAS instability was being induced by energy-side uncertainty, so explicit headroom should be reserved before FCAS allocation.

**What changed:**  
A deterministic robustness margin is added to the raise-side headroom equation.

**Expected effect:**  
Prevents the model from allocating energy plus raise FCAS all the way to the technical maximum when forecast error may require redispatch.

---

### (C25) Lower FCAS footroom constraint: modified with robustness margin **[Rec 4]**

### Before
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
\ge \underline Q_i^E u_{i,t}
\]

### After
\[
\boxed{
Q^E_{i,t}
-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
-h^{\text{lower}}_{i,t}
\ge \underline Q_i^E u_{i,t},
\qquad \forall i,t
}
\]

**Why modified:**  
Per **[Rec 4]**, lower FCAS scheduling also needs explicit robustness footroom against energy redispatch risk.

**What changed:**  
A deterministic footroom margin is reserved.

**Expected effect:**  
Reduces lower-side FCAS fragility in stressed energy-price periods.

---

# 5. Complete Refined Strategy Logic

The full refined strategy for every unit \(i\in\mathcal I\), interval \(t\in\mathcal T\), energy band \(p\in\mathcal P\), FCAS band \(q\in\mathcal Q\), and service \(f\in\mathcal F\) is:

1. **Choose**:
   - unit commitment \(u_{i,t}, v_{i,t}, w_{i,t}\),
   - self-dispatch \(Q^{\text{self}}_{i,t}\),
   - energy bid prices \(p^{\text{load}}_{i,p}, p^{\text{off}}_{i,p}\),
   - energy bid quantities \(q^{\text{load}}_{i,t,p}, q^{\text{off}}_{i,t,p}\),
   - FCAS bid prices \(p^{\text{AS}}_{i,q,f}\),
   - FCAS bid quantities \(q^{\text{AS}}_{i,t,q,f}\),
   - bid activation binaries \(\delta^{\text{load}}_{i,p}, \delta^{\text{off}}_{i,p}\),
   - clearing binaries \(\alpha^{\text{load}}_{i,t,p}, \alpha^{\text{off}}_{i,t,p}, \alpha^{\text{AS}}_{i,t,q,f}\),
   - FCAS service activation binary \(z_{i,t,f}\),
   - PWL variable-cost values \(C^{\text{var,PWL}}_{i,t}\),
   - new robustness/smoothness variables
     \[
     s^{\text{load}}_{i,t,p},\ s^{\text{off}}_{i,t,p},\ \epsilon^{\text{mono}}_{i,p},\ r^{\text{up}}_{i,t},\ r^{\text{dn}}_{i,t}.
     \]

2. **Maximise** forecast revenue net of:
   - variable cost,
   - startup cost,
   - energy clearing slack penalties,
   - load-up monotonicity slack penalties,
   - ramp movement penalties.

3. **Subject to**:
   - all original band-count, band-activation, unit-commitment, output-bound, FCAS technical, and PWL cost constraints,
   - with the following refinements:
     - energy clearing uses a conservative threshold \((\hat P^E_t-\rho_t^E)\) plus penalised slacks,
     - load-up price monotonicity is softly enforced with bounded penalised slack,
     - ramp rates remain hard physical limits, but movement is additionally penalised through \(r^{\text{up}}_{i,t}, r^{\text{dn}}_{i,t}\),
     - FCAS-energy co-optimisation reserves explicit headroom/footroom margins \(h^{\text{raise}}_{i,t}, h^{\text{lower}}_{i,t}\).

This remains a **single integrated MILP-style co-optimisation framework with point forecasts**, now made more robust to energy-price forecast error.

---

# 6. Before-vs-After Comparison

## 6.1 Recommendation [Rec 1]: Energy clearing

### Before
Energy bids were cleared against a hard deterministic threshold:
\[
p \le \hat P^E_t LF_i + M(1-\alpha)
\]

### After
Energy bids are cleared against a conservative threshold with penalised flexibility:
\[
p \le (\hat P^E_t-\rho_t^E)LF_i + M(1-\alpha) + s
\]

### Unchanged
- binary clearing structure \(\alpha^{\text{load}},\alpha^{\text{off}}\),
- quantity-to-clearing linkage,
- point forecast input form.

### Expected mechanism
This reduces discontinuous bid acceptance flips when forecast error is near the threshold.

---

## 6.2 Recommendation [Rec 2]: Load-up monotonicity

### Before
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}
\]

### After
\[
p^{\text{load}}_{i,p+1}+\epsilon^{\text{mono}}_{i,p}\ge p^{\text{load}}_{i,p}
\]
with penalty and small cap.

### Unchanged
- monotonic bid-stack principle,
- load-down monotonicity,
- band count and bid range rules.

### Expected mechanism
Small repricing noise no longer forces unnecessary binary band reconfiguration.

---

## 6.3 Recommendation [Rec 3]: Ramp robustness

### Before
Only hard physical ramp limits existed:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{\text{up}}5,\qquad
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{\text{dn}}5
\]

### After
Those same hard limits remain, but movement is measured and penalised:
\[
r^{\text{up}}_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},\qquad
r^{\text{dn}}_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t}
\]
and
\[
-\lambda_{\text{ramp}}\sum(r^{\text{up}}+r^{\text{dn}})
\]
is added to the objective.

### Unchanged
- physical ramp-rate parameters,
- hard ramp feasibility.

### Expected mechanism
The optimiser preserves more endogenous ramp buffer rather than always using full ramp capability when forecast spreads appear profitable.

---

## 6.4 Recommendation [Rec 4]: FCAS-energy co-optimisation robustness

### Before
FCAS shared capacity used all technical headroom/footroom:
\[
Q^E + \sum Q^{\text{AS,raise}} \le \overline Q^E u
\]
\[
Q^E - \sum Q^{\text{AS,lower}} \ge \underline Q^E u
\]

### After
Explicit robustness margins are reserved:
\[
Q^E + \sum Q^{\text{AS,raise}} + h^{\text{raise}} \le \overline Q^E u
\]
\[
Q^E - \sum Q^{\text{AS,lower}} - h^{\text{lower}} \ge \underline Q^E u
\]

### Unchanged
- FCAS enablement logic,
- FCAS response capability logic,
- FCAS price forecast form.

### Expected mechanism
The model no longer allocates FCAS right to the technical boundary when energy-side forecast error may require redispatch.

---

# 7. Final Refined Model Statement

## Objective
\[
\boxed{
\begin{aligned}
\max\ \Pi^{\text{ref}} =
\sum_{i \in \mathcal I} \Bigg[
&\Delta t \sum_{t\in\mathcal T}\hat P^E_t LF_i Q^E_{i,t}
+\Delta t \sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f} \\
&-\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
-\sum_{t\in\mathcal T} C_i^{\text{SU}}v_{i,t}
\Bigg] \\
&-\lambda_{\text{clear}}
\sum_{i,t,p}(s^{\text{load}}_{i,t,p}+s^{\text{off}}_{i,t,p})
-\lambda_{\text{mono}}\sum_{i,p}\epsilon^{\text{mono}}_{i,p}
-\lambda_{\text{ramp}}\sum_{i,t\ge 2}(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t})
\end{aligned}
}
\]

## Key modified constraints
\[
p^{\text{load}}_{i,p}
\le
(\hat P^E_t-\rho^E_t)LF_i
+
M(1-\alpha^{\text{load}}_{i,t,p})
+
s^{\text{load}}_{i,t,p}
\qquad \text{[Rec 1]}
\]

\[
p^{\text{off}}_{i,p}
\le
(\hat P^E_t-\rho^E_t)LF_i
+
M(1-\alpha^{\text{off}}_{i,t,p})
+
s^{\text{off}}_{i,t,p}
\qquad \text{[Rec 1]}
\]

\[
p^{\text{load}}_{i,p+1}+\epsilon^{\text{mono}}_{i,p}\ge p^{\text{load}}_{i,p}
\qquad \text{[Rec 2]}
\]

\[
0\le \epsilon^{\text{mono}}_{i,p}\le \overline{\epsilon}^{\text{mono}}
\qquad \text{[Rec 2]}
\]

\[
r^{\text{up}}_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},\qquad
r^{\text{dn}}_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t}
\qquad \text{[Rec 3]}
\]

\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}+h^{\text{raise}}_{i,t}
\le \overline Q_i^E u_{i,t}
\qquad \text{[Rec 4]}
\]

\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}-h^{\text{lower}}_{i,t}
\ge \underline Q_i^E u_{i,t}
\qquad \text{[Rec 4]}
\]

All remaining original constraints are **unchanged**.

---

If you want, I can next reformat this into a **clean “full model specification” document** with all constraints renumbered consistently after the refinements.
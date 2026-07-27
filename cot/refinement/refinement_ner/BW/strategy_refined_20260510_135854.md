# Refined Optimization-Based Strategy for Bayswater Power Station  
## (Strictly aligned to Recommendations R1–R5)

Below is the **complete refined decision logic** obtained by modifying only the parts explicitly required by the recommendation report.  
All changes are tagged with their source recommendation ID.

---

# 1. Model Scope and Input Form

**Unchanged:** the strategy remains a **forecast-driven optimization model using point forecasts** for:
- energy price: \(\hat P_t^E\)
- FCAS price: \(\hat P_{f,t}^{AS}\)

This preserves the original forecast-input form, as required.

The refinement does **not** convert the model into a probabilistic scenario model. Instead, per **R1–R5**, it makes the existing point-forecast formulation more conservative and robust.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and Indices

All original sets and indices are **unchanged**:

- \(\mathcal I = \{1,2,3,4\}\): units  
- \(\mathcal T = \{1,\dots,48\}\): 30-minute intervals  
- \(\mathcal P = \{1,\dots,10\}\): energy bid bands  
- \(\mathcal Q = \{1,\dots,10\}\): FCAS bid bands  
- \(\mathcal F\): FCAS services  
- \(\mathcal F^{raise}\), \(\mathcal F^{lower}\): raise/lower FCAS subsets  

---

## 2.2 Decision Variables

### 2.2.1 Existing variables
All original decision variables are **unchanged**, except where constraints governing them are refined.

This includes:
- energy bid prices and quantities:
  \[
  p^{load}_{i,p},\; p^{off}_{i,p},\; q^{load}_{i,t,p},\; q^{off}_{i,t,p}
  \]
- band activation binaries:
  \[
  \delta^{load}_{i,p},\; \delta^{off}_{i,p}
  \]
- energy dispatch / self-dispatch:
  \[
  Q^{self}_{i,t},\; Q^E_{i,t}
  \]
- clearing binaries:
  \[
  \alpha^{load}_{i,t,p},\; \alpha^{off}_{i,t,p},\; \alpha^{AS}_{i,t,q,f}
  \]
- unit commitment:
  \[
  u_{i,t},\; v_{i,t},\; w_{i,t}
  \]
- FCAS bid variables:
  \[
  p^{AS}_{i,q,f},\; q^{AS}_{i,t,q,f}
  \]
- FCAS enablement binary:
  \[
  z_{i,t,f}
  \]

---

### 2.2.2 New decision variables

#### (NV1) Energy dispatch movement absolute-value variable  [R1]
\[
d^E_{i,t} \in \mathbb R_+, \qquad \forall i\in\mathcal I,\; t\in\mathcal T,\; t\ge 2
\]
Definition: absolute intertemporal dispatch movement used to penalize aggressive forecast-driven energy swings:
\[
d^E_{i,t} = |Q^E_{i,t} - Q^E_{i,t-1}|
\]

#### (NV2) Raise reserve buffer slack variable  [R5]
\[
h^{raise}_{i,t} \in \mathbb R_+, \qquad \forall i,t
\]
Definition: explicit reserve buffer / shortage slack on raise-side co-optimised capacity sharing.

#### (NV3) Lower reserve buffer slack variable  [R5]
\[
h^{lower}_{i,t} \in \mathbb R_+, \qquad \forall i,t
\]
Definition: explicit reserve buffer / shortage slack on lower-side co-optimised capacity sharing.

---

## 2.3 Intermediate Variables

All original intermediate-variable definitions are **unchanged**:
\[
Q^{load}_{i,t}=\sum_{p\in\mathcal P} q^{load}_{i,t,p},\quad
Q^{off}_{i,t}=\sum_{p\in\mathcal P} q^{off}_{i,t,p},\quad
Q^E_{i,t}=Q^{load}_{i,t}+Q^{off}_{i,t}
\]
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}
\]

In addition, the following derived quantities are introduced.

### (NI1) Bias-corrected energy price forecast  [R1]
\[
\tilde P_t^E = \hat P_t^E + b_E
\]

### (NI2) Risk-adjusted effective energy value coefficient  [R1]
\[
P^{E,rob}_t = \tilde P_t^E - \lambda_E \sigma_t^E
= \hat P_t^E + b_E - \lambda_E \sigma_t^E
\]

### (NI3) Conservative clearing margin  [R2]
\[
m_t^E = \kappa_E \sigma_t^E
\]

---

## 2.4 Parameters

### 2.4.1 Existing parameters
All original physical, cost, market-rule, and FCAS technical parameters are **unchanged**, except where specific constraints are modified.

---

### 2.4.2 New parameters

#### (NP1) Energy forecast bias correction  [R1]
\[
b_E \quad \text{(USD/MWh)}
\]
Recommended initial value:
\[
b_E = 7.39
\]

Interpretation: because the energy forecast has average bias \(MBE=-7.39\), the objective uses a bias-corrected value \(\hat P_t^E + 7.39\).

---

#### (NP2) Energy forecast uncertainty scale  [R1, R2]
\[
\sigma_t^E \quad \text{(USD/MWh)},\qquad \forall t
\]
Recommended initial value:
\[
\sigma_t^E \approx 23.16 \quad \forall t
\]
or time-varying if externally estimated.

---

#### (NP3) Energy risk-aversion coefficient  [R1]
\[
\lambda_E \ge 0
\]
Recommended initial value while the forecast grade remains INVALID:
\[
\lambda_E = 1.0
\]
The recommendation allows calibration in:
\[
0.6 \le \lambda_E \le 1.0
\]

---

#### (NP4) Dispatch total-variation penalty coefficient  [R1]
\[
\lambda_{TV} \ge 0 \quad \text{(USD/MW)}
\]
Recommended initial value:
\[
\lambda_{TV}=4.0
\]

---

#### (NP5) Energy clearing conservatism coefficient  [R2]
\[
\kappa_E \ge 0
\]
Recommended initial value:
\[
\kappa_E = 0.5
\]

---

#### (NP6) Ramp derating factor for ramp-up  [R3]
\[
\eta^{up}\in(0,1]
\]
Recommended initial value:
\[
\eta^{up}=0.85
\]

---

#### (NP7) Ramp derating factor for ramp-down  [R3]
\[
\eta^{dn}\in(0,1]
\]
Recommended initial value:
\[
\eta^{dn}=0.85
\]

---

#### (NP8) Minimum spacing between adjacent active load-up price bands  [R4]
\[
\Delta p^{min} \quad \text{(USD/MWh)}
\]
Recommended initial value:
\[
\Delta p^{min}=6
\]

---

#### (NP9) Raise reserve-buffer penalty coefficient  [R5]
\[
\lambda_{h}^{raise} \ge 0 \quad \text{(USD/MW)}
\]
Recommended initial range:
\[
\lambda_h^{raise}\in[2,5]
\]

---

#### (NP10) Lower reserve-buffer penalty coefficient  [R5]
\[
\lambda_{h}^{lower} \ge 0 \quad \text{(USD/MW)}
\]
Recommended initial range:
\[
\lambda_h^{lower}\in[2,5]
\]

---

# 3. Refined Objective Function

## 3.1 Updated objective  [R1, R5]

### Before
The original objective used raw deterministic energy-price arbitrage:
\[
\max \Pi =
\sum_{i,t}\Delta t\, \hat P_t^E LF_i Q^E_{i,t}
+\sum_{i,t,f}\Delta t\, \hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{i,t} C^{var,PWL}_{i,t}
-\sum_{i,t} C_i^{SU} v_{i,t}
\]

### After
Per **R1**, replace the raw energy coefficient with a **bias-corrected, risk-discounted energy margin**, and add a penalty for excessive dispatch movement.  
Per **R5**, add penalties for reserve-buffer slack variables.

The refined objective is:
\[
\max \Pi^{ref} =
\sum_{i\in\mathcal I}\Bigg[
\underbrace{\Delta t\sum_{t\in\mathcal T} P_t^{E,rob} LF_i Q^E_{i,t}}_{\text{Refined energy value [R1]}}
+
\underbrace{\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}}_{\text{FCAS revenue, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T} C^{var,PWL}_{i,t}}_{\text{Variable cost, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T} C_i^{SU}v_{i,t}}_{\text{Startup cost, unchanged}}
-
\underbrace{\lambda_{TV}\sum_{t=2}^{48} d^E_{i,t}}_{\text{Dispatch variation penalty [R1]}}
-
\underbrace{\lambda_h^{raise}\sum_{t\in\mathcal T} h^{raise}_{i,t}}_{\text{Raise reserve-buffer penalty [R5]}}
-
\underbrace{\lambda_h^{lower}\sum_{t\in\mathcal T} h^{lower}_{i,t}}_{\text{Lower reserve-buffer penalty [R5]}}
\Bigg]
\]
where
\[
P_t^{E,rob}=\hat P_t^E+b_E-\lambda_E\sigma_t^E
\]

---

## 3.2 Interpretation of the objective changes

### Change 1: robust energy-margin objective  [R1]
**Why modified:** the recommendation states the raw \(\hat P_t^E\) forecast is INVALID and should not be used as a deterministic settlement surrogate.

**What changed:**  
- the coefficient \(\hat P_t^E\) is replaced by:
  \[
  \hat P_t^E+b_E-\lambda_E\sigma_t^E
  \]
- this keeps the same point-forecast input structure but discounts low-confidence energy spreads.

**Expected effect:** lower incentive to chase fragile forecast arbitrage and lower spillover stress on C15/C16, C11, and C22.

---

### Change 2: dispatch movement penalty  [R1]
**Why modified:** to discourage oscillatory intertemporal dispatch driven by noisy price forecasts.

**What changed:** add
\[
-\lambda_{TV}\sum_{i,t\ge2} d^E_{i,t}
\]

**Expected effect:** smoother \(Q^E\) trajectories and fewer ramp-edge solutions.

---

### Change 3: reserve-buffer slack penalties  [R5]
**Why modified:** R5 explicitly requests explicit FCAS reserve buffers with small penalties.

**What changed:** add penalties on \(h^{raise}_{i,t}\) and \(h^{lower}_{i,t}\).

**Expected effect:** cleaner and more interpretable energy-FCAS trade-off near enablement boundaries.

---

# 4. Refined Constraint Set

Only the constraints explicitly affected by recommendations are modified.  
All other constraints are marked **unchanged**.

---

## 4.1 Energy Bidding Structure Constraints

### (C1) Price Band Mutual Exclusivity
**Unchanged**
\[
\delta^{load}_{i,p}+\delta^{off}_{i,p}\le 1,\qquad \forall i,p
\]

### (C2) Shared 10-Band Limit
**Unchanged**
\[
\sum_{p\in\mathcal P}\delta^{load}_{i,p}+\sum_{p\in\mathcal P}\delta^{off}_{i,p}\le 10,\qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero
**Unchanged**
\[
q^{load}_{i,t,p}\le \overline Q_i^E \delta^{load}_{i,p},\qquad \forall i,t,p
\]
\[
q^{off}_{i,t,p}\le \overline Q_i^E \delta^{off}_{i,p},\qquad \forall i,t,p
\]

### (C3b) Uncleared band quantity forced to zero
**Unchanged**
\[
q^{load}_{i,t,p}\le \overline Q_i^E \alpha^{load}_{i,t,p},\qquad \forall i,t,p
\]
\[
q^{off}_{i,t,p}\le \overline Q_i^E \alpha^{off}_{i,t,p},\qquad \forall i,t,p
\]

---

### (C3c) Load-up price clearing condition
#### Before
\[
p^{load}_{i,p}\le \hat P_t^E LF_i + M(1-\alpha^{load}_{i,t,p}),\qquad \forall i,t,p
\]

#### After  [R2]
\[
p^{load}_{i,p}\le (\hat P_t^E-m_t^E)LF_i + M(1-\alpha^{load}_{i,t,p}),\qquad \forall i,t,p
\]
where
\[
m_t^E=\kappa_E\sigma_t^E
\]

**Why modified:** to require a forecast-risk buffer before a load-up band is treated as clearable.

**Expected effect:** fewer false positive acceptances and fewer \(\alpha^{load}\) flips.

---

### (C3d) Load-down price clearing condition
#### Before
\[
p^{off}_{i,p}\le \hat P_t^E LF_i + M(1-\alpha^{off}_{i,t,p}),\qquad \forall i,t,p
\]

#### After  [R2]
\[
p^{off}_{i,p}\le (\hat P_t^E-m_t^E)LF_i + M(1-\alpha^{off}_{i,t,p}),\qquad \forall i,t,p
\]

**Why modified:** same causal reason as C3c.

**Expected effect:** fewer forecast-threshold acceptance flips for load-down bands.

---

### (C4) Self-dispatch level and unit commitment
**Unchanged**
\[
\underline Q_i^E u_{i,t}\le Q^{self}_{i,t}\le \overline Q_i^E u_{i,t},\qquad \forall i,t
\]

### (C5) Intermediate variable definitions
**Unchanged**
\[
Q^{load}_{i,t}=\sum_{p\in\mathcal P}q^{load}_{i,t,p},\quad
Q^{off}_{i,t}=\sum_{p\in\mathcal P}q^{off}_{i,t,p},\quad
Q^E_{i,t}=Q^{load}_{i,t}+Q^{off}_{i,t}
\]
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q}q^{AS}_{i,t,q,f}
\]

### (C5e) Uncleared FCAS band quantity forced to zero
**Unchanged**
\[
q^{AS}_{i,t,q,f}\le \overline Q_i^E \alpha^{AS}_{i,t,q,f},\qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition
**Unchanged**
\[
p^{AS}_{i,q,f}\le \hat P^{AS}_{f,t}+M(1-\alpha^{AS}_{i,t,q,f}),\qquad \forall i,t,q,f
\]

### (C6) Dispatched output physical bounds
**Unchanged**
\[
\underline Q_i^E u_{i,t}\le Q^E_{i,t}\le \overline Q_i^E u_{i,t},\qquad \forall i,t
\]

### (C7) Load-up quantity upper bound
**Unchanged**
\[
Q^{load}_{i,t}\le \overline Q_i^E-Q^{self}_{i,t},\qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL
**Unchanged**
\[
Q^{off}_{i,t}=Q^{self}_{i,t},\qquad \forall i,t
\]

---

### (C11) Load-up price monotonicity
#### Before
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p},\qquad \forall i,\; p=1,\dots,9
\]

#### After  [R4]
The pure monotonicity rule is replaced by monotonicity **plus minimum active-band spacing**:
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}+\Delta p^{min}
-M\bigl(2-\delta^{load}_{i,p}-\delta^{load}_{i,p+1}\bigr),
\qquad \forall i,\; p=1,\dots,9
\]

The original load-up price upper bound remains **unchanged**:
\[
p^{load}_{i,p}\le \overline P^{MPC}\,LF_i\,\delta^{load}_{i,p},\qquad \forall i,p
\]

**Why modified:** R4 identifies structurally fragile clustering of adjacent active load bands.

**What changed:** if both adjacent bands are active, they must be separated by at least \(\Delta p^{min}\). If one or both are inactive, the spacing requirement is relaxed by Big-\(M\).

**Expected effect:** less bid-ladder compression, fewer knife-edge threshold solutions, and lower downstream instability in \(\delta^{load}\), \(\alpha^{load}\), and \(Q^E\).

---

### (C12) Load-down price monotonicity and range
**Unchanged**
\[
p^{off}_{i,p+1}\ge p^{off}_{i,p},\qquad \forall i,\; p=1,\dots,9
\]
\[
\underline P^{MFP}LF_i\le p^{off}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

### (C13) Load-up price floor
**Unchanged**
\[
c^{MC}_{i,\min}=
\frac{c_i^{fuel}}{LF_i}\left[a_i+2b_i\underline Q_i^E+3c_i(\underline Q_i^E)^2\right]+c_i^{VOC}
\]
\[
p^{load}_{i,p}\ge c^{MC}_{i,\min}LF_i\,\delta^{load}_{i,p},\qquad \forall i,p
\]

---

## 4.2 Unit Physical Operation Constraints

### (C15) Ramp-up constraint
#### Before
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{up}\cdot 30,\qquad \forall i,\; t\ge2
\]

#### After  [R3]
\[
Q^E_{i,t}-Q^E_{i,t-1}\le \eta^{up}R_i^{up}\cdot 30,\qquad \forall i,\; t\ge2
\]

**Why modified:** the report identifies repeated binding at the full physical ramp limit due to forecast chasing.

**Expected effect:** 15% ramp headroom is preserved operationally.

---

### (C16) Ramp-down constraint
#### Before
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{dn}\cdot 30,\qquad \forall i,\; t\ge2
\]

#### After  [R3]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \eta^{dn}R_i^{dn}\cdot 30,\qquad \forall i,\; t\ge2
\]

**Expected effect:** same robustness logic on the down-ramp side.

---

### (C16-TV1) Dispatch movement lower bound, positive direction  [R1]
\[
d^E_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},\qquad \forall i,\; t\ge2
\]

### (C16-TV2) Dispatch movement lower bound, negative direction  [R1]
\[
d^E_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t},\qquad \forall i,\; t\ge2
\]

These constraints linearize:
\[
d^E_{i,t}=|Q^E_{i,t}-Q^E_{i,t-1}|
\]

---

## 4.3 Unit Commitment Constraints

### (C26a) Startup/shutdown logic
**Unchanged**
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t,\quad (u_{i,0}=1)
\]

### (C26b) Startup/shutdown mutual exclusivity
**Unchanged**
\[
v_{i,t}+w_{i,t}\le 1,\qquad \forall i,t
\]

### (C27) Minimum up time
**Unchanged**
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},\qquad \forall i,t
\]

### (C28) Minimum down time
**Unchanged**
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},\qquad \forall i,t
\]

---

## 4.4 FCAS Technical Feasibility Constraints

### (C19) FCAS enablement price monotonicity
**Unchanged**
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},\qquad \forall i,\; q=1,\dots,9,\; f\in\mathcal F
\]

### (C21) FCAS response capability upper bound
**Unchanged**
\[
Q^{AS}_{i,t,f}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f
\]

---

### (C22) FCAS enablement limit logic
#### Before
\[
Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^E_{i,t}\le Q^{en,max}_{i,f}+M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^{AS}_{i,t,f}\le M z_{i,t,f},\qquad \forall i,t,f
\]

#### After  [R5]
Replace loose Big-\(M\) coupling with **tight logical indicator form**:

\[
z_{i,t,f}=1 \;\Rightarrow\; Q^E_{i,t}\ge Q^{en,min}_{i,f},\qquad \forall i,t,f
\]
\[
z_{i,t,f}=1 \;\Rightarrow\; Q^E_{i,t}\le Q^{en,max}_{i,f},\qquad \forall i,t,f
\]
\[
z_{i,t,f}=0 \;\Rightarrow\; Q^{AS}_{i,t,f}=0,\qquad \forall i,t,f
\]

Equivalent logical interpretation:
- FCAS enablement can only be active if output is within the service enablement range.
- If FCAS is not enabled, the corresponding FCAS quantity must be zero.

**Why modified:** R5 identifies the original \(M=10^6\) logic as numerically weak and structurally brittle.

**Expected effect:** improved numerical conditioning and less spurious enablement switching.

---

### (C23) Response-time-implied ramp capability constraints
**Unchanged**
\[
Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},\qquad \forall i,t,\; f\in\mathcal F^{raise}
\]
\[
Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},\qquad \forall i,t,\; f\in\mathcal F^{lower}
\]

---

## 4.5 Co-optimisation Capacity Sharing Constraints

### (C24) Raise FCAS headroom constraint
#### Before
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}\le \overline Q_i^Eu_{i,t},\qquad \forall i,t
\]

#### After  [R5]
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}+h^{raise}_{i,t}\le \overline Q_i^E u_{i,t},\qquad \forall i,t
\]

**Why modified:** R5 explicitly requests reserve buffers \(h^{raise}\).

**Expected effect:** separates true reserve scarcity from binary enablement artifacts and allows the objective to price buffer usage.

---

### (C25) Lower FCAS footroom constraint
#### Before
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}\ge \underline Q_i^Eu_{i,t},\qquad \forall i,t
\]

#### After  [R5]
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}-h^{lower}_{i,t}\ge \underline Q_i^E u_{i,t},\qquad \forall i,t
\]

**Why modified:** symmetric reserve-buffer refinement per R5.

---

### Nonnegativity of reserve-buffer variables  [R5]
\[
h^{raise}_{i,t}\ge 0,\qquad h^{lower}_{i,t}\ge 0,\qquad \forall i,t
\]

---

# 5. Complete Refined Strategy Logic

The complete daily optimization is now:

## Step 1: Inputs
For every interval \(t\):
- energy point forecast \(\hat P_t^E\)
- FCAS point forecasts \(\hat P_{f,t}^{AS}\)
- energy forecast robustness statistics \(b_E,\sigma_t^E\)
- tuning parameters \(\lambda_E,\lambda_{TV},\kappa_E,\eta^{up},\eta^{dn},\Delta p^{min},\lambda_h^{raise},\lambda_h^{lower}\)

## Step 2: Build robust energy valuation  [R1]
Compute:
\[
P_t^{E,rob}=\hat P_t^E+b_E-\lambda_E\sigma_t^E
\]

This replaces raw deterministic arbitrage on \(\hat P_t^E\).

## Step 3: Build conservative clearing thresholds  [R2]
For every \(t\), define:
\[
m_t^E=\kappa_E\sigma_t^E
\]
and require load bands to clear only against:
\[
(\hat P_t^E-m_t^E)LF_i
\]
rather than \(\hat P_t^E LF_i\).

## Step 4: Optimize unit commitment, energy bids, self-dispatch, and FCAS jointly
Solve the mixed-integer optimization maximizing \(\Pi^{ref}\) subject to:
- all unchanged original constraints,
- conservative energy clearing constraints [R2],
- derated ramp constraints [R3],
- minimum active-band spacing [R4],
- indicator-based FCAS enablement and reserve buffers [R5],
- dispatch-movement linearization [R1].

## Step 5: Decision output
For every unit \(i\), interval \(t\), and band/service:
- energy offer prices \(p^{load}_{i,p}, p^{off}_{i,p}\)
- energy bid quantities \(q^{load}_{i,t,p}, q^{off}_{i,t,p}\)
- FCAS prices/quantities \(p^{AS}_{i,q,f}, q^{AS}_{i,t,q,f}\)
- commitment schedule \(u_{i,t},v_{i,t},w_{i,t}\)
- self-dispatch and expected dispatch \(Q^{self}_{i,t},Q^E_{i,t}\)

---

# 6. Comparative Summary: Before vs After

## 6.1 Objective function

### Before
\[
\hat P_t^E
\]
directly determined the energy value in the objective.

### After  [R1]
\[
\hat P_t^E+b_E-\lambda_E\sigma_t^E
\]
is used instead, and a dispatch variation penalty is added:
\[
-\lambda_{TV}\sum_{t\ge2} d^E_{i,t}
\]

### Unchanged
- FCAS revenue term
- PWL variable cost
- startup cost

---

## 6.2 Energy clearing logic

### Before
Bands were considered clearable whenever:
\[
p \le \hat P_t^E LF_i
\]

### After  [R2]
Bands are clearable only when:
\[
p \le (\hat P_t^E-\kappa_E\sigma_t^E)LF_i
\]

### Unchanged
- binary acceptance structure \(\alpha^{load},\alpha^{off}\) remains in place for now

This is important for minimal modification: the recommendation says to **keep the existing binary structure initially** and add a conservative margin.

---

## 6.3 Ramp constraints

### Before
Full physical ramp limits:
\[
R_i^{up}\cdot 30,\qquad R_i^{dn}\cdot 30
\]

### After  [R3]
Effective ramp limits become:
\[
\eta^{up}R_i^{up}\cdot 30,\qquad \eta^{dn}R_i^{dn}\cdot 30
\]
with recommended \(\eta^{up}=\eta^{dn}=0.85\).

---

## 6.4 Load-up bid ladder structure

### Before
Only monotonicity:
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}
\]

### After  [R4]
Monotonicity with active-band spacing:
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}+\Delta p^{min}
-M(2-\delta^{load}_{i,p}-\delta^{load}_{i,p+1})
\]

### Unchanged
- load-down monotonicity
- load-up price floor
- load-up price cap

---

## 6.5 FCAS enablement logic

### Before
Loose Big-\(M\) enablement coupling:
\[
Q^E \ge Q^{en,min}-M(1-z),\quad
Q^E \le Q^{en,max}+M(1-z),\quad
Q^{AS}\le Mz
\]

### After  [R5]
Tight indicator logic:
\[
z=1\Rightarrow Q^E\ge Q^{en,min},\qquad
z=1\Rightarrow Q^E\le Q^{en,max},\qquad
z=0\Rightarrow Q^{AS}=0
\]
plus reserve buffers:
\[
h^{raise}_{i,t},\; h^{lower}_{i,t}
\]

---

# 7. Full Refined Mathematical Model

The refined strategy is:

\[
\max \Pi^{ref} =
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t\in\mathcal T} (\hat P_t^E+b_E-\lambda_E\sigma_t^E)LF_iQ^E_{i,t}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P_{f,t}^{AS}Q^{AS}_{i,t,f}
-\sum_{t\in\mathcal T} C^{var,PWL}_{i,t}
-\sum_{t\in\mathcal T} C_i^{SU}v_{i,t}
-\lambda_{TV}\sum_{t=2}^{48} d^E_{i,t}
-\lambda_h^{raise}\sum_{t\in\mathcal T} h^{raise}_{i,t}
-\lambda_h^{lower}\sum_{t\in\mathcal T} h^{lower}_{i,t}
\Bigg]
\]

subject to:

- all **unchanged** original constraints:
  - C1, C2, C3a, C3b, C4, C5, C5e, C5f, C6, C7, C8, C12, C13, C19, C21, C23, C26a, C26b, C27, C28
- and the following **modified/new** constraints:

\[
p^{load}_{i,p}\le (\hat P_t^E-\kappa_E\sigma_t^E)LF_i + M(1-\alpha^{load}_{i,t,p}), \qquad \forall i,t,p
\]
\[
p^{off}_{i,p}\le (\hat P_t^E-\kappa_E\sigma_t^E)LF_i + M(1-\alpha^{off}_{i,t,p}), \qquad \forall i,t,p
\]

\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}+\Delta p^{min}
-M(2-\delta^{load}_{i,p}-\delta^{load}_{i,p+1}), \qquad \forall i,\; p=1,\dots,9
\]

\[
Q^E_{i,t}-Q^E_{i,t-1}\le \eta^{up}R_i^{up}\cdot 30,\qquad \forall i,\; t\ge2
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \eta^{dn}R_i^{dn}\cdot 30,\qquad \forall i,\; t\ge2
\]

\[
d^E_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},\qquad \forall i,\; t\ge2
\]
\[
d^E_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t},\qquad \forall i,\; t\ge2
\]

\[
z_{i,t,f}=1 \Rightarrow Q^E_{i,t}\ge Q^{en,min}_{i,f},\qquad \forall i,t,f
\]
\[
z_{i,t,f}=1 \Rightarrow Q^E_{i,t}\le Q^{en,max}_{i,f},\qquad \forall i,t,f
\]
\[
z_{i,t,f}=0 \Rightarrow Q^{AS}_{i,t,f}=0,\qquad \forall i,t,f
\]

\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}+h^{raise}_{i,t}
\le \overline Q_i^E u_{i,t},\qquad \forall i,t
\]

\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}-h^{lower}_{i,t}
\ge \underline Q_i^E u_{i,t},\qquad \forall i,t
\]

\[
h^{raise}_{i,t}\ge 0,\qquad h^{lower}_{i,t}\ge 0,\qquad \forall i,t
\]

---

# 8. Recommendation-to-Change Traceability Table

| Change | Recommendation ID | Modification |
|---|---|---|
| Replace raw \(\hat P_t^E\) objective coefficient with \(\hat P_t^E+b_E-\lambda_E\sigma_t^E\) | R1 | Robust energy-margin objective |
| Add \(d^E_{i,t}=|Q^E_{i,t}-Q^E_{i,t-1}|\) and penalty | R1 | Total-variation dispatch penalty |
| Replace C3c/C3d threshold with \((\hat P_t^E-\kappa_E\sigma_t^E)LF_i\) | R2 | Conservative soft-clearing logic within existing binary structure |
| Replace full ramp limit with derated ramp \(\eta^{up},\eta^{dn}\) | R3 | Ramp safety margin |
| Replace pure C11 monotonicity with active-band spacing constraint | R4 | Monotonicity plus minimum active-band spacing |
| Replace C22 Big-\(M\) enablement with indicator logic | R5 | Tight FCAS enablement formulation |
| Add \(h^{raise}_{i,t}, h^{lower}_{i,t}\) to C24/C25 and penalize them | R5 | Explicit FCAS reserve buffers |

---

If you want, I can next rewrite this into a **clean “final model specification” format** with numbered equations only, suitable for direct inclusion in a report or paper.
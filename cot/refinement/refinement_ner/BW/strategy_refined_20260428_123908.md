# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete decision logic** obtained by applying the recommendation report **exactly and minimally**.  
I keep the original **point-forecast input structure** unchanged in form, as required; the improvements are implemented as **bias-corrected and robustness-adjusted uses of the same point forecasts**, rather than replacing the strategy with a probabilistic forecasting framework.

---

# 1. Refinement Summary and Traceability

The refined strategy incorporates exactly the following four recommendation-driven changes:

1. **[Rec 3]** Apply an explicit **energy-price bias correction** before optimization.
2. **[Rec 1]** Replace deterministic forecast-price clearing with **robust energy-band clearing** using a conservative clearing threshold built from the bias-corrected forecast.
3. **[Rec 2]** Add an explicit **forecast-robustness penalty** to the objective using dispatch-change auxiliary variables.
4. **[Rec 4]** Add **safety margins** to ramp and enablement upper-bound constraints.

All other strategy components are **unchanged** unless explicitly noted below.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

All sets and indices are **unchanged**:

- Units: \(\mathcal I = \{1,2,3,4\}\)
- Time intervals: \(\mathcal T = \{1,\dots,288\}\)
- Energy bid bands: \(\mathcal P = \{1,\dots,10\}\)
- FCAS bid bands: \(\mathcal Q = \{1,\dots,10\}\)
- FCAS services: \(\mathcal F\), with raise/lower subsets \(\mathcal F^{\text{raise}}, \mathcal F^{\text{lower}}\)

---

## 2.2 Decision variables

### 2.2.1 Existing variables

All original decision variables are **unchanged**:

- Energy bidding:
  \[
  p^{\text{load}}_{i,p},\; p^{\text{off}}_{i,p},\; q^{\text{load}}_{i,t,p},\; q^{\text{off}}_{i,t,p},\; \delta^{\text{load}}_{i,p},\; \delta^{\text{off}}_{i,p},\; Q^{\text{self}}_{i,t}
  \]
- Clearing binaries:
  \[
  \alpha^{\text{load}}_{i,t,p},\; \alpha^{\text{off}}_{i,t,p},\; \alpha^{\text{AS}}_{i,t,q,f}
  \]
- Unit commitment:
  \[
  u_{i,t},\; v_{i,t},\; w_{i,t}
  \]
- FCAS bidding:
  \[
  p^{\text{AS}}_{i,q,f},\; q^{\text{AS}}_{i,t,q,f}
  \]
- Intermediate / auxiliary:
  \[
  Q^{\text{load}}_{i,t},\; Q^{\text{off}}_{i,t},\; Q^E_{i,t},\; Q^{\text{AS}}_{i,t,f},\; z_{i,t,f},\; C^{\text{var,PWL}}_{i,t}
  \]

### 2.2.2 New variables introduced by the refinement

#### [Rec 2] Dispatch-change auxiliary variables
To penalize forecast-exposed dispatch volatility, introduce for every \(i \in \mathcal I\), \(t \in \mathcal T\setminus\{1\}\):
\[
d^{\text{up}}_{i,t} \in \mathbb R_+, \qquad d^{\text{dn}}_{i,t} \in \mathbb R_+
\]
where:
- \(d^{\text{up}}_{i,t}\): upward change proxy in dispatched energy between \(t-1\) and \(t\)
- \(d^{\text{dn}}_{i,t}\): downward change proxy in dispatched energy between \(t-1\) and \(t\)

These are new and are used only for the robustness penalty term.

---

## 2.3 Parameters

### 2.3.1 Existing parameters

All original physical, cost, market-rule, and FCAS parameters are **unchanged**, except that the strategy no longer uses raw \(\hat P^E_t\) directly everywhere.

### 2.3.2 New parameters introduced by the refinement

#### [Rec 3] Energy-price bias correction
Introduce:
\[
b_E \ge 0
\]
where:
- \(b_E\): explicit energy-price bias correction, recommended initial value
  \[
  b_E = 9.79 \text{ USD/MWh}
  \]

Define the **bias-corrected energy price forecast**:
\[
\hat P^{E,\text{adj}}_t = \hat P^E_t - b_E, \qquad \forall t \in \mathcal T
\]

#### [Rec 1] Robust energy clearing buffer
Introduce:
\[
\kappa_t \ge 0, \qquad \forall t \in \mathcal T
\]
where:
- \(\kappa_t\): conservative energy clearing buffer; immediate implementation may use a constant value
  \[
  \kappa_t = \kappa = 12.0 \text{ USD/MWh}
  \]

Define the **effective clearing price**:
\[
\tilde P^E_t = \hat P^{E,\text{adj}}_t - \kappa_t, \qquad \forall t \in \mathcal T
\]

This preserves the point-forecast structure while making clearing more conservative.

#### [Rec 2] Robustness penalty coefficient
Introduce:
\[
\lambda_{\Delta Q} \ge 0
\]
where:
- \(\lambda_{\Delta Q}\): penalty weight on dispatch changes, recommended initial value
  \[
  \lambda_{\Delta Q} = 1.5 \text{ USD/MW per 5-minute movement}
  \]

#### [Rec 4] Ramp and enablement safety-margin parameters
Introduce:
\[
\eta^{\text{up}} \in (0,1], \qquad \eta^{\text{dn}} \in (0,1], \qquad m^{\text{en}}_{i,f} \ge 0
\]
where:
- \(\eta^{\text{up}}\): ramp-up safety factor, recommended initial value
  \[
  \eta^{\text{up}} = 0.90
  \]
- \(\eta^{\text{dn}}\): ramp-down safety factor, recommended initial value
  \[
  \eta^{\text{dn}} = 0.90
  \]
- \(m^{\text{en}}_{i,f}\): enablement upper-limit margin; immediate implementation may use
  \[
  m^{\text{en}}_{i,f} = 10 \text{ MW}, \qquad \forall i,f
  \]

---

# 3. Updated Intermediate Definitions

The original intermediate definitions remain, and the following new forecast-adjusted price definitions are added:

## 3.1 Bias-corrected energy forecast
### [Rec 3]
\[
\boxed{\hat P^{E,\text{adj}}_t = \hat P^E_t - b_E, \qquad \forall t}
\]

## 3.2 Conservative clearing price
### [Rec 1], dependent on [Rec 3]
\[
\boxed{\tilde P^E_t = \hat P^{E,\text{adj}}_t - \kappa_t, \qquad \forall t}
\]

These are inputs/derived parameters, not decision variables.

All other intermediate quantities are **unchanged**:
\[
Q^{\text{load}}_{i,t} = \sum_{p \in \mathcal P} q^{\text{load}}_{i,t,p}, \quad
Q^{\text{off}}_{i,t} = \sum_{p \in \mathcal P} q^{\text{off}}_{i,t,p}, \quad
Q^E_{i,t} = Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}
\]
\[
Q^{\text{AS}}_{i,t,f} = \sum_{q \in \mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

---

# 4. Updated Objective Function

## 4.1 Refined complete objective
### Changes: [Rec 3], [Rec 2]
### Unchanged parts: FCAS revenue, variable cost, startup cost structure

The refined objective is:

\[
\boxed{
\begin{aligned}
\max \ \Pi^{\text{ref}} = \sum_{i \in \mathcal I} \Bigg[
&\underbrace{\Delta t \sum_{t \in \mathcal T} \hat P^{E,\text{adj}}_t \cdot LF_i \cdot Q^E_{i,t}}_{\text{① Refined energy revenue, [Rec 3]}} \\
+\;&\underbrace{\Delta t \sum_{t \in \mathcal T}\sum_{f \in \mathcal F} \hat P^{\text{AS}}_{f,t}\cdot Q^{\text{AS}}_{i,t,f}}_{\text{② FCAS revenue, unchanged}} \\
-\;&\underbrace{\sum_{t \in \mathcal T} C^{\text{var,PWL}}_{i,t}}_{\text{③ Variable cost, unchanged}} \\
-\;&\underbrace{\sum_{t \in \mathcal T} C^{\text{SU}}_i \cdot v_{i,t}}_{\text{④ Startup cost, unchanged}}
\Bigg]
-\underbrace{\lambda_{\Delta Q}\sum_{i \in \mathcal I}\sum_{t=2}^{288}\left(d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t}\right)}_{\text{⑤ Dispatch-robustness penalty, [Rec 2]}}
\end{aligned}
}
\]

## 4.2 Interpretation of the objective changes

### [Rec 3] Bias-corrected energy revenue coefficient
**Before:**
\[
\Delta t \hat P^E_t LF_i Q^E_{i,t}
\]

**After:**
\[
\Delta t \hat P^{E,\text{adj}}_t LF_i Q^E_{i,t}
\]

**Why changed:** The report identifies systematic upward bias \(+9.79\) USD/MWh in energy forecasts.  
**What changed:** Raw forecast energy price is replaced by bias-corrected forecast price in the energy revenue term.  
**Expected effect:** Reduce systematic overvaluation of energy dispatch and improve realized profit robustness.

### [Rec 2] New robustness penalty
**Before:** no explicit penalty on dispatch volatility.

**After:** subtract
\[
\lambda_{\Delta Q}\sum_{i,t\ge2}(d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t})
\]

**Why changed:** The report shows the objective over-rewards forecast energy upside and lacks any robustness trade-off.  
**What changed:** A penalty is added for large inter-interval energy dispatch movement.  
**Expected effect:** Reduce overreaction to noisy price spikes, lower binding frequency of ramp/enablement constraints, and preserve operational flexibility.

---

# 5. Updated Constraint Set

Only the constraints identified in the recommendations are modified or added. All other constraints remain **unchanged**.

---

## 5.1 Energy bidding structure constraints

### (C1) Price band mutual exclusivity
**Unchanged**
\[
\delta^{\text{load}}_{i,p} + \delta^{\text{off}}_{i,p} \le 1, \qquad \forall i,p
\]

### (C2) Shared 10-band limit
**Unchanged**
\[
\sum_{p \in \mathcal P}\delta^{\text{load}}_{i,p} + \sum_{p \in \mathcal P}\delta^{\text{off}}_{i,p} \le 10, \qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero
**Unchanged**
\[
q^{\text{load}}_{i,t,p} \le \overline Q^E_i \delta^{\text{load}}_{i,p}, \qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p} \le \overline Q^E_i \delta^{\text{off}}_{i,p}, \qquad \forall i,t,p
\]

### (C3b) Uncleared band quantity forced to zero
**Unchanged**
\[
q^{\text{load}}_{i,t,p} \le \overline Q^E_i \alpha^{\text{load}}_{i,t,p}, \qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p} \le \overline Q^E_i \alpha^{\text{off}}_{i,t,p}, \qquad \forall i,t,p
\]

### (C3c) Load-up price clearing condition
### Modified by [Rec 1] and [Rec 3]

**Before:**
\[
p^{\text{load}}_{i,p} \le \hat P^E_t \cdot LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]

**After:**
\[
\boxed{
p^{\text{load}}_{i,p} \le \tilde P^E_t \cdot LF_i + M(1-\alpha^{\text{load}}_{i,t,p}), \qquad \forall i,t,p
}
\]
where
\[
\tilde P^E_t = \hat P^E_t - b_E - \kappa_t
\]

**Causal logic:**  
- [Rec 3] first removes the measured systematic optimism from the forecast.
- [Rec 1] then makes clearing more conservative by applying an additional clearing buffer.
- This reduces acceptance flips caused by forecast error and weakens the hard threshold effect identified as the root structural weakness.

### (C3d) Load-down price clearing condition
### Modified by [Rec 1] and [Rec 3]

**Before:**
\[
p^{\text{off}}_{i,p} \le \hat P^E_t \cdot LF_i + M(1-\alpha^{\text{off}}_{i,t,p})
\]

**After:**
\[
\boxed{
p^{\text{off}}_{i,p} \le \tilde P^E_t \cdot LF_i + M(1-\alpha^{\text{off}}_{i,t,p}), \qquad \forall i,t,p
}
\]

**Causal logic:** Same as for C3c.

---

### (C4) Self-dispatch level and unit commitment
**Unchanged**
\[
\underline Q^E_i u_{i,t} \le Q^{\text{self}}_{i,t} \le \overline Q^E_i u_{i,t}, \qquad \forall i,t
\]

### (C5) Intermediate variable definitions
**Unchanged**
\[
Q^{\text{load}}_{i,t} = \sum_{p \in \mathcal P} q^{\text{load}}_{i,t,p}, \quad
Q^{\text{off}}_{i,t} = \sum_{p \in \mathcal P} q^{\text{off}}_{i,t,p}, \quad
Q^E_{i,t} = Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t}, \qquad \forall i,t
\]
\[
Q^{\text{AS}}_{i,t,f} = \sum_{q \in \mathcal Q} q^{\text{AS}}_{i,t,q,f}, \qquad \forall i,t,f
\]

### (C5e) Uncleared FCAS band quantity forced to zero
**Unchanged**
\[
q^{\text{AS}}_{i,t,q,f} \le \overline Q^E_i \alpha^{\text{AS}}_{i,t,q,f}, \qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition
**Unchanged**

The report explicitly states FCAS-side divergence is not material, so no FCAS clearing change is introduced:
\[
p^{\text{AS}}_{i,q,f} \le \hat P^{\text{AS}}_{f,t} + M(1-\alpha^{\text{AS}}_{i,t,q,f}), \qquad \forall i,t,q,f
\]

### (C6) Dispatched output physical bounds
**Unchanged**
\[
\underline Q^E_i u_{i,t} \le Q^E_{i,t} \le \overline Q^E_i u_{i,t}, \qquad \forall i,t
\]

### (C7) Load-up quantity upper bound
**Unchanged**
\[
Q^{\text{load}}_{i,t} \le \overline Q^E_i - Q^{\text{self}}_{i,t}, \qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL
**Unchanged**
\[
\boxed{Q^{\text{off}}_{i,t} = Q^{\text{self}}_{i,t}}, \qquad \forall i,t
\]

### (C11) Load-up price monotonicity
**Unchanged**
\[
p^{\text{load}}_{i,p+1} \ge p^{\text{load}}_{i,p}, \qquad \forall i,\ p=1,\dots,9
\]
\[
p^{\text{load}}_{i,p} \le \overline P^{\text{MPC}} LF_i \delta^{\text{load}}_{i,p}, \qquad \forall i,p
\]

### (C12) Load-down price monotonicity and range
**Unchanged**
\[
p^{\text{off}}_{i,p+1} \ge p^{\text{off}}_{i,p}, \qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}} LF_i \le p^{\text{off}}_{i,p} \le -10^{-6}, \qquad \forall i,p
\]

### (C13) Load-up price floor
**Unchanged**
\[
c^{\text{MC}}_{i,\min} = \frac{c^{\text{fuel}}_i}{LF_i}\left[a_i + 2b_i\underline Q^E_i + 3c_i(\underline Q^E_i)^2\right] + c^{\text{VOC}}_i
\]
\[
p^{\text{load}}_{i,p} \ge c^{\text{MC}}_{i,\min} LF_i \delta^{\text{load}}_{i,p}, \qquad \forall i,p
\]

---

## 5.2 Unit physical operation constraints

### (C15) Ramp-up constraint
### Modified by [Rec 4]

**Before:**
\[
Q^E_{i,t} - Q^E_{i,t-1} \le R^{\text{up}}_i \cdot 5
\]

**After:**
\[
\boxed{
Q^E_{i,t} - Q^E_{i,t-1} \le \eta^{\text{up}} R^{\text{up}}_i \cdot 5, \qquad \forall i,\ t\ge2
}
\]

**Why changed:** The report attributes recurring sensitivity to operation too close to nominal ramp limits.  
**What changed:** Ramp-up capability is conservatively derated by a safety factor.  
**Expected effect:** Preserve slack and reduce forecast-driven active-set switching.

### (C16) Ramp-down constraint
### Modified by [Rec 4]

**Before:**
\[
Q^E_{i,t-1} - Q^E_{i,t} \le R^{\text{dn}}_i \cdot 5
\]

**After:**
\[
\boxed{
Q^E_{i,t-1} - Q^E_{i,t} \le \eta^{\text{dn}} R^{\text{dn}}_i \cdot 5, \qquad \forall i,\ t\ge2
}
\]

Same rationale as C15.

---

## 5.3 New robustness constraints for dispatch-change penalty

### (C16a) Upward change definition
### Added by [Rec 2]
\[
\boxed{
d^{\text{up}}_{i,t} \ge Q^E_{i,t} - Q^E_{i,t-1}, \qquad \forall i,\ t\ge2
}
\]

### (C16b) Downward change definition
### Added by [Rec 2]
\[
\boxed{
d^{\text{dn}}_{i,t} \ge Q^E_{i,t-1} - Q^E_{i,t}, \qquad \forall i,\ t\ge2
}
\]

### (C16c) Nonnegativity
### Added by [Rec 2]
\[
\boxed{
d^{\text{up}}_{i,t} \ge 0,\qquad d^{\text{dn}}_{i,t} \ge 0, \qquad \forall i,\ t\ge2
}
\]

These ensure
\[
d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t}
\]
acts as a linear proxy for the absolute dispatch movement \(|Q^E_{i,t}-Q^E_{i,t-1}|\).

---

## 5.4 Unit commitment constraints

All unit commitment constraints are **unchanged**, because the report explicitly indicates commitment variables \(u,v,w\) were not materially affected.

### (C26a) Startup/shutdown logic
\[
v_{i,t} - w_{i,t} = u_{i,t} - u_{i,t-1}, \qquad \forall i,t
\]

### (C26b) Startup/shutdown mutual exclusivity
\[
v_{i,t} + w_{i,t} \le 1, \qquad \forall i,t
\]

### (C27) Minimum up time
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s} \le u_{i,t}, \qquad \forall i,t
\]

### (C28) Minimum down time
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s} \le 1-u_{i,t}, \qquad \forall i,t
\]

---

## 5.5 FCAS technical feasibility constraints

### (C19) FCAS enablement price monotonicity
**Unchanged**
\[
p^{\text{AS}}_{i,q+1,f} \ge p^{\text{AS}}_{i,q,f}, \qquad \forall i,\ q=1,\dots,9,\ f
\]

### (C21) FCAS response capability upper bound
**Unchanged**
\[
Q^{\text{AS}}_{i,t,f} \le \overline R_{i,f} u_{i,t}, \qquad \forall i,t,f
\]

### (C22a) FCAS enablement lower-bound logic
**Unchanged**
\[
Q^E_{i,t} \ge Q^{\text{en,min}}_{i,f} - M(1-z_{i,t,f}), \qquad \forall i,t,f
\]

### (C22b) FCAS enablement upper-bound logic
### Modified by [Rec 4]

**Before:**
\[
Q^E_{i,t} \le Q^{\text{en,max}}_{i,f} + M(1-z_{i,t,f})
\]

**After:**
\[
\boxed{
Q^E_{i,t} \le \bigl(Q^{\text{en,max}}_{i,f} - m^{\text{en}}_{i,f}\bigr) + M(1-z_{i,t,f}), \qquad \forall i,t,f
}
\]

**Why changed:** The report identifies repeated sensitivity in enablement upper-bound constraints.  
**What changed:** A fixed MW margin is reserved below the nominal upper enablement limit.  
**Expected effect:** Reduce fragile scheduling at the edge of FCAS-energy coexistence feasibility.

### (C22c) FCAS activation linkage
**Unchanged**
\[
Q^{\text{AS}}_{i,t,f} \le M z_{i,t,f}, \qquad \forall i,t,f
\]

### (C23) Response-time-implied ramp capability constraints
**Unchanged**
\[
Q^{\text{AS}}_{i,t,f} \le R^{\text{up}}_i \tau_{i,f}, \qquad \forall i,t,\ f \in \mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f} \le R^{\text{dn}}_i \tau_{i,f}, \qquad \forall i,t,\ f \in \mathcal F^{\text{lower}}
\]

The recommendation report mentions C23 as a downstream sensitive symptom, but the explicit tuning recommendation [Rec 4] modifies only C15, C16, and C22b via safety margins. Therefore C23 is left **unchanged** in accordance with the exact correspondence principle.

---

## 5.6 Co-optimisation capacity sharing constraints

### (C24) Raise FCAS headroom constraint
**Unchanged**
\[
Q^E_{i,t} + \sum_{f \in \mathcal F^{\text{raise}}} Q^{\text{AS}}_{i,t,f}
\le \overline Q^E_i u_{i,t}, \qquad \forall i,t
\]

### (C25) Lower FCAS footroom constraint
**Unchanged**
\[
Q^E_{i,t} - \sum_{f \in \mathcal F^{\text{lower}}} Q^{\text{AS}}_{i,t,f}
\ge \underline Q^E_i u_{i,t}, \qquad \forall i,t
\]

---

# 6. Refined Strategy Logic as an Executable Decision Flow

This section restates the refined model in operational sequence.

## Step 1: Preprocess the energy price forecast
### [Rec 3]
For each interval \(t\), start from the original point forecast \(\hat P^E_t\) and compute:
\[
\hat P^{E,\text{adj}}_t = \hat P^E_t - b_E
\]
with recommended initial \(b_E = 9.79\).

**Purpose:** remove measured systematic optimism from all energy-side economics.

## Step 2: Construct the conservative energy clearing threshold
### [Rec 1], dependent on [Rec 3]
For each interval \(t\), compute:
\[
\tilde P^E_t = \hat P^{E,\text{adj}}_t - \kappa_t
\]
with recommended initial \(\kappa_t=\kappa=12.0\).

**Purpose:** avoid using the point forecast as a hard optimistic binary clearing gate.

## Step 3: Optimize unit commitment, energy bids, FCAS bids, self-dispatch, and dispatch
The optimizer chooses, for every unit \(i\), interval \(t\), energy band \(p\), FCAS band \(q\), and service \(f\):
- online/offline decisions \(u,v,w\),
- self-dispatch \(Q^{\text{self}}_{i,t}\),
- energy bid prices and quantities,
- FCAS bid prices and quantities,
- clearing indicators \(\alpha\),
- dispatch movement auxiliaries \(d^{\text{up}}, d^{\text{dn}}\),

to maximize the refined objective \(\Pi^{\text{ref}}\) subject to all unchanged and updated constraints.

## Step 4: Energy-band acceptance uses the conservative threshold
### [Rec 1] + [Rec 3]
A load-up or load-down energy band can clear only if its bid price is no greater than:
\[
\tilde P^E_t \cdot LF_i
\]
up to the Big-\(M\) formulation.

**Purpose:** reduce acceptance-state instability from forecast error.

## Step 5: Energy revenue valuation uses the bias-corrected forecast
### [Rec 3]
The economic incentive for dispatched energy uses \(\hat P^{E,\text{adj}}_t\), not raw \(\hat P^E_t\).

**Purpose:** avoid systematically overstating energy margin.

## Step 6: Dispatch volatility is penalized
### [Rec 2]
For each \(i,t\ge2\), the model internalizes the cost of changing dispatch via:
\[
\lambda_{\Delta Q}(d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t})
\]

**Purpose:** create an explicit trade-off between forecast revenue capture and robustness.

## Step 7: Physical flexibility is derated conservatively
### [Rec 4]
The optimizer must keep dispatch within:
\[
Q^E_{i,t} - Q^E_{i,t-1} \le \eta^{\text{up}}R^{\text{up}}_i\cdot 5
\]
\[
Q^E_{i,t-1} - Q^E_{i,t} \le \eta^{\text{dn}}R^{\text{dn}}_i\cdot 5
\]
and, when FCAS service \(f\) is active,
\[
Q^E_{i,t} \le \bigl(Q^{\text{en,max}}_{i,f}-m^{\text{en}}_{i,f}\bigr)+M(1-z_{i,t,f})
\]

**Purpose:** preserve buffer against forecast-driven mis-scheduling.

---

# 7. Complete Refined Optimization Model

For completeness, the refined optimization is:

## Maximize
\[
\boxed{
\begin{aligned}
\Pi^{\text{ref}}=
\sum_{i \in \mathcal I} \Bigg[
&\Delta t\sum_{t \in \mathcal T}\hat P^{E,\text{adj}}_t LF_i Q^E_{i,t}
+\Delta t\sum_{t \in \mathcal T}\sum_{f \in \mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}\\
&-\sum_{t \in \mathcal T}C^{\text{var,PWL}}_{i,t}
-\sum_{t \in \mathcal T}C^{\text{SU}}_i v_{i,t}
\Bigg]
-\lambda_{\Delta Q}\sum_{i \in \mathcal I}\sum_{t=2}^{288}(d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t})
\end{aligned}
}
\]

subject to:

### Forecast preprocessing definitions
\[
\hat P^{E,\text{adj}}_t = \hat P^E_t - b_E, \qquad \forall t
\]
\[
\tilde P^E_t = \hat P^{E,\text{adj}}_t - \kappa_t, \qquad \forall t
\]

### Original unchanged constraints
C1, C2, C3a, C3b, C4, C5, C5e, C5f, C6, C7, C8, C11, C12, C13, C26a, C26b, C27, C28, C19, C21, C22a, C22c, C23, C24, C25.

### Modified constraints
\[
p^{\text{load}}_{i,p} \le \tilde P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p}), \qquad \forall i,t,p
\]
\[
p^{\text{off}}_{i,p} \le \tilde P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p}), \qquad \forall i,t,p
\]
\[
Q^E_{i,t} - Q^E_{i,t-1} \le \eta^{\text{up}}R^{\text{up}}_i \cdot 5, \qquad \forall i,\ t\ge2
\]
\[
Q^E_{i,t-1} - Q^E_{i,t} \le \eta^{\text{dn}}R^{\text{dn}}_i \cdot 5, \qquad \forall i,\ t\ge2
\]
\[
Q^E_{i,t} \le (Q^{\text{en,max}}_{i,f} - m^{\text{en}}_{i,f}) + M(1-z_{i,t,f}), \qquad \forall i,t,f
\]

### New robustness constraints
\[
d^{\text{up}}_{i,t} \ge Q^E_{i,t} - Q^E_{i,t-1}, \qquad \forall i,\ t\ge2
\]
\[
d^{\text{dn}}_{i,t} \ge Q^E_{i,t-1} - Q^E_{i,t}, \qquad \forall i,\ t\ge2
\]
\[
d^{\text{up}}_{i,t} \ge 0,\qquad d^{\text{dn}}_{i,t} \ge 0, \qquad \forall i,\ t\ge2
\]

---

# 8. Before-vs-After Comparison

## 8.1 Energy forecast usage
### Before
Raw \(\hat P^E_t\) was used directly in:
- energy revenue term,
- energy band clearing constraints.

### After
### [Rec 3]
Raw \(\hat P^E_t\) is replaced by:
\[
\hat P^{E,\text{adj}}_t = \hat P^E_t - b_E
\]
in energy-side forecast usage.

### Effect
This removes the measured systematic forecast optimism from the strategy input.

---

## 8.2 Energy clearing logic
### Before
Clearing relied on a hard threshold at the raw point forecast:
\[
p \le \hat P^E_t LF_i + M(1-\alpha)
\]

### After
### [Rec 1] + [Rec 3]
Clearing uses a conservative threshold:
\[
p \le \tilde P^E_t LF_i + M(1-\alpha), \qquad
\tilde P^E_t = \hat P^E_t - b_E - \kappa_t
\]

### Effect
The strategy remains point-forecast based, but becomes less sensitive to small forecast errors near the acceptance boundary.

---

## 8.3 Objective structure
### Before
The objective rewarded energy forecast upside with no explicit robustness cost.

### After
### [Rec 2]
A dispatch-change penalty is added:
\[
-\lambda_{\Delta Q}\sum_{i,t\ge2}(d^{\text{up}}_{i,t}+d^{\text{dn}}_{i,t})
\]

### Effect
The optimizer explicitly trades off forecast revenue against dispatch instability.

---

## 8.4 Physical constraints
### Before
Ramp and enablement upper limits used full nominal values.

### After
### [Rec 4]
These limits are conservatively derated:
\[
R^{\text{up}}_i \to \eta^{\text{up}}R^{\text{up}}_i,\qquad
R^{\text{dn}}_i \to \eta^{\text{dn}}R^{\text{dn}}_i
\]
\[
Q^{\text{en,max}}_{i,f} \to Q^{\text{en,max}}_{i,f} - m^{\text{en}}_{i,f}
\]

### Effect
The schedule retains positive operating headroom and becomes less fragile to forecast error.

---

# 9. Unchanged Components Explicitly Confirmed

To satisfy the minimal modification principle, the following are explicitly **unchanged**:

- Forecast-input form remains **point forecast based**.
- FCAS price forecast usage remains unchanged.
- FCAS clearing logic remains unchanged.
- Unit commitment logic and startup/shutdown structure remain unchanged.
- PWL variable-cost formulation remains unchanged.
- Load-up/load-down band structure remains unchanged.
- Shared 10-band bidding rule remains unchanged.
- Self-dispatch and load-down equality \(Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t}\) remains unchanged.
- Raise/lower FCAS co-optimisation constraints remain unchanged.
- Energy and FCAS bid monotonicity constraints remain unchanged.
- Response-time FCAS capability constraints remain unchanged.

These are not modified because the recommendation report did not call for structural changes to them.

---

# 10. Final Refined Strategy Statement

The refined strategy remains a **multi-unit, point-forecast-driven MILP co-optimisation** of energy and FCAS bids for Bayswater, but with four targeted improvements:

1. **[Rec 3]** First, the input energy forecast is **bias-corrected**:
   \[
   \hat P^{E,\text{adj}}_t=\hat P^E_t-b_E
   \]
2. **[Rec 1]** Second, energy band clearing is made **robustly conservative** using:
   \[
   \tilde P^E_t=\hat P^{E,\text{adj}}_t-\kappa_t
   \]
   in the energy clearing constraints.
3. **[Rec 2]** Third, the objective adds a **dispatch-volatility penalty** so the optimizer does not over-chase forecast price spikes.
4. **[Rec 4]** Fourth, ramp and enablement upper limits are **derated by safety margins** to keep more operational slack.

Together, these changes directly target the report’s identified root cause: excessive energy-side sensitivity to biased forecasts and hard forecast-driven clearing, while leaving the FCAS logic and the rest of the optimization structure unchanged where the report found no material issue.

If you want, I can next present this refined model in a **clean numbered mathematical formulation only**, with all constraints renumbered consistently from start to finish.
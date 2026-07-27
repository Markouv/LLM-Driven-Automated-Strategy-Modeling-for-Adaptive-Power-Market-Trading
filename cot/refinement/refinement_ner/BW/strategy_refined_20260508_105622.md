# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **complete refined strategy logic** obtained by applying the improvement recommendations **exactly and only as stated** in the report.  
I preserve the original **point-forecast-based optimization framework** and refine it with the recommended robustness layers.

---

# 1. Scope of Changes and Traceability

The refined model incorporates the following recommendation-driven changes:

- **[Rec 1]** Replace raw point-forecast energy arbitrage revenue with a **conservative effective energy valuation**.
- **[Rec 2]** Add **load-up bid floor margins** and **minimum band step margins**.
- **[Rec 3]** Add an **intertemporal movement penalty**.
- **[Rec 4]** Replace the hard binary FCAS enablement cliff with **continuous derating based on headroom/footroom**.
- **[Rec 5]** Add **minimum-load** and **lower-FCAS operating safety margins**.
- **[Rec 6]** Move from a single-shot daily solve to a **rolling re-optimization framework with frozen near-term decisions**.

All other logic not explicitly changed by the recommendations is **unchanged**.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and Indices

All original sets remain **unchanged**:

- Units: \(\mathcal I=\{1,2,3,4\}\)
- Trading intervals: \(\mathcal T=\{1,\dots,48\}\)
- Energy bid bands: \(\mathcal P=\{1,\dots,10\}\)
- FCAS bid bands: \(\mathcal Q=\{1,\dots,10\}\)
- FCAS services: \(\mathcal F\)
- Raise services: \(\mathcal F^{\text{raise}}\)
- Lower services: \(\mathcal F^{\text{lower}}\)

For rolling optimization under **[Rec 6]**, define:

- \(\mathcal T_k=\{k,k+1,\dots,48\}\): optimization horizon when re-solving at decision epoch \(k\)
- \(\mathcal T_k^{\text{freeze}}=\{k,\dots,\min(48,k+h_f-1)\}\): frozen near-term intervals
- \(h_f\): freeze horizon in intervals, recommended \(h_f=2\)  **[Rec 6]**

---

## 2.2 Decision Variables

## 2.2.1 Original variables retained

The following original decision variables remain **unchanged** unless noted later:

- Energy bid prices and quantities:
  \[
  p^{\text{load}}_{i,p},\quad p^{\text{off}}_{i,p},\quad q^{\text{load}}_{i,t,p},\quad q^{\text{off}}_{i,t,p},\quad \delta^{\text{load}}_{i,p},\quad \delta^{\text{off}}_{i,p},\quad Q^{\text{self}}_{i,t}
  \]
- Price-clearing binaries:
  \[
  \alpha^{\text{load}}_{i,t,p},\quad \alpha^{\text{off}}_{i,t,p},\quad \alpha^{\text{AS}}_{i,t,q,f}
  \]
- Unit commitment variables:
  \[
  u_{i,t},\quad v_{i,t},\quad w_{i,t}
  \]
- FCAS bid variables:
  \[
  p^{\text{AS}}_{i,q,f},\quad q^{\text{AS}}_{i,t,q,f}
  \]
- Intermediate quantities:
  \[
  Q^{\text{load}}_{i,t},\quad Q^{\text{off}}_{i,t},\quad Q^E_{i,t},\quad Q^{\text{AS}}_{i,t,f},\quad C^{\text{var,PWL}}_{i,t}
  \]

## 2.2.2 Removed variable

Per **[Rec 4]**, the following variable is removed:

- \(z_{i,t,f}\): binary FCAS enablement indicator  
  **Reason:** the hard binary FCAS enablement cliff is replaced by continuous derating.

---

## 2.2.3 New decision variables

### A. Ramp movement variables **[Rec 3]**
For all \(i\in\mathcal I\), \(t\in\mathcal T,\ t\ge 2\):
\[
r^{\text{up}}_{i,t} \ge 0,\qquad r^{\text{dn}}_{i,t} \ge 0
\]
where:
- \(r^{\text{up}}_{i,t}\): upward movement magnitude proxy between \(t-1\) and \(t\)
- \(r^{\text{dn}}_{i,t}\): downward movement magnitude proxy between \(t-1\) and \(t\)

### B. Continuous FCAS enablement derating variables **[Rec 4]**
For all \(i,t,f\):
\[
H_{i,t,f}^{\text{en}} \ge 0,\qquad F_{i,t,f}^{\text{en}} \ge 0
\]
where:
- \(H_{i,t,f}^{\text{en}}\): enablement headroom available relative to upper enablement limit
- \(F_{i,t,f}^{\text{en}}\): enablement footroom available relative to lower enablement limit

These are the linearized nonnegative variables corresponding to:
\[
(Q^{\text{en,max}}_{i,f}-Q^E_{i,t})_+,\qquad (Q^E_{i,t}-Q^{\text{en,min}}_{i,f})_+
\]

---

## 2.3 Updated Parameters

## 2.3.1 Original parameters retained unchanged

All original physical, cost, market-rule, and most forecast inputs remain **unchanged**, except where explicitly refined below.

---

## 2.3.2 New parameters for robust energy valuation **[Rec 1]**

For each interval \(t\in\mathcal T\):

- \(\tilde P^E_t\): conservative effective energy valuation used in the objective

Global robustness inputs:

- \(\text{flag}^{\text{valid}} \in \{0,1\}\): forecast validity flag  
  Recommended initial value: \(\text{flag}^{\text{valid}}=0\) (invalid) **[Rec 1]**
- \(RMSE_E\): energy forecast RMSE  
  Recommended value: \(1146.08\) **[Rec 1]**
- \(MBE_E\): energy forecast mean bias error  
  Recommended value: \(116.23\) **[Rec 1]**
- \(\lambda_{\text{rmse}}\): RMSE haircut multiplier  
  Recommended value: \(0.25\) **[Rec 1]**
- \(\lambda_{\text{bias}}\): bias haircut multiplier  
  Recommended value: \(1.0\) **[Rec 1]**
- \(P^{\text{rob}}_{\text{floor}}\): lower floor for robust effective energy valuation
- \(P^{\text{rule}}_t\): fallback rule-based energy valuation series used when forecast validity is invalid **[Rec 1]**

The refined effective energy valuation is:
\[
\tilde P^E_t=
\begin{cases}
\max\!\left(P^{\text{rob}}_{\text{floor}},\ \hat P^E_t-\lambda_{\text{rmse}}RMSE_E-\lambda_{\text{bias}}MBE_E\right), & \text{if } \text{flag}^{\text{valid}}=1\\[1mm]
P^{\text{rule}}_t, & \text{if } \text{flag}^{\text{valid}}=0
\end{cases}
\]

This preserves the point-forecast-input architecture, but uses a conservative valuation layer as recommended.

---

## 2.3.3 New parameters for load-up bid margins **[Rec 2]**

For each load-up band \(p\in\mathcal P\):

- \(m^{\text{floor}}_p\): additional floor margin on load-up bid band \(p\)
- \(m^{\text{step}}_p\): minimum incremental spacing between adjacent load-up bid bands

Recommended initial values **[Rec 2]**:
\[
m^{\text{floor}}_p=[0,0,0,0,5,5,10,15,15,15]\ \text{USD/MWh}
\]
\[
m^{\text{step}}_p=[0,0,0,0,2,2,2,2,2]\ \text{USD/MWh},\qquad p=1,\dots,9
\]

---

## 2.3.4 New parameter for movement penalty **[Rec 3]**

- \(\gamma^{\text{move}}\): penalty per MW of intertemporal output movement

Recommended initial value:
\[
\gamma^{\text{move}}=8.0\ \text{USD/MW}
\]

---

## 2.3.5 New parameter for FCAS derating slope **[Rec 4]**

For each service \(f\in\mathcal F\):

- \(\kappa_f \ge 0\): continuous enablement scaling coefficient
- \(\kappa'_f \ge 0\): lower-side continuous enablement scaling coefficient

Following the recommendation, the initial setting is:
\[
\kappa_f=\kappa'_f=1.0,\qquad \forall f\in\mathcal F
\]

---

## 2.3.6 New safety margin parameters **[Rec 5]**

For each unit \(i\in\mathcal I\):

- \(m^{\min}_i\): minimum-output safety margin
- \(m^{\text{lower}}_i\): lower-FCAS footroom safety margin

Recommended initial values:
\[
m^{\min}_i=10\ \text{MW},\qquad m^{\text{lower}}_i=15\ \text{MW}
\]

---

## 2.3.7 New rolling-optimization fixed-state parameters **[Rec 6]**

At decision epoch \(k\), for frozen intervals \(t\in \mathcal T_k^{\text{freeze}}\):

- \(\bar Q^E_{i,t}\): fixed dispatch level
- \(\bar u_{i,t}\): fixed commitment status
- optionally \(\bar b_{i,t}\): fixed submitted bid decisions, if required operationally

These are exogenous inputs passed into each rolling re-optimization.

---

# 3. Refined Objective Function

## 3.1 Updated complete objective

The refined objective is:

\[
\max \quad \Pi^{\text{ref}}=
\sum_{i\in\mathcal I}
\Bigg[
\underbrace{\Delta t\sum_{t\in\mathcal T}\tilde P^E_t\cdot LF_i\cdot Q^E_{i,t}}_{\text{Energy revenue with conservative valuation [Rec 1]}}
+
\underbrace{\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}\cdot Q^{\text{AS}}_{i,t,f}}_{\text{FCAS revenue, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}}_{\text{Variable cost, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T} C^{\text{SU}}_i v_{i,t}}_{\text{Startup cost, unchanged}}
\Bigg]
-
\underbrace{\gamma^{\text{move}}\sum_{i\in\mathcal I}\sum_{t=2}^{48}\left(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t}\right)}_{\text{Movement penalty [Rec 3]}}
\]

### Comparison with the original objective

### Before
\[
\max \Pi =
\sum_{i,t}\Delta t\, \hat P^E_t LF_i Q^E_{i,t}
+\sum_{i,t,f}\Delta t\, \hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-\sum_{i,t}C^{\text{var,PWL}}_{i,t}
-\sum_{i,t}C^{\text{SU}}_i v_{i,t}
\]

### After
Two changes only:

1. **Raw energy price \(\hat P^E_t\) is replaced by conservative effective energy valuation \(\tilde P^E_t\)**  
   Source: **[Rec 1]**

2. **A movement penalty term is added**  
   Source: **[Rec 3]**

All FCAS revenue, variable-cost, and startup-cost terms are **unchanged**.

### Causal logic
- **[Rec 1]** reduces overreaction to invalid energy forecasts by weakening and stabilizing the energy revenue coefficients.
- **[Rec 3]** makes rapid trajectory changes economically costly, so the optimizer no longer treats the physical ramp envelope as free arbitrage optionality.

---

# 4. Refined Constraint Set

Below, constraints are grouped into:
- **unchanged constraints**
- **modified constraints**
- **new constraints**
- **removed constraints**

---

## 4.1 Energy bidding structure

## 4.1.1 Unchanged constraints

The following remain **unchanged**:

### (C1) Price band mutual exclusivity
\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,\qquad \forall i,p
\]

### (C2) Shared 10-band limit
\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}+\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}\le 10,\qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\delta^{\text{load}}_{i,p},\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i\delta^{\text{off}}_{i,p},\qquad \forall i,t,p
\]

### (C3b) Uncleared band quantity forced to zero
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\alpha^{\text{load}}_{i,t,p},\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i\alpha^{\text{off}}_{i,t,p},\qquad \forall i,t,p
\]

### (C3c) Load-up price clearing condition
\[
p^{\text{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p}),\qquad \forall i,t,p
\]

### (C3d) Load-down price clearing condition
\[
p^{\text{off}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p}),\qquad \forall i,t,p
\]

These clearing constraints are **unchanged** because no recommendation instructed changing market-clearing logic itself.

### (C5) Intermediate definitions
\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p},\qquad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p}
\]
\[
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},\qquad
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

### (C5e) Uncleared FCAS band quantity forced to zero
\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i\,\alpha^{\text{AS}}_{i,t,q,f},\qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition
\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),\qquad \forall i,t,q,f
\]

### (C7) Load-up quantity upper bound
\[
Q^{\text{load}}_{i,t}\le \overline Q^E_i-Q^{\text{self}}_{i,t},\qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL
\[
Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t},\qquad \forall i,t
\]

### (C12) Load-down price monotonicity and range
\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}}LF_i\le p^{\text{off}}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

---

## 4.1.2 Modified constraints for load-up bids **[Rec 2]**

### Original (before)
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
p^{\text{load}}_{i,p}\ge c^{\text{MC}}_{i,\min}LF_i\delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

### Refined (after)

#### (C11\(^\star\)) Load-up price monotonicity with step margin
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}+m^{\text{step}}_p,\qquad \forall i,\ p=1,\dots,9
\]

and the activation-linked upper bound remains **unchanged**:
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}}LF_i\delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

#### (C13\(^\star\)) Load-up price floor with band-specific margin
\[
p^{\text{load}}_{i,p}\ge \left(c^{\text{MC}}_{i,\min}+m^{\text{floor}}_p\right)LF_i\delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

### Causal logic
- **Why modified:** upper load bands were too close to forecast-clearing thresholds.
- **What changed:** explicit band floor margins and adjacent band spacing were added.
- **Expected effect:** fewer bid-stack flips and less threshold-driven sensitivity in C11/C13.  
  Source: **[Rec 2]**

---

## 4.2 Unit physical operation constraints

## 4.2.1 Modified lower-bound constraints **[Rec 5]**

### Original (before)

From (C4):
\[
\underline Q^E_i u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i u_{i,t}
\]

From (C6):
\[
\underline Q^E_i u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t}
\]

### Refined (after)

#### (C4\(^\star\)) Self-dispatch level with minimum-output margin
\[
(\underline Q^E_i+m^{\min}_i)u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

#### (C6\(^\star\)) Dispatched output physical bounds with minimum-output margin
\[
(\underline Q^E_i+m^{\min}_i)u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

### Causal logic
- **Why modified:** the model repeatedly sat on the minimum-load edge with no buffer.
- **What changed:** both SDL and dispatched output lower bounds are increased by \(m^{\min}_i\).
- **Expected effect:** reduced near-binding fragility at minimum load.  
  Source: **[Rec 5]**

---

## 4.2.2 Ramp envelope constraints unchanged, but supplemented **[Rec 3]**

The original physical ramp constraints remain **unchanged**:

### (C15) Ramp-up
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30,\qquad \forall i,\ t\ge 2
\]

### (C16) Ramp-down
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30,\qquad \forall i,\ t\ge 2
\]

This is important: **[Rec 3] did not instruct changing plant physics**.  
Instead, it adds an economic movement penalty through new variables and constraints below.

---

## 4.2.3 New movement-tracking constraints **[Rec 3]**

For all \(i,\ t\ge 2\):

### (C15a\(^\star\)) Upward movement definition
\[
r^{\text{up}}_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1}
\]

### (C16a\(^\star\)) Downward movement definition
\[
r^{\text{dn}}_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t}
\]

with
\[
r^{\text{up}}_{i,t}\ge 0,\qquad r^{\text{dn}}_{i,t}\ge 0
\]

### Causal logic
- **Why added:** the original model used the full ramp envelope as zero-cost optionality.
- **What changed:** movement variables quantify dispatch changes and are penalized in the objective.
- **Expected effect:** smoother, less forecast-chasing dispatch paths.  
  Source: **[Rec 3]**

---

## 4.3 Unit commitment constraints

The following remain **unchanged**:

### (C26a) Startup/shutdown logic
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t
\]

### (C26b) Startup/shutdown mutual exclusivity
\[
v_{i,t}+w_{i,t}\le 1,\qquad \forall i,t
\]

### (C27) Minimum up time
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},\qquad \forall i,t
\]

### (C28) Minimum down time
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},\qquad \forall i,t
\]

No recommendation required changes to startup/shutdown formulation.

---

## 4.4 FCAS technical feasibility

## 4.4.1 Unchanged constraints

### (C19) FCAS enablement price monotonicity
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},\qquad \forall i,\ q=1,\dots,9,\ f\in\mathcal F
\]

### (C21) FCAS response capability upper bound
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f
\]

### (C23) Response-time-implied ramp capability
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

These remain **unchanged**.

---

## 4.4.2 Removed constraints **[Rec 4]**

The following original binary-threshold enablement constraints are removed:

### Removed (former C22)
\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^{\text{AS}}_{i,t,f}\le M z_{i,t,f},\qquad \forall i,t,f
\]

### Reason for removal
The report explicitly requires replacing the hard binary enablement cliff with continuous derating.  
Source: **[Rec 4]**

---

## 4.4.3 New continuous FCAS derating constraints **[Rec 4]**

For all \(i,t,f\):

### (C22a\(^\star\)) Enablement headroom upper bound
\[
H_{i,t,f}^{\text{en}} \le Q^{\text{en,max}}_{i,f}-Q^E_{i,t}+\overline Q^E_i(1-u_{i,t})
\]

### (C22b\(^\star\)) Enablement footroom upper bound
\[
F_{i,t,f}^{\text{en}} \le Q^E_{i,t}-Q^{\text{en,min}}_{i,f}+\overline Q^E_i(1-u_{i,t})
\]

### (C22c\(^\star\)) Nonnegativity
\[
H_{i,t,f}^{\text{en}}\ge 0,\qquad F_{i,t,f}^{\text{en}}\ge 0
\]

### (C22d\(^\star\)) FCAS limited by derated headroom
\[
Q^{\text{AS}}_{i,t,f}\le \kappa_f H_{i,t,f}^{\text{en}}
\]

### (C22e\(^\star\)) FCAS limited by derated footroom
\[
Q^{\text{AS}}_{i,t,f}\le \kappa'_f F_{i,t,f}^{\text{en}}
\]

Recommended initial calibration:
\[
\kappa_f=\kappa'_f=1.0,\qquad \forall f
\]

### Interpretation
These constraints implement:
\[
Q^{\text{AS}}_{i,t,f}\le \kappa_f (Q^{\text{en,max}}_{i,f}-Q^E_{i,t})_+
\]
\[
Q^{\text{AS}}_{i,t,f}\le \kappa'_f (Q^E_{i,t}-Q^{\text{en,min}}_{i,f})_+
\]
in linearized form.

### Causal logic
- **Why modified:** small forecast-driven dispatch changes were causing binary enablement flips.
- **What changed:** FCAS feasibility now varies continuously with energy dispatch.
- **Expected effect:** removal of cliff-edge switching and more stable FCAS-energy co-optimization.  
  Source: **[Rec 4]**

---

## 4.5 Co-optimisation capacity sharing constraints

## 4.5.1 Raise headroom remains unchanged

### (C24) Raise FCAS headroom
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

No recommendation changed this constraint.

---

## 4.5.2 Lower FCAS footroom modified **[Rec 5]**

### Original (before)
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}\ge \underline Q^E_i u_{i,t},\qquad \forall i,t
\]

### Refined (after)

#### (C25\(^\star\)) Lower FCAS footroom with safety margin
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}\ge (\underline Q^E_i+m^{\text{lower}}_i)u_{i,t},\qquad \forall i,t
\]

### Causal logic
- **Why modified:** lower-FCAS operation was repeatedly too close to the minimum-loading boundary.
- **What changed:** added explicit footroom buffer \(m^{\text{lower}}_i\).
- **Expected effect:** less fragility in lower FCAS allocation near minimum load.  
  Source: **[Rec 5]**

---

## 4.6 Rolling re-optimization constraints **[Rec 6]**

Recommendation 6 changes the **decision process architecture**, not the one-period physics.  
Thus, the base optimization model above is solved repeatedly over a rolling horizon.

At decision epoch \(k\), solve the model over \(t\in\mathcal T_k=\{k,\dots,48\}\) with updated forecasts and with frozen near-term decisions.

### New fixed-state constraints

For all \(i\) and frozen intervals \(t\in\mathcal T_k^{\text{freeze}}\):

#### (R1) Frozen dispatch
\[
Q^E_{i,t}=\bar Q^E_{i,t}
\]

#### (R2) Frozen commitment
\[
u_{i,t}=\bar u_{i,t}
\]

If required by operational implementation, fixed bid decisions may also be imposed:

#### (R3) Optional frozen bid decisions
\[
\text{relevant bid variables at }(i,t)\text{ are fixed to submitted values}
\]

The recommendation explicitly mentions fixed dispatch and commitment; fixed bids are optional if already submitted.

### Decision flow under rolling optimization

At each decision epoch \(k=1,2,\dots,48\) with step size \(s^{\text{reopt}}=1\) interval:

1. Update energy and FCAS forecast inputs for \(t\in\mathcal T_k\).
2. Build the refined optimization model over the remaining horizon.
3. Freeze decisions for the next \(h_f=2\) intervals:
   \[
   t\in \{k,k+1\}
   \]
4. Solve for the remaining horizon.
5. Implement only the immediate operationally relevant decision(s).
6. Advance to epoch \(k+1\) and repeat.

### Causal logic
- **Why modified:** a one-shot full-day solve locks in late-horizon decisions against an invalid, serially correlated forecast.
- **What changed:** late-horizon decisions are repeatedly refreshed, while near-term committed states are frozen.
- **Expected effect:** lower forecast-exposure duration and reduced late-horizon instability.  
  Source: **[Rec 6]**

---

# 5. Complete Refined Model Summary

For completeness, the refined optimization model consists of:

## Objective
\[
\max \Pi^{\text{ref}}=
\sum_{i}
\Bigg[
\Delta t\sum_t \tilde P^E_t LF_i Q^E_{i,t}
+\Delta t\sum_t\sum_f \hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-\sum_t C^{\text{var,PWL}}_{i,t}
-\sum_t C^{\text{SU}}_i v_{i,t}
\Bigg]
-\gamma^{\text{move}}\sum_i\sum_{t\ge2}(r^{\text{up}}_{i,t}+r^{\text{dn}}_{i,t})
\]
with \(\tilde P^E_t\) defined by **[Rec 1]**.

## Constraints
- Original energy bid structure constraints: **unchanged**, except C11 and C13 modified by **[Rec 2]**
- Original physical lower bounds C4 and C6 modified by **[Rec 5]**
- Original ramp envelope C15/C16: **unchanged**
- New movement-tracking constraints added by **[Rec 3]**
- Unit commitment constraints: **unchanged**
- FCAS binary enablement constraints C22: **removed**
- Continuous FCAS derating constraints C22\(^\star\): added by **[Rec 4]**
- Raise headroom C24: **unchanged**
- Lower footroom C25 modified by **[Rec 5]**
- Rolling-horizon fixed-state constraints added at implementation level by **[Rec 6]**

---

# 6. Comparative Explanation: Before vs After

## 6.1 Energy valuation logic
- **Before:** energy output was monetized directly at \(\hat P^E_t\).
- **After [Rec 1]:** energy output is monetized at a conservative value \(\tilde P^E_t\), or at a rule-based fallback value when the forecast is invalid.

**Effect:** the model no longer optimizes against raw, statistically invalid arbitrage signals.

---

## 6.2 Load-up bid stack logic
- **Before:** monotonicity was weak:
  \[
  p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}
  \]
  and the bid floor was only:
  \[
  p^{\text{load}}_{i,p}\ge c^{\text{MC}}_{i,\min}LF_i\delta^{\text{load}}_{i,p}
  \]
- **After [Rec 2]:** upper bands have explicit extra floor margins and adjacent step margins.

**Effect:** the upper bid stack is moved away from noisy forecast-clearing thresholds.

---

## 6.3 Dispatch trajectory logic
- **Before:** ramping within physical bounds was effectively free.
- **After [Rec 3]:** physical ramp bounds remain unchanged, but movement is penalized economically.

**Effect:** the model can still ramp physically, but only when the value is strong enough to justify the movement penalty.

---

## 6.4 FCAS enablement logic
- **Before:** FCAS feasibility switched via binary variable \(z_{i,t,f}\), creating a hard cliff.
- **After [Rec 4]:** FCAS enablement depends continuously on available headroom and footroom.

**Effect:** small changes in \(Q^E_{i,t}\) now lead to smooth FCAS feasibility changes instead of discrete flips.

---

## 6.5 Minimum-load and lower-FCAS edge behavior
- **Before:** operation could sit exactly at \(\underline Q^E_i\).
- **After [Rec 5]:** operation must remain above minimum load by \(m^{\min}_i\), and lower FCAS must preserve an additional \(m^{\text{lower}}_i\) buffer.

**Effect:** reduced fragility near the minimum-loading boundary.

---

## 6.6 Time architecture
- **Before:** one daily solve over all 48 intervals.
- **After [Rec 6]:** rolling re-optimization over the remaining horizon, with frozen near-term commitments.

**Effect:** reduced exposure to late-horizon forecast error and better adaptation to updated information.

---

# 7. Final Executable Decision Logic

The refined strategy is executed as follows:

## Step 1: At each decision epoch \(k\)
Use the latest point forecasts:
- \(\hat P^E_t\) for energy
- \(\hat P^{\text{AS}}_{f,t}\) for FCAS
for all \(t\in\mathcal T_k\).

## Step 2: Build conservative energy valuation **[Rec 1]**
For each \(t\in\mathcal T_k\):
\[
\tilde P^E_t=
\begin{cases}
\max\!\left(P^{\text{rob}}_{\text{floor}},\ \hat P^E_t-\lambda_{\text{rmse}}RMSE_E-\lambda_{\text{bias}}MBE_E\right), & \text{if forecast valid}\\
P^{\text{rule}}_t, & \text{if forecast invalid}
\end{cases}
\]

## Step 3: Solve the refined optimization problem
Choose:
- unit commitment \(u,v,w\)
- self-dispatch \(Q^{\text{self}}\)
- energy bid prices and quantities
- FCAS bids and quantities
- dispatch profile \(Q^E\)
- movement variables \(r^{\text{up}},r^{\text{dn}}\)
- continuous FCAS derating variables \(H^{\text{en}},F^{\text{en}}\)

to maximize \(\Pi^{\text{ref}}\), subject to all refined constraints.

## Step 4: Freeze near-term operational decisions **[Rec 6]**
For the next \(h_f=2\) intervals, fix dispatch/commitment to committed values in the next re-solve.

## Step 5: Advance one interval and repeat
Re-run the refined model at the next interval with updated forecasts and updated fixed states.

---

If you want, I can also rewrite this into a more formal **“paper-style model specification”** with numbered refined constraints \((RC1), (RC2), \dots\) and a compact formulation block.
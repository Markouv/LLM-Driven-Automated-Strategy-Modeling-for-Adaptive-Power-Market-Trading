# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic** obtained by modifying the current model **only where required by the recommendation report**.  
For every change, I explicitly identify the source recommendation ID and state what remains **unchanged**.

---

## 1. Refinement Summary and Traceability

### Change set adopted
- **[Rec 1]** Replace hard forecast-threshold energy clearing with **buffered soft-clearing**
- **[Rec 2]** Apply **bias correction and safety margin** to the energy price forecast before using it in the model
- **[Rec 3]** Derate usable ramp limits to preserve an **operating buffer**
- **[Rec 4]** Replace the deterministic energy-revenue term with a **downside-robust weighted energy-revenue term**

### Unchanged parts
The following parts are **unchanged** because the recommendations do not request modifications there:
- Set definitions \(\mathcal I,\mathcal T,\mathcal P,\mathcal Q,\mathcal F\)
- FCAS bid structure and FCAS technical feasibility logic, except that FCAS logic still co-optimizes with the updated energy decisions
- Unit commitment logic \(u,v,w\), minimum up/down times
- Energy bid monotonicity logic C11/C12
- Load-down equals self-dispatch rule C8
- Capacity-sharing constraints C24/C25
- PWL variable-cost approximation
- Startup cost treatment
- Forecast-input form remains **point forecast based**, as in the original strategy

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices
All sets and indices are **unchanged**:

\[
\mathcal I=\{1,2,3,4\},\quad
\mathcal T=\{1,\dots,288\},\quad
\mathcal P=\{1,\dots,10\},\quad
\mathcal Q=\{1,\dots,10\},\quad
\mathcal F
\]

with raise/lower FCAS subsets unchanged.

---

## 2.2 Decision variables

### 2.2.1 Existing decision variables
All original decision variables remain **unchanged**:
- Energy bid prices and quantities:
  \[
  p^{\text{load}}_{i,p},\; p^{\text{off}}_{i,p},\; q^{\text{load}}_{i,t,p},\; q^{\text{off}}_{i,t,p},\;
  \delta^{\text{load}}_{i,p},\; \delta^{\text{off}}_{i,p},\; Q^{\text{self}}_{i,t}
  \]
- Clearing binaries:
  \[
  \alpha^{\text{load}}_{i,t,p},\; \alpha^{\text{off}}_{i,t,p},\; \alpha^{\text{AS}}_{i,t,q,f}
  \]
- Unit commitment variables:
  \[
  u_{i,t},\; v_{i,t},\; w_{i,t}
  \]
- FCAS variables:
  \[
  p^{\text{AS}}_{i,q,f},\; q^{\text{AS}}_{i,t,q,f}
  \]
- Auxiliary and cost variables:
  \[
  z_{i,t,f},\; C^{\text{var,PWL}}_{i,t}
  \]

### 2.2.2 New decision variables
#### [Rec 1]
To implement buffered soft-clearing, introduce nonnegative slack variables:

\[
s^{\text{clr,load}}_{i,t,p}\ge 0,\qquad \forall i,t,p
\]

\[
s^{\text{clr,off}}_{i,t,p}\ge 0,\qquad \forall i,t,p
\]

**Meaning:**  
These variables measure the extent to which a load-up or load-down band is allowed to clear despite being above the buffered energy-price threshold. They convert the previous all-or-nothing clearing cliff into a penalized soft violation.

---

## 2.3 Intermediate variables

### Existing intermediate variables
The following remain **unchanged**:

\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p}
\]

\[
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p}
\]

\[
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t}
\]

\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

### New forecast-adjusted price expressions
#### [Rec 2]
Define the **bias-corrected and safety-margined energy-price input**:

\[
\tilde P^E_t=\hat P^E_t-b_E-m_E,\qquad \forall t\in\mathcal T
\]

where:
- \(b_E\) = energy-price bias correction
- \(m_E\) = energy-price safety margin

Recommended initial values from the report:

\[
b_E=1.92,\qquad m_E=3.93
\]

so that initially:

\[
\tilde P^E_t=\hat P^E_t-5.85
\]

### New robust energy-revenue components
#### [Rec 4]
Define the base and downside energy-revenue terms:

\[
\text{Rev}^{\text{base}}
=
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}
\tilde P^E_t\cdot LF_i\cdot Q^E_{i,t}
\]

\[
\text{Rev}^{\text{down}}
=
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}
(\tilde P^E_t-\eta^E)\cdot LF_i\cdot Q^E_{i,t}
\]

where \(\eta^E\) is the downside energy-price shock magnitude.  
Recommended initial value:

\[
\eta^E = 15.71
\]

Then define the robustified energy revenue:

\[
\text{Rev}^{E,\text{rob}}
=
(1-\lambda^{\text{dn}})\text{Rev}^{\text{base}}
+\lambda^{\text{dn}}\text{Rev}^{\text{down}}
\]

with recommended initial value:

\[
\lambda^{\text{dn}}=0.4
\]

---

## 2.4 Parameters

### Existing parameters
All original physical, cost, FCAS, and market-rule parameters are **unchanged**, except where the recommendations require replacing the effective energy-price input or ramp limits.

### New parameters
#### [Rec 1] Buffered soft-clearing parameters
- \(\epsilon^E\): energy-price clearing buffer in USD/MWh  
- \(\lambda^{\text{clr}}\): penalty coefficient on soft-clearing slack

Recommended initial values:

\[
\epsilon^E=8,\qquad \lambda^{\text{clr}}=50
\]

#### [Rec 2] Energy-price correction parameters
- \(b_E\): forecast bias correction
- \(m_E\): forecast safety margin

Recommended initial values:

\[
b_E=1.92,\qquad m_E=3.93
\]

#### [Rec 3] Ramp derating parameters
- \(\rho^{\text{up}}\in[0,1)\): ramp-up derating factor
- \(\rho^{\text{dn}}\in[0,1)\): ramp-down derating factor

Recommended initial values:

\[
\rho^{\text{up}}=\rho^{\text{dn}}=0.10
\]

#### [Rec 4] Downside-robust objective parameters
- \(\lambda^{\text{dn}}\in[0,1]\): downside weighting parameter
- \(\eta^E\): downside energy-price shock magnitude

Recommended initial values:

\[
\lambda^{\text{dn}}=0.4,\qquad \eta^E=15.71
\]

### Derived ramp limits
#### [Rec 3]
Define derated 5-minute usable ramp limits:

\[
\overline R^{\text{up,usable}}_i=(1-\rho^{\text{up}})R^{\text{up}}_i\cdot 5
\]

\[
\overline R^{\text{dn,usable}}_i=(1-\rho^{\text{dn}})R^{\text{dn}}_i\cdot 5
\]

These replace the previous full-physical ramp limits in the inter-interval dispatch constraints.

---

# 3. Updated Constraint Set

## 3.1 Energy bidding structure constraints

### (C1) Price band mutual exclusivity
**Unchanged**
\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,\qquad \forall i,p
\]

### (C2) Shared 10-band limit
**Unchanged**
\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}
+
\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}
\le 10,\qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero
**Unchanged**
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\cdot \delta^{\text{load}}_{i,p},\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i\cdot \delta^{\text{off}}_{i,p},\qquad \forall i,t,p
\]

### (C3b) Uncleared band quantity forced to zero
**Unchanged**
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\cdot \alpha^{\text{load}}_{i,t,p},\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i\cdot \alpha^{\text{off}}_{i,t,p},\qquad \forall i,t,p
\]

### (C3c') Buffered soft load-up price clearing
#### Modified from original C3c
**Source:** [Rec 1] and [Rec 2]

Before, the load-up clearing test was:
\[
p^{\text{load}}_{i,p}\le \hat P^E_t\cdot LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]

After refinement, it becomes:
\[
\boxed{
p^{\text{load}}_{i,p}
\le
(\tilde P^E_t-\epsilon^E)\cdot LF_i
+
M(1-\alpha^{\text{load}}_{i,t,p})
+
s^{\text{clr,load}}_{i,t,p}
,\qquad \forall i,t,p
}
\]

**Causal logic:**  
- [Rec 2] first replaces the raw price forecast \(\hat P^E_t\) with the corrected forecast \(\tilde P^E_t\), because the report identifies a positive forecast bias and excessive aggressiveness from using the raw forecast.
- [Rec 1] then introduces a further clearing buffer \(\epsilon^E\) and a nonnegative slack \(s^{\text{clr,load}}_{i,t,p}\).  
This makes a band “safely clearable” only when it sits below a buffered price threshold, while allowing limited soft violation at an explicit penalty cost.

### (C3d') Buffered soft load-down price clearing
#### Modified from original C3d
**Source:** [Rec 1] and [Rec 2]

Before:
\[
p^{\text{off}}_{i,p}\le \hat P^E_t\cdot LF_i + M(1-\alpha^{\text{off}}_{i,t,p})
\]

After refinement:
\[
\boxed{
p^{\text{off}}_{i,p}
\le
(\tilde P^E_t-\epsilon^E)\cdot LF_i
+
M(1-\alpha^{\text{off}}_{i,t,p})
+
s^{\text{clr,off}}_{i,t,p}
,\qquad \forall i,t,p
}
\]

**Causal logic:**  
Same logic as C3c': replace raw price with corrected price, then apply buffered soft-clearing to reduce binary acceptance instability near the forecast threshold.

### (C4) Self-dispatch level and unit commitment
**Unchanged**
\[
\underline Q^E_i\cdot u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i\cdot u_{i,t},\qquad \forall i,t
\]

### (C5) Intermediate-variable definitions
**Unchanged**
\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P}q^{\text{load}}_{i,t,p},\quad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P}q^{\text{off}}_{i,t,p},\quad
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t}
\]
\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q}q^{\text{AS}}_{i,t,q,f}
\]

### (C5e) Uncleared FCAS band quantity forced to zero
**Unchanged**
\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i\cdot \alpha^{\text{AS}}_{i,t,q,f},\qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition
**Unchanged**
\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),\qquad \forall i,t,q,f
\]

The report does not recommend FCAS-price modifications, so this remains as is.

### (C6) Dispatched output physical bounds
**Unchanged**
\[
\underline Q^E_i\cdot u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i\cdot u_{i,t},\qquad \forall i,t
\]

### (C7) Load-up quantity upper bound
**Unchanged**
\[
Q^{\text{load}}_{i,t}\le \overline Q^E_i-Q^{\text{self}}_{i,t},\qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL
**Unchanged**
\[
\boxed{Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t}},\qquad \forall i,t
\]

### (C11) Load-up price monotonicity
**Unchanged**
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}}\cdot LF_i\cdot \delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

### (C12) Load-down price monotonicity and range
**Unchanged**
\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}}\cdot LF_i\le p^{\text{off}}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

### (C13) Load-up price floor
**Unchanged**
\[
c^{\text{MC}}_{i,\min}
=
\frac{c^{\text{fuel}}_i}{LF_i}
\left[a_i+2b_i\underline Q^E_i+3c_i(\underline Q^E_i)^2\right]
+c^{\text{VOC}}_i
\]
\[
p^{\text{load}}_{i,p}\ge c^{\text{MC}}_{i,\min}\cdot LF_i\cdot \delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

---

## 3.2 Unit physical operation constraints

### (C15') Derated ramp-up constraint
#### Modified from original C15
**Source:** [Rec 3]

Before:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 5
\]

After:
\[
\boxed{
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho^{\text{up}})R^{\text{up}}_i\cdot 5
=
\overline R^{\text{up,usable}}_i,\qquad \forall i,\ t\ge 2
}
\]

**Causal logic:**  
The recommendation states the physical ramp equation is correct, but the model should not consume 100% of ramp capability under uncertain price forecasts. The derating factor \(\rho^{\text{up}}\) reserves operating flexibility and reduces forecast-chasing.

### (C16') Derated ramp-down constraint
#### Modified from original C16
**Source:** [Rec 3]

Before:
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 5
\]

After:
\[
\boxed{
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho^{\text{dn}})R^{\text{dn}}_i\cdot 5
=
\overline R^{\text{dn,usable}}_i,\qquad \forall i,\ t\ge 2
}
\]

**Causal logic:**  
Same as ramp-up: preserve a margin for real-time flexibility instead of allowing the optimizer to fully exhaust physical ramp-down capability.

---

## 3.3 Unit commitment constraints
All unit commitment constraints are **unchanged**.

### (C26a) Startup/shutdown logic
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t
\]

### (C26b) Mutual exclusivity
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

The report explicitly indicates commitment variables are stable, so no changes are introduced here.

---

## 3.4 FCAS technical feasibility constraints
All FCAS feasibility constraints are **unchanged**.

### (C19) FCAS enablement price monotonicity
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},\qquad \forall i,q=1,\dots,9,f
\]

### (C21) FCAS response capability upper bound
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}\cdot u_{i,t},\qquad \forall i,t,f
\]

### (C22) FCAS enablement limit constraints
\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^{\text{AS}}_{i,t,f}\le Mz_{i,t,f},\qquad \forall i,t,f
\]

### (C23) Response-time-implied ramp capability
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i\cdot \tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i\cdot \tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

No recommendation requests changing FCAS forecast treatment or FCAS technical feasibility.

---

## 3.5 Co-optimisation capacity-sharing constraints
These remain **unchanged**.

### (C24) Raise FCAS headroom
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}\le \overline Q^E_i\cdot u_{i,t},\qquad \forall i,t
\]

### (C25) Lower FCAS footroom
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}\ge \underline Q^E_i\cdot u_{i,t},\qquad \forall i,t
\]

---

# 4. Updated Objective Function

## 4.1 Original objective components that remain unchanged
The following objective components are **unchanged**:
- FCAS revenue term
- PWL variable cost term
- Startup cost term

So:
\[
\text{Rev}^{\text{AS}}
=
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}
\hat P^{\text{AS}}_{f,t}\cdot Q^{\text{AS}}_{i,t,f}
\]

\[
\text{Cost}^{\text{var}}
=
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}C^{\text{var,PWL}}_{i,t}
\]

\[
\text{Cost}^{\text{SU}}
=
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}C^{\text{SU}}_i\cdot v_{i,t}
\]

## 4.2 Modified energy-revenue treatment
### [Rec 2] + [Rec 4]
The deterministic spot revenue using raw \(\hat P^E_t\) is replaced in two steps:

1. **[Rec 2]** use corrected energy price \(\tilde P^E_t\) instead of \(\hat P^E_t\)
2. **[Rec 4]** replace single-scenario revenue with downside-weighted robust revenue

Thus:

\[
\text{Rev}^{\text{base}}
=
\Delta t\sum_{i,t}\tilde P^E_t LF_i Q^E_{i,t}
\]

\[
\text{Rev}^{\text{down}}
=
\Delta t\sum_{i,t}(\tilde P^E_t-\eta^E)LF_iQ^E_{i,t}
\]

\[
\text{Rev}^{E,\text{rob}}
=
(1-\lambda^{\text{dn}})\text{Rev}^{\text{base}}
+\lambda^{\text{dn}}\text{Rev}^{\text{down}}
\]

## 4.3 Added soft-clearing penalty
### [Rec 1]
Introduce a penalty on the total soft-clearing slack:

\[
\text{Penalty}^{\text{clr}}
=
\lambda^{\text{clr}}
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{p\in\mathcal P}
\left(
s^{\text{clr,load}}_{i,t,p}
+
s^{\text{clr,off}}_{i,t,p}
\right)
\]

This penalty discourages excessive use of soft-clearing and preserves the economic meaning of the clearing buffer.

## 4.4 Refined complete objective
The refined model solves:

\[
\boxed{
\max \Pi^{\text{ref}}
=
\text{Rev}^{E,\text{rob}}
+
\text{Rev}^{\text{AS}}
-
\text{Cost}^{\text{var}}
-
\text{Cost}^{\text{SU}}
-
\text{Penalty}^{\text{clr}}
}
\]

Expanding fully:

\[
\boxed{
\begin{aligned}
\max \Pi^{\text{ref}}=
&(1-\lambda^{\text{dn}})
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}
\tilde P^E_t LF_i Q^E_{i,t}
\\
&+
\lambda^{\text{dn}}
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}
(\tilde P^E_t-\eta^E)LF_i Q^E_{i,t}
\\
&+
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}
\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
\\
&-
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}C^{\text{var,PWL}}_{i,t}
-
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}C^{\text{SU}}_iv_{i,t}
\\
&-
\lambda^{\text{clr}}
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{p\in\mathcal P}
\left(
s^{\text{clr,load}}_{i,t,p}+s^{\text{clr,off}}_{i,t,p}
\right)
\end{aligned}
}
\]

---

# 5. Complete Refined Decision Logic in Natural Language

## Step 1: Correct the raw energy-price forecast before optimization
### [Rec 2]
For every interval \(t\), the strategy does **not** optimize directly against the raw point forecast \(\hat P^E_t\).  
Instead, it uses a corrected forecast:

\[
\tilde P^E_t=\hat P^E_t-b_E-m_E
\]

This explicitly removes the measured positive bias and adds a safety margin, reducing systematic overvaluation of marginal energy output.

**Unchanged:** FCAS forecast inputs remain \(\hat P^{AS}_{f,t}\).

---

## Step 2: Build energy bids with the same 10-band structure as before
The load-up/load-down bidding framework remains **unchanged**:
- at most 10 shared energy bands per unit,
- mutual exclusivity between load-up and load-down activation in the same band,
- monotone energy prices across bands,
- load-up price floor at marginal cost,
- load-down prices remain negative.

Thus, the model still produces a valid NEM-style energy bid stack for each unit.

---

## Step 3: Replace hard energy-price clearing with buffered soft-clearing
### [Rec 1], built on [Rec 2]
Previously, an energy band could clear whenever its offered price was at or below the forecast price threshold, creating a hard acceptance cliff.

Now, for each unit \(i\), interval \(t\), and band \(p\):
- the relevant benchmark is the **corrected** energy price \(\tilde P^E_t\),
- a further robustness buffer \(\epsilon^E\) is subtracted,
- if a band sits above that buffered threshold, it may still clear only by consuming soft-clearing slack,
- that slack is penalized in the objective.

This means the strategy now distinguishes between:
1. **comfortably clearable bands**: below the buffered threshold,
2. **borderline bands**: can still be used, but only at explicit penalty cost,
3. **clearly uneconomic bands**: not worth clearing.

This preserves the point-forecast structure while reducing discontinuous acceptance flips caused by small price forecast errors.

---

## Step 4: Preserve physical and market consistency of dispatch
All original structural relationships remain:
- dispatched energy equals load-up plus load-down quantity,
- self-dispatch determines the load-down volume,
- dispatch must stay within unit min/max limits,
- FCAS enablement remains feasible only when technical and co-optimization constraints are satisfied.

So the strategy remains fully executable and internally consistent across all intervals and units.

---

## Step 5: Reserve ramp flexibility by derating usable ramp limits
### [Rec 3]
For each unit and each pair of adjacent intervals, the model no longer uses the full physical ramp rate as the optimization boundary.  
Instead, it uses only a fraction:

\[
(1-\rho^{\text{up}})R^{\text{up}}_i\cdot 5,\qquad
(1-\rho^{\text{dn}})R^{\text{dn}}_i\cdot 5
\]

This creates an operating buffer against forecast error, making the energy trajectory less likely to sit on fragile ramp boundaries.

**Unchanged:** the physical interpretation of ramping remains the same; only the usable optimization limit is tightened.

---

## Step 6: Optimize against a downside-aware energy valuation
### [Rec 4], built on [Rec 2]
The model no longer maximizes a purely deterministic forecast-value energy revenue.  
Instead, it values energy output using a weighted combination of:
- a **base** corrected-price revenue view,
- a **downside** corrected-price-less-shock revenue view.

Mathematically:

\[
\text{Rev}^{E,\text{rob}}
=
(1-\lambda^{\text{dn}})\text{Rev}^{\text{base}}
+\lambda^{\text{dn}}\text{Rev}^{\text{down}}
\]

This means the optimizer gives lower marginal value to energy output in periods where profitability depends too heavily on forecast prices being exactly right. The effect is to prefer more robust dispatch positions without changing the forecast-input format from point forecast to probabilistic forecast.

---

# 6. Comparative Explanation: Before vs After

## 6.1 Energy price used by the model
### Before
\[
\hat P^E_t
\]
was used directly in:
- spot revenue
- C3c load-up clearing
- C3d load-down clearing

### After
#### [Rec 2]
\[
\tilde P^E_t=\hat P^E_t-b_E-m_E
\]
is used as the effective energy-price input to the energy decision logic and robust energy valuation.

**Why changed:** raw forecast had positive bias and high error.  
**Expected effect:** less aggressive bids and dispatch.

---

## 6.2 Energy clearing logic
### Before
Hard threshold:
\[
p \le \hat P^E_t LF_i + M(1-\alpha)
\]
This creates binary acceptance flips.

### After
#### [Rec 1] + [Rec 2]
Buffered soft threshold:
\[
p \le (\tilde P^E_t-\epsilon^E)LF_i + M(1-\alpha) + s^{clr}
\]
with objective penalty:
\[
-\lambda^{clr}\sum s^{clr}
\]

**Why changed:** to reduce discontinuity and instability in \(\alpha\), \(Q^{\text{self}}\), \(Q^{\text{load}}\), \(Q^{\text{off}}\), and \(Q^E\).  
**Expected effect:** smoother clearing behavior near the price threshold.

---

## 6.3 Ramp usage
### Before
Full physical ramp rates:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{up}\cdot 5
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{dn}\cdot 5
\]

### After
#### [Rec 3]
Derated usable ramp rates:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho^{up})R_i^{up}\cdot 5
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho^{dn})R_i^{dn}\cdot 5
\]

**Why changed:** to avoid repeatedly operating on forecast-sensitive ramp boundaries.  
**Expected effect:** smoother dispatch path and more redispatch flexibility.

---

## 6.4 Objective treatment of energy-price uncertainty
### Before
Deterministic spot revenue:
\[
\Delta t\sum_{i,t}\hat P^E_t LF_iQ^E_{i,t}
\]

### After
#### [Rec 4], on corrected prices from [Rec 2]
Robust weighted revenue:
\[
(1-\lambda^{dn})\Delta t\sum_{i,t}\tilde P^E_t LF_iQ^E_{i,t}
+
\lambda^{dn}\Delta t\sum_{i,t}(\tilde P^E_t-\eta^E)LF_iQ^E_{i,t}
\]

plus soft-clearing penalty from [Rec 1].

**Why changed:** the original objective had no downside protection against energy-price forecast error.  
**Expected effect:** reduced forecast-to-actual profit erosion.

---

# 7. Complete Refined Model Statement

The refined Bayswater joint bidding model is:

## Maximize
\[
\Pi^{\text{ref}}
=
\text{Rev}^{E,\text{rob}}
+
\text{Rev}^{AS}
-
\text{Cost}^{var}
-
\text{Cost}^{SU}
-
\text{Penalty}^{clr}
\]

subject to:
- all original energy bidding constraints C1, C2, C3a, C3b, C4, C5, C5e, C6, C7, C8, C11, C12, C13,
- with **C3c and C3d replaced** by buffered soft-clearing constraints C3c' and C3d',
- all original unit commitment constraints C26a, C26b, C27, C28 unchanged,
- all original FCAS feasibility constraints C19, C21, C22, C23 unchanged,
- all original co-optimization constraints C24, C25 unchanged,
- with **C15 and C16 replaced** by derated ramp constraints C15' and C16'.

The model remains a **complete point-forecast-based joint optimization** over:
- all units \(i\in\mathcal I\),
- all trading intervals \(t\in\mathcal T\),
- all energy bands \(p\in\mathcal P\),
- all FCAS bands \(q\in\mathcal Q\),
- all FCAS services \(f\in\mathcal F\).

---

# 8. Recommended Initial Calibration Values

Using only the values explicitly recommended in the report:

### [Rec 1]
\[
\epsilon^E=8,\qquad \lambda^{clr}=50
\]

### [Rec 2]
\[
b_E=1.92,\qquad m_E=3.93
\]

### [Rec 3]
\[
\rho^{up}=\rho^{dn}=0.10
\]

### [Rec 4]
\[
\lambda^{dn}=0.4,\qquad \eta^E=15.71
\]

---

If you want, I can next reformat this into a **clean “final strategy specification” document** with numbered equations only, suitable for direct inclusion in a methodology report.
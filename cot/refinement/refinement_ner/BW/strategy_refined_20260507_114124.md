# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic** obtained by modifying the current model **only where required by the recommendation report**. Each change is explicitly traced to its source recommendation ID. Any logic not mentioned in the recommendations is marked **unchanged**.

---

# 1. Refinement Overview

## 1.1 Core redesign summary

The refined strategy implements the following recommendation-backed changes:

1. **[Rec 1]** Replace deterministic single-forecast energy valuation and forecast-clearing logic with **scenario-based revenue valuation** in the core optimization.
2. **[Rec 2]** Remove **endogenous binary energy bid-band optimization** from the core model and move to **dispatch-first, post-optimization energy bid reconstruction**.
3. **[Rec 3]** Add **ramp safety margins** and **nonnegative ramp slack variables** with an explicit penalty in the objective.
4. **[Rec 4]** Remove binary FCAS enablement switching \(z_{i,t,f}\) and replace it with **continuous asymmetric enablement derating**.
5. **[Rec 5]** Apply **rolling empirical bias correction and clipping** to the energy-price forecast inputs before scenario construction / use.

These changes preserve the overall **optimization-based**, **multi-unit**, **co-optimized energy and FCAS dispatch** structure, but alter the parts that the report identified as structurally unstable.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

The following sets are **unchanged unless noted**:

- Units: \(\mathcal I=\{1,2,3,4\}\)
- Trading intervals: \(\mathcal T=\{1,\dots,48\}\)
- FCAS band indices: \(\mathcal Q=\{1,\dots,10\}\)
- FCAS services: \(\mathcal F\)
- Raise services: \(\mathcal F^{\text{raise}}\subset\mathcal F\)
- Lower services: \(\mathcal F^{\text{lower}}\subset\mathcal F\)

### New set introduced by [Rec 1]

- \(\Omega=\{1,\dots,S\}\): set of price scenarios

### Energy price-band set

- \(\mathcal P=\{1,\dots,10\}\): **unchanged as a market-format set used in post-optimization bid reconstruction, but no longer part of the core optimization variables**.  
  Source: **[Rec 2]**

---

## 2.2 Decision variables

## 2.2.1 Core optimization variables

### Energy / dispatch variables
- \(Q^{\text{self}}_{i,t}\in\mathbb R_+\): self-dispatch level of unit \(i\) at interval \(t\)
- \(Q^E_{i,t}\in\mathbb R_+\): dispatched energy output of unit \(i\) at interval \(t\)

These are **unchanged in role**, but now the core model optimizes dispatch directly rather than through endogenous energy bid-band clearing.  
Source: **[Rec 2]**

### Unit commitment variables
- \(u_{i,t}\in\{0,1\}\): online status
- \(v_{i,t}\in\{0,1\}\): startup indicator
- \(w_{i,t}\in\{0,1\}\): shutdown indicator

**Unchanged.**

### FCAS variables
- \(p^{\text{AS}}_{i,q,f}\in[0,\overline P^{\text{MPC}}]\): FCAS bid price for service \(f\), band \(q\)
- \(q^{\text{AS}}_{i,t,q,f}\in\mathbb Z_+\): FCAS bid quantity in band \(q\)
- \(\alpha^{\text{AS}}_{i,t,q,f}\in\{0,1\}\): whether FCAS band \(q\) clears
- \(Q^{\text{AS}}_{i,t,f}\in\mathbb R_+\): total enabled FCAS quantity

These remain in the core model. FCAS price-band optimization is **unchanged**, except enablement feasibility is modified by [Rec 4].

### New ramp robustness variables introduced by [Rec 3]
- \(s^{\text{up}}_{i,t}\in\mathbb R_+\): upward ramp slack for \(t\ge2\)
- \(s^{\text{dn}}_{i,t}\in\mathbb R_+\): downward ramp slack for \(t\ge2\)

These allow controlled violation of the tightened internal ramp buffer, with penalty.  
Source: **[Rec 3]**

### New FCAS derating auxiliary variables introduced by [Rec 4]
For raise services \(f\in\mathcal F^{\text{raise}}\):
- \(H^{\text{raise}}_{i,t,f}\in\mathbb R_+\): effective derated raise enablement headroom

For lower services \(f\in\mathcal F^{\text{lower}}\):
- \(H^{\text{lower}}_{i,t,f}\in\mathbb R_+\): effective derated lower enablement footroom

These replace the binary FCAS eligibility switch \(z_{i,t,f}\).  
Source: **[Rec 4]**

---

## 2.2.2 Variables removed from the core optimization

The following original energy-bidding variables are **removed from the optimization core** and become part of a **post-optimization bid reconstruction step**:

- \(p^{\text{load}}_{i,p}\)
- \(p^{\text{off}}_{i,p}\)
- \(q^{\text{load}}_{i,t,p}\)
- \(q^{\text{off}}_{i,t,p}\)
- \(\delta^{\text{load}}_{i,p}\)
- \(\delta^{\text{off}}_{i,p}\)
- \(\alpha^{\text{load}}_{i,t,p}\)
- \(\alpha^{\text{off}}_{i,t,p}\)

Source: **[Rec 2]**

Also removed from the core model:
- \(z_{i,t,f}\)

Source: **[Rec 4]**

---

## 2.3 Intermediate variables

### Unchanged
- \(Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}\)
- \(C^{\text{var,PWL}}_{i,t}\): PWL approximation of variable cost

### Removed from core optimization
The following are no longer core optimization intermediates:
- \(Q^{\text{load}}_{i,t}\)
- \(Q^{\text{off}}_{i,t}\)

Reason: energy bid clearing is no longer solved endogenously.  
Source: **[Rec 2]**

---

## 2.4 Parameters

## 2.4.1 Original parameters retained unchanged

All unit physical parameters, startup parameters, market rule parameters, FCAS capability parameters, and PWL cost parameters are **unchanged**, except where noted below.

---

## 2.4.2 Updated energy price inputs from [Rec 5]

Let the raw point forecast be:
\[
\hat P^{E,\text{raw}}_t
\]

Introduce the rolling bias-corrected and clipped energy price input:
\[
\tilde P^E_t
=
\operatorname{clip}\!\left(
\hat P^{E,\text{raw}}_t + b^{E,\text{roll}},
\ \hat P^{E,\text{raw}}_t + \ell^{E,\text{clip}},
\ \hat P^{E,\text{raw}}_t + u^{E,\text{clip}}
\right)
\]

where:
- \(b^{E,\text{roll}}\): rolling empirical energy-price bias correction
- \(\ell^{E,\text{clip}}\): lower residual clipping bound
- \(u^{E,\text{clip}}\): upper residual clipping bound

Recommended initial values from the report:
- \(b^{E,\text{roll}}=+4.67\) USD/MWh
- \(\ell^{E,\text{clip}}=-50.70\) USD/MWh
- \(u^{E,\text{clip}}=34.75\) USD/MWh

Source: **[Rec 5]**

---

## 2.4.3 Scenario parameters introduced by [Rec 1]

For each scenario \(\omega\in\Omega\):
- \(P^{E,\omega}_t\): energy price scenario at interval \(t\)
- \(P^{\text{AS},\omega}_{f,t}\): FCAS price scenario for service \(f\) at interval \(t\)
- \(\pi_\omega\): scenario probability, with
\[
\sum_{\omega\in\Omega}\pi_\omega=1,\qquad \pi_\omega\ge0
\]

Scenario construction:
\[
P^{E,\omega}_t = \tilde P^E_t + \epsilon^\omega_t
\]
where \(\epsilon^\omega_t\) is drawn from empirical residual quantiles.

Recommended initial design:
- \(S=5\)
- residual quantiles: P5, P25, P50, P75, P95
- probabilities:
\[
(\pi_1,\pi_2,\pi_3,\pi_4,\pi_5)=(0.1,0.2,0.4,0.2,0.1)
\]

Source: **[Rec 1]**

---

## 2.4.4 Ramp robustness parameters introduced by [Rec 3]

- \(\eta^{\text{up}}_i\in[0,1)\): upward ramp safety margin
- \(\eta^{\text{dn}}_i\in[0,1)\): downward ramp safety margin
- \(\lambda^{\text{ramp}}>0\): ramp slack penalty in USD/MW

Recommended initial values:
- \(\eta^{\text{up}}_i=0.10\)
- \(\eta^{\text{dn}}_i=0.10\)
- \(\lambda^{\text{ramp}}=75\)

Source: **[Rec 3]**

---

## 2.4.5 FCAS derating parameters introduced by [Rec 4]

For each unit \(i\) and service \(f\):
- \(m^{\text{raise}}_{i,f}\ge0\): raise enablement margin in MW
- \(m^{\text{lower}}_{i,f}\ge0\): lower enablement margin in MW
- \(\beta^{\text{raise}}_{i,f}\ge0\): raise derating slope
- \(\beta^{\text{lower}}_{i,f}\ge0\): lower derating slope

Recommended initial values:
- \(m^{\text{raise}}_{i,f}=20\) MW
- \(m^{\text{lower}}_{i,f}=20\) MW
- \(\beta^{\text{raise}}_{i,f}=1.0\)
- \(\beta^{\text{lower}}_{i,f}=1.0\)

Source: **[Rec 4]**

---

## 2.4.6 Post-optimization energy bid reconstruction parameters introduced by [Rec 2]

For each energy band \(p\in\mathcal P\):
- \(\rho_p\): energy-band risk premium, in USD/MWh
- \(\bar Q_{i,p}\): cumulative dispatch breakpoint for unit \(i\), with
\[
0=\bar Q_{i,0}\le \bar Q_{i,1}\le\cdots\le \bar Q_{i,10}=\overline Q^E_i
\]

Recommended initial risk premium ladder:
\[
\rho = [0,2,4,6,8,10,15,20,30,50]
\]

Source: **[Rec 2]**

---

# 3. Updated Objective Function

## 3.1 Refined objective

The original deterministic energy revenue term is replaced by **scenario-based expected revenue**, and a ramp slack penalty is added.

\[
\max \ \Pi^{\text{ref}}
=
\sum_{\omega\in\Omega}\pi_\omega
\Bigg[
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} P^{E,\omega}_t LF_i Q^E_{i,t}
+
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} P^{\text{AS},\omega}_{f,t} Q^{\text{AS}}_{i,t,f}
\Bigg]
-
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
-
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C^{\text{SU}}_i v_{i,t}
-
\lambda^{\text{ramp}}\sum_{i\in\mathcal I}\sum_{t=2}^{48}\left(s^{\text{up}}_{i,t}+s^{\text{dn}}_{i,t}\right)
\]

Source:
- scenario valuation: **[Rec 1]**
- ramp slack penalty: **[Rec 3]**

### Important contrast with the original model
- **Before:** the model monetized energy using a single point forecast \(\hat P^E_t\).
- **After:** the model monetizes energy and FCAS using **scenario-weighted expected prices**.
- **Before:** no penalty existed for commercially fragile ramp-chasing.
- **After:** ramp excursions beyond the internal safety buffer are penalized.

### Unchanged objective components
- Variable generation cost via PWL approximation: **unchanged**
- Startup cost term: **unchanged**

---

# 4. Updated Constraint Set

---

## 4.1 Energy bidding structure in the core model

## 4.1.1 Constraints removed from the core optimization

The following original energy bid-band constraints are removed from the optimization core:

- **(C1)** Price band mutual exclusivity
- **(C2)** Shared 10-band limit
- **(C3a–C3d)** Energy band activation / clearing constraints
- **(C5)** definitions involving \(Q^{\text{load}}_{i,t}\), \(Q^{\text{off}}_{i,t}\), \(Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t}\)
- **(C7)** load-up quantity upper bound
- **(C8)** load-down quantity equals SDL
- **(C11)** load-up price monotonicity
- **(C12)** load-down price monotonicity and range
- **(C13)** load-up price floor

Source: **[Rec 2]**, and for forecast-clearing removal also **[Rec 1]**

### Why these are removed
- **[Rec 2]** explicitly requires replacing endogenous binary energy bid-band optimization with dispatch-first bid reconstruction.
- **[Rec 1]** explicitly requires removing direct dependence of the core solve on bid-clearing binaries for revenue recognition.

---

## 4.1.2 Replacement core energy-dispatch formulation

Because energy offer clearing is no longer solved internally, the core model directly chooses physically feasible dispatch:
\[
\underline Q^E_i\,u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

This keeps the original physical dispatch envelope and preserves executable dispatch logic.

This is the refined version of original **(C6)** and remains **unchanged in form**:
\[
\underline Q^E_i\,u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i\,u_{i,t}
\qquad \forall i,t
\]

Source: **unchanged**

### Self-dispatch level
\[
\underline Q^E_i\,u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

This is original **(C4)** and is **unchanged**.  
Source: **unchanged**

> Operationally, \(Q^{\text{self}}_{i,t}\) remains available as the internal self-dispatch reference used for later bid reconstruction, but it is no longer linked to endogenous load-off band clearing.

---

## 4.2 Unit physical operation constraints

## 4.2.1 Ramp constraints: modified per [Rec 3]

### Before
Original hard physical ramp limits:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30
\]

### After
Introduce internal ramp safety margins and nonnegative slack:

\[
Q^E_{i,t}-Q^E_{i,t-1}
\le
(1-\eta^{\text{up}}_i)R^{\text{up}}_i\cdot 30 + s^{\text{up}}_{i,t},
\qquad \forall i,\ t\ge2
\]

\[
Q^E_{i,t-1}-Q^E_{i,t}
\le
(1-\eta^{\text{dn}}_i)R^{\text{dn}}_i\cdot 30 + s^{\text{dn}}_{i,t},
\qquad \forall i,\ t\ge2
\]

\[
s^{\text{up}}_{i,t}\ge0,\qquad s^{\text{dn}}_{i,t}\ge0,
\qquad \forall i,\ t\ge2
\]

Source: **[Rec 3]**

### Causal logic
- The report found the original ramp equations physically correct but commercially too aggressive under noisy prices.
- The refinement therefore does **not delete ramping logic**.
- Instead, it reserves an internal buffer \(\eta\) and allows exceptional use beyond that buffer only via penalized slack.

### Expected effect
More stable dispatch trajectories and fewer forecast-induced ramp-boundary solutions.

---

## 4.3 Unit commitment constraints

The unit commitment logic is **unchanged**:

### Startup/shutdown logic
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t
\]

### Startup/shutdown mutual exclusivity
\[
v_{i,t}+w_{i,t}\le1,\qquad \forall i,t
\]

### Minimum up time
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},
\qquad \forall i,t
\]

### Minimum down time
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},
\qquad \forall i,t
\]

Source: **unchanged**

---

## 4.4 FCAS bidding and clearing constraints

## 4.4.1 FCAS band monotonicity and clearing

These remain **unchanged**:

### FCAS price monotonicity
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f\in\mathcal F
\]

### FCAS cleared quantity definition
\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,f
\]

### Uncleared FCAS quantity forced to zero
\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i\,\alpha^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
\]

### FCAS price clearing condition
\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t} + M\left(1-\alpha^{\text{AS}}_{i,t,q,f}\right),
\qquad \forall i,t,q,f
\]

Source: **unchanged**

> Note: The recommendations did not instruct changing FCAS bid-band clearing mechanics, only FCAS enablement feasibility. Therefore these remain unchanged.

---

## 4.5 FCAS technical feasibility constraints

## 4.5.1 FCAS response capability upper bound

Original **(C21)** remains **unchanged**:
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}\,u_{i,t},
\qquad \forall i,t,f
\]

Source: **unchanged**

---

## 4.5.2 Binary enablement window constraints removed per [Rec 4]

The following original constraints are removed:

\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f})
\]
\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f})
\]
\[
Q^{\text{AS}}_{i,t,f}\le M z_{i,t,f}
\]

and the binary variable \(z_{i,t,f}\) is removed.

Source: **[Rec 4]**

### Reason
The recommendation explicitly identifies the binary FCAS eligibility cliff as the structural problem.

---

## 4.5.3 Continuous asymmetric FCAS enablement derating added per [Rec 4]

### For raise services \(f\in\mathcal F^{\text{raise}}\)

Define derated headroom:
\[
H^{\text{raise}}_{i,t,f}\ge0
\]
\[
H^{\text{raise}}_{i,t,f}\le Q^{\text{en,max}}_{i,f}-Q^E_{i,t}-m^{\text{raise}}_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]

Then impose:
\[
Q^{\text{AS}}_{i,t,f}\le \beta^{\text{raise}}_{i,f} H^{\text{raise}}_{i,t,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]

This is the linearized implementation of:
\[
Q^{\text{AS}}_{i,t,f}
\le
\beta^{\text{raise}}_{i,f}\left(Q^{\text{en,max}}_{i,f}-Q^E_{i,t}-m^{\text{raise}}_{i,f}\right)_+
\]

### For lower services \(f\in\mathcal F^{\text{lower}}\)

Define derated footroom:
\[
H^{\text{lower}}_{i,t,f}\ge0
\]
\[
H^{\text{lower}}_{i,t,f}\le Q^E_{i,t}-Q^{\text{en,min}}_{i,f}-m^{\text{lower}}_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

Then impose:
\[
Q^{\text{AS}}_{i,t,f}\le \beta^{\text{lower}}_{i,f} H^{\text{lower}}_{i,t,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

This is the linearized implementation of:
\[
Q^{\text{AS}}_{i,t,f}
\le
\beta^{\text{lower}}_{i,f}\left(Q^E_{i,t}-Q^{\text{en,min}}_{i,f}-m^{\text{lower}}_{i,f}\right)_+
\]

Source: **[Rec 4]**

### Causal logic
- **Why modified:** under the old formulation, a small change in \(Q^E_{i,t}\) caused a full eligibility flip through \(z_{i,t,f}\).
- **What changed:** FCAS availability now declines smoothly near enablement edges rather than switching discontinuously.
- **Expected effect:** lower active-set instability in the former C22 family and lower spillover into co-optimization constraints.

---

## 4.5.4 Response-time ramp capability constraints

Original **(C23)** remain **unchanged**:
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

Source: **unchanged**

---

## 4.6 Co-optimization capacity sharing constraints

Original co-optimization sharing constraints remain **unchanged**:

### Raise headroom
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

### Lower footroom
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
\ge \underline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

Source: **unchanged**

> Although [Rec 4] expects sensitivity spillover improvements into these constraints, it does **not** recommend changing their form. Therefore they remain unchanged.

---

## 4.7 Variable cost approximation

The PWL variable cost model is **unchanged**.

### Breakpoints
\[
x_i^k=\frac{k}{K}\overline Q^E_i,\qquad k=0,1,\dots,K
\]

### Exact breakpoint costs
\[
y_i^k=\Delta t\left[
\frac{c^{\text{fuel}}_i}{LF_i}\left(a_i x_i^k+b_i(x_i^k)^2+c_i(x_i^k)^3\right)
+c^{\text{VOC}}_i x_i^k
\right]
\]

### PWL cost relation
\[
C^{\text{var,PWL}}_{i,t}=\operatorname{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right),
\qquad \forall i,t
\]

Source: **unchanged**

---

# 5. Post-Optimization Energy Bid Reconstruction

This section is added to make the refined strategy **complete and executable**, because [Rec 2] moves energy bidding out of the core optimization.

## 5.1 Purpose

After solving the dispatch / commitment / FCAS co-optimization, construct a market-compliant monotone 10-band energy bid curve for each unit and interval based on the solved dispatch position \(Q^E_{i,t}\).

Source: **[Rec 2]**

---

## 5.2 Reconstructed energy bid prices

For each unit \(i\) and energy band \(p\), define:
\[
p^{\text{bid}}_{i,p}=c^{\text{MC}}_i(\bar Q_{i,p})+\rho_p
\]

where
\[
c^{\text{MC}}_i(Q)=\frac{c^{\text{fuel}}_i}{LF_i}\left(a_i+2b_iQ+3c_iQ^2\right)+c^{\text{VOC}}_i
\]

and \(\rho_p\) is the calibrated risk-premium ladder.

Source: **[Rec 2]**

### Effect
This preserves monotone offer construction while removing endogenous mid-band binary switching from the optimization core.

---

## 5.3 Reconstructed energy bid quantities

For each interval \(t\), allocate the solved dispatch \(Q^E_{i,t}\) across cumulative band breakpoints:
\[
q^{\text{bid}}_{i,t,p}
=
\max\left\{
0,\ 
\min\left(\bar Q_{i,p}-\bar Q_{i,p-1},\ Q^E_{i,t}-\bar Q_{i,p-1}\right)
\right\}
\]

for \(p=1,\dots,10\), with \(\bar Q_{i,0}=0\).

Source: **[Rec 2]**

This gives:
\[
\sum_{p\in\mathcal P} q^{\text{bid}}_{i,t,p}=Q^E_{i,t}
\]

---

## 5.4 Compliance interpretation

Compared with the original model:

- **Before:** the optimizer jointly chose bid prices, bid quantities, bid activation binaries, and clearing outcomes.
- **After:** the optimizer chooses robust dispatch first, then reconstructs a compliant monotone bid schedule from that dispatch.

Source: **[Rec 2]**

This is exactly the dispatch-first redesign requested by the recommendation report.

---

# 6. Input Processing Logic

To keep the strategy complete across all intervals and scenarios, the forecast handling sequence is now:

## Step 1: Bias-correct and clip raw energy forecast
\[
\tilde P^E_t
=
\operatorname{clip}\!\left(
\hat P^{E,\text{raw}}_t + b^{E,\text{roll}},
\ \hat P^{E,\text{raw}}_t + \ell^{E,\text{clip}},
\ \hat P^{E,\text{raw}}_t + u^{E,\text{clip}}
\right)
\]

Source: **[Rec 5]**

## Step 2: Build energy and FCAS scenarios
\[
P^{E,\omega}_t = \tilde P^E_t + \epsilon^\omega_t
\]
\[
P^{\text{AS},\omega}_{f,t} \text{ provided or constructed analogously}
\]

Source: **[Rec 1]**

## Step 3: Solve robust expected-value dispatch / commitment / FCAS model

Use the objective and constraints in Sections 3 and 4.

## Step 4: Reconstruct energy bids from solved dispatch

Use Section 5.

This ordering is important because [Rec 5] is an input correction layer and [Rec 1] is the architectural valuation layer.

---

# 7. Complete Refined Strategy Logic

The refined daily decision logic is therefore:

1. For every interval \(t\in\mathcal T\), take raw energy forecast \(\hat P^{E,\text{raw}}_t\).
2. Apply rolling bias correction and clipping to obtain \(\tilde P^E_t\).  
   Source: **[Rec 5]**
3. Generate \(S\) empirical residual-based energy price scenarios \(P^{E,\omega}_t\) and corresponding scenario probabilities \(\pi_\omega\); similarly provide FCAS price scenarios \(P^{\text{AS},\omega}_{f,t}\).  
   Source: **[Rec 1]**
4. Solve a multi-unit co-optimization over all \(i\in\mathcal I\), \(t\in\mathcal T\), \(f\in\mathcal F\), maximizing expected scenario-weighted energy and FCAS revenue minus variable cost, startup cost, and ramp slack penalty.  
   Sources: **[Rec 1], [Rec 3]**
5. Enforce unchanged physical output bounds, unchanged unit commitment logic, unchanged FCAS bid monotonicity / clearing, unchanged FCAS response capability, unchanged co-optimization headroom/footroom, and unchanged PWL cost representation.  
   Source: **unchanged**
6. Replace original hard ramp tracking with buffered ramp constraints plus penalized ramp slack.  
   Source: **[Rec 3]**
7. Replace binary FCAS enablement switching with continuous derating functions around enablement edges using service-direction-specific margins and slopes.  
   Source: **[Rec 4]**
8. Do not optimize energy bid-band binaries in the core model. Instead, once \(Q^E_{i,t}\) is solved, construct a monotone 10-band energy bid curve using marginal cost plus a calibrated risk-premium ladder, and allocate quantities across bands from the solved dispatch level.  
   Source: **[Rec 2]**

This covers **all units, all intervals, all services, and all scenarios**.

---

# 8. Comparative Summary: Before vs After

## 8.1 Energy-price use

### Before
A single point forecast \(\hat P^E_t\) determined:
- energy revenue valuation
- whether energy bids cleared

### After
- raw forecast is first bias-corrected and clipped: \(\hat P^{E,\text{raw}}_t\to \tilde P^E_t\)  
  Source: **[Rec 5]**
- optimization uses scenario-weighted prices \(P^{E,\omega}_t\)  
  Source: **[Rec 1]**
- the core optimization no longer depends on endogenous energy bid clearing  
  Source: **[Rec 1], [Rec 2]**

---

## 8.2 Energy bid architecture

### Before
Energy bid prices, quantities, and clearing binaries were optimized endogenously inside the core model, with C11/C12/C13 structure.

### After
The core model optimizes dispatch directly, and energy bids are reconstructed afterward from \(Q^E_{i,t}\).

Source: **[Rec 2]**

---

## 8.3 Ramp treatment

### Before
Pure hard physical ramp constraints.

### After
Internally buffered ramp constraints with slack:
\[
(1-\eta)R\cdot30 + s
\]
and penalty on \(s\).

Source: **[Rec 3]**

---

## 8.4 FCAS enablement treatment

### Before
Binary eligibility variable \(z_{i,t,f}\) created an all-or-nothing enablement cliff.

### After
Eligibility is continuous and asymmetric:
- raise FCAS limited by derated headroom to upper enablement edge
- lower FCAS limited by derated footroom to lower enablement edge

Source: **[Rec 4]**

---

## 8.5 Unchanged components

The following remain unchanged because no recommendation required changing them:

- unit set, interval set, FCAS service set
- unit physical capacities
- unit commitment logic \(u,v,w\)
- startup costs
- PWL variable cost approximation
- FCAS bid-band monotonicity
- FCAS price clearing binaries and FCAS clearing logic
- FCAS response-time ramp capability
- co-optimization capacity sharing constraints \(C24/C25\)

---

# 9. Final Refined Mathematical Model

## Objective
\[
\max \ \Pi^{\text{ref}}
=
\sum_{\omega\in\Omega}\pi_\omega
\Bigg[
\Delta t\sum_{i,t} P^{E,\omega}_t LF_i Q^E_{i,t}
+
\Delta t\sum_{i,t,f} P^{\text{AS},\omega}_{f,t} Q^{\text{AS}}_{i,t,f}
\Bigg]
-
\sum_{i,t} C^{\text{var,PWL}}_{i,t}
-
\sum_{i,t} C^{\text{SU}}_i v_{i,t}
-
\lambda^{\text{ramp}}\sum_{i,t\ge2}\left(s^{\text{up}}_{i,t}+s^{\text{dn}}_{i,t}\right)
\]

## Subject to

### Dispatch bounds
\[
\underline Q^E_i u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]
\[
\underline Q^E_i u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

### Ramp robustness
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\eta^{\text{up}}_i)R^{\text{up}}_i\cdot 30+s^{\text{up}}_{i,t},\qquad \forall i,t\ge2
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\eta^{\text{dn}}_i)R^{\text{dn}}_i\cdot 30+s^{\text{dn}}_{i,t},\qquad \forall i,t\ge2
\]
\[
s^{\text{up}}_{i,t}\ge0,\quad s^{\text{dn}}_{i,t}\ge0,\qquad \forall i,t\ge2
\]

### Unit commitment
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t
\]
\[
v_{i,t}+w_{i,t}\le1,\qquad \forall i,t
\]
\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},\qquad \forall i,t
\]
\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},\qquad \forall i,t
\]

### FCAS quantity aggregation and clearing
\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f},\qquad \forall i,t,f
\]
\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i \alpha^{\text{AS}}_{i,t,q,f},\qquad \forall i,t,q,f
\]
\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),\qquad \forall i,t,q,f
\]
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},\qquad \forall i,q=1,\dots,9,f
\]

### FCAS technical capability
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

### Continuous FCAS enablement derating
For \(f\in\mathcal F^{\text{raise}}\):
\[
H^{\text{raise}}_{i,t,f}\ge0
\]
\[
H^{\text{raise}}_{i,t,f}\le Q^{\text{en,max}}_{i,f}-Q^E_{i,t}-m^{\text{raise}}_{i,f}
\]
\[
Q^{\text{AS}}_{i,t,f}\le \beta^{\text{raise}}_{i,f}H^{\text{raise}}_{i,t,f}
\]

For \(f\in\mathcal F^{\text{lower}}\):
\[
H^{\text{lower}}_{i,t,f}\ge0
\]
\[
H^{\text{lower}}_{i,t,f}\le Q^E_{i,t}-Q^{\text{en,min}}_{i,f}-m^{\text{lower}}_{i,f}
\]
\[
Q^{\text{AS}}_{i,t,f}\le \beta^{\text{lower}}_{i,f}H^{\text{lower}}_{i,t,f}
\]

### Co-optimization sharing
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}\ge \underline Q^E_i u_{i,t},\qquad \forall i,t
\]

### Variable cost PWL
\[
C^{\text{var,PWL}}_{i,t}=\operatorname{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right),\qquad \forall i,t
\]

---

# 10. Final operational interpretation

The refined strategy is now:

- **less dependent on an invalid single energy forecast**  
  Source: **[Rec 1], [Rec 5]**
- **less exposed to bid-band binary instability**  
  Source: **[Rec 2]**
- **less likely to chase fragile inter-temporal dispatch paths**  
  Source: **[Rec 3]**
- **less prone to FCAS cliff-edge switching around enablement boundaries**  
  Source: **[Rec 4]**

At the same time, it preserves the original physical, unit commitment, cost, and FCAS co-optimization backbone wherever the report did not call for change.

If you want, I can next rewrite this into a **clean “formal model specification” version** with only equations and definitions, or into a **“trader-facing strategy narrative”** with less math.
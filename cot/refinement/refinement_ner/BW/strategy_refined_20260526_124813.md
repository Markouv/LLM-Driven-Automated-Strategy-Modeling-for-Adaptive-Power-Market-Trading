# Refined Strategy Logic for Bayswater Multi-Unit Joint Bidding Model

Below is the **refined optimization-based strategy** obtained by applying only the changes explicitly required by the recommendation report.  
I mark each modification with its source recommendation ID and keep all other logic **unchanged**.

---

# 1. Refinement Overview

## 1.1 What changes and why

The recommendation report identifies the **energy price forecast** as the dominant fragility source. Therefore, the refined strategy makes four targeted changes:

1. **[Rec 1]** Replace deterministic single-path energy price valuation with a **scenario-based stochastic valuation** and risk adjustment.
2. **[Rec 2]** Apply an explicit **upward bias correction** to the energy price forecast before using it in the strategy.
3. **[Rec 3]** Replace the hard **Big-M forecast-clearing binaries for energy bids** with a **soft clearing mechanism using slack penalties**.
4. **[Rec 4]** Replace the single full-day unit commitment solve with a **rolling-horizon re-optimization framework** with state carry-forward and a near-term freeze window.

## 1.2 What remains unchanged

The following components are **unchanged** unless noted otherwise:

- Generator set \(\mathcal I\), FCAS set \(\mathcal F\), price-band sets \(\mathcal P,\mathcal Q\)
- Physical unit limits, ramp limits, minimum up/down time logic
- Piecewise-linear variable cost representation
- FCAS co-optimization structure and FCAS technical feasibility constraints
- Load-up / load-down bid form
- FCAS price-forecast input form remains **point forecast** as in the original model
- Energy bidding remains optimization-based; only its valuation and clearing treatment are refined

---

# 2. Updated Notation and Definitions

---

## 2.1 Sets and indices

### Existing sets
All original sets are **unchanged**, except that the time set is now used inside a rolling-horizon solve.

- Units: \(\mathcal I=\{1,2,3,4\}\)
- Energy price bands: \(\mathcal P=\{1,\dots,10\}\)
- FCAS price bands: \(\mathcal Q=\{1,\dots,10\}\)
- FCAS services: \(\mathcal F\)

### New sets introduced

#### [Rec 1] Scenario set for stochastic energy prices
\[
\mathcal S=\{1,\dots,S\}
\]
where \(S\) is the number of energy price scenarios.

#### [Rec 4] Rolling-horizon time set
At each re-optimization step \(r\), the model is solved over a local horizon
\[
\mathcal T^{(r)}=\{t_r,\dots,t_r+H-1\}
\]
where:

- \(t_r\): current decision interval of rolling solve \(r\)
- \(H\): rolling-horizon length in intervals

Only the first \(F\) intervals are operationally frozen once decided, where \(F\) is the freeze window length.

---

## 2.2 Parameters

### 2.2.1 Energy price parameters

#### Original parameter
The original point forecast \(\hat P^E_t\) is **modified, not deleted**.

#### [Rec 2] Bias-corrected energy point forecast
Let the raw forecast be:
\[
P^{E,\text{raw}}_t
\]
Define the bias-corrected point forecast:
\[
\tilde P^E_t = P^{E,\text{raw}}_t + b_t
\]
where:

- \(b_t\): bias-correction uplift in USD/MWh

Initial recommended implementation:
\[
b_t = 15 \quad \forall t
\]
with future recalibration allowed within the reported range \(12\)–\(20\) USD/MWh.

**Causal logic [Rec 2]:**  
Because the report found systematic negative bias (MBE \(-15.07\)), the model previously undervalued energy and under-committed. Adding \(b_t\) raises modeled energy value and bid reference levels.

---

#### [Rec 1] Scenario-based stochastic energy price input
From the bias-corrected baseline, define scenario prices:
\[
P^E_{t,s}, \qquad \forall t,\ s\in\mathcal S
\]
with scenario probabilities:
\[
\pi_s \ge 0,\qquad \sum_{s\in\mathcal S}\pi_s = 1
\]

These scenario prices represent empirical forecast-error realizations or conservative adjusted paths around the corrected baseline.

A convenient interpretation consistent with Rec 1 and Rec 2 is:
\[
P^E_{t,s} = \tilde P^E_t + \varepsilon_{t,s}
\]
where \(\varepsilon_{t,s}\) is the scenario-specific forecast error.

---

### 2.2.2 Risk parameters

#### [Rec 1] Risk-aversion coefficient
\[
\lambda^{\text{risk}} \ge 0
\]
recommended initial range:
\[
\lambda^{\text{risk}} \in [0.10,0.20]
\]

#### [Rec 1] Risk penalty term
Introduce a generic nonnegative risk measure:
\[
\text{RiskPenalty}
\]
which is subtracted in the objective.

To keep the strategy complete and executable without introducing unrequested structural complexity, define it as a downside deviation penalty on scenario energy revenue relative to expected energy revenue.

For each scenario \(s\), define scenario energy revenue:
\[
R^{E}_s = \Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}} P^E_{t,s}LF_iQ^E_{i,t}
\]

Define expected scenario energy revenue:
\[
\bar R^E = \sum_{s\in\mathcal S}\pi_s R^E_s
\]

Introduce auxiliary downside variables:
\[
d_s \ge 0,\qquad \forall s\in\mathcal S
\]
with constraints
\[
d_s \ge \bar R^E - R^E_s,\qquad \forall s\in\mathcal S
\]

Then define:
\[
\text{RiskPenalty}=\sum_{s\in\mathcal S}\pi_s d_s
\]

**Causal logic [Rec 1]:**  
The original single-path objective made dispatch and commitment react too strongly to one noisy price path. Using expected scenario value minus a downside penalty reduces this fragility.

---

### 2.2.3 Soft-clearing penalty parameters

#### [Rec 3] Soft energy clearing penalty coefficient
\[
\kappa^{\text{clear}} > 0
\]
recommended initial value:
\[
\kappa^{\text{clear}} = 8
\]
with calibration range \(5\)–\(15\).

This coefficient penalizes bid-price exceedance over the corrected forecast-based clearing reference.

---

### 2.2.4 Rolling-horizon parameters and inherited state

#### [Rec 4] Rolling-horizon parameters
- Horizon length:
\[
H=16 \text{ intervals initially}
\]
- Freeze window:
\[
F=2 \text{ intervals initially}
\]

#### [Rec 4] Initial/inherited state variables at the start of each rolling solve
For each unit \(i\), the optimization at step \(r\) receives:

- inherited commitment state:
\[
u^{\text{init}}_i \in \{0,1\}
\]
- inherited dispatched output:
\[
Q^{E,\text{init}}_i \ge 0
\]
- residual minimum-up obligation:
\[
\text{RMUT}_i \in \mathbb Z_+
\]
- residual minimum-down obligation:
\[
\text{RMDT}_i \in \mathbb Z_+
\]

These summarize the physical state carried forward from the previous solve.

---

## 2.3 Decision variables

### 2.3.1 Unchanged variables
The following remain **unchanged**:

- \(p^{\text{load}}_{i,p}\), \(p^{\text{off}}_{i,p}\)
- \(q^{\text{load}}_{i,t,p}\), \(q^{\text{off}}_{i,t,p}\)
- \(\delta^{\text{load}}_{i,p}\), \(\delta^{\text{off}}_{i,p}\)
- \(Q^{\text{self}}_{i,t}\)
- \(u_{i,t}, v_{i,t}, w_{i,t}\)
- \(p^{\text{AS}}_{i,q,f}\), \(q^{\text{AS}}_{i,t,q,f}\)
- \(z_{i,t,f}\)
- \(C^{\text{var,PWL}}_{i,t}\)

### 2.3.2 Removed variables

#### [Rec 3] Energy clearing binaries removed
The following original variables are removed from the optimization:

- \(\alpha^{\text{load}}_{i,t,p}\)
- \(\alpha^{\text{off}}_{i,t,p}\)

This is explicitly required by the recommendation to remove hard Big-M forecast-clearing binaries for energy bids.

### 2.3.3 Unchanged FCAS clearing binaries
The recommendation report explicitly targets hard forecast-clearing binaries in general, but its detailed mathematical replacement is focused on the energy side. To satisfy the **minimal modification principle**, the FCAS clearing binary structure is treated as follows:

- \(\alpha^{\text{AS}}_{i,t,q,f}\): **unchanged**

Reason: the diagnosis and recommendations are driven by the poor quality of \(P_E\), and the report states FCAS forecast error is not the primary current bottleneck. Therefore, FCAS clearing remains unchanged in this refined version.

### 2.3.4 New slack variables

#### [Rec 3] Soft energy clearing slacks
Introduce nonnegative slacks:
\[
s^{\text{load}}_{i,t,p}\ge 0,\qquad s^{\text{off}}_{i,t,p}\ge 0
\]
for all \(i,t,p\).

These replace the hard acceptance thresholds for energy bid bands.

### 2.3.5 New risk auxiliary variables

#### [Rec 1] Downside-risk variables
\[
d_s \ge 0,\qquad \forall s\in\mathcal S
\]

---

# 3. Refined Objective Function

---

## 3.1 Original objective term comparison

### Before
The original spot revenue term was:
\[
\Delta t \sum_{i,t}\hat P^E_t LF_i Q^E_{i,t}
\]

### After
#### [Rec 1] + [Rec 2]
The refined strategy replaces this with a **scenario-weighted expected energy revenue based on bias-corrected scenario prices**, minus a risk penalty:

\[
\max \ \Pi^{(r)} =
\underbrace{\sum_{s\in\mathcal S}\pi_s
\left[
\Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}} P^E_{t,s} LF_i Q^E_{i,t}
\right]}_{\text{(1) Expected energy revenue}}
\ -\
\underbrace{\lambda^{\text{risk}}\sum_{s\in\mathcal S}\pi_s d_s}_{\text{(2) Downside risk penalty}}
\]
\[
+\underbrace{\Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}}\sum_{f\in\mathcal F}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}}_{\text{(3) FCAS revenue, unchanged}}
-\underbrace{\sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}}C^{\text{var,PWL}}_{i,t}}_{\text{(4) Variable cost, unchanged}}
-\underbrace{\sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}}C^{\text{SU}}_i v_{i,t}}_{\text{(5) Startup cost, unchanged}}
-\underbrace{\kappa^{\text{clear}}
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}}\sum_{p\in\mathcal P}
\left(s^{\text{load}}_{i,t,p}+s^{\text{off}}_{i,t,p}\right)}_{\text{(6) Soft-clearing penalty}}
\]

---

## 3.2 Risk-defining constraints

#### [Rec 1]
For each scenario \(s\):
\[
R^{E}_s = \Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T^{(r)}} P^E_{t,s}LF_iQ^E_{i,t}
\]
\[
\bar R^E = \sum_{s\in\mathcal S}\pi_s R^E_s
\]
\[
d_s \ge \bar R^E - R^E_s,\qquad d_s\ge 0,\qquad \forall s\in\mathcal S
\]

These make \(\sum_s \pi_s d_s\) a downside-risk measure.

---

# 4. Refined Constraint Set

---

## 4.1 Energy bidding structure constraints

### (C1) Price band mutual exclusivity — unchanged
\[
\delta^{\text{load}}_{i,p} + \delta^{\text{off}}_{i,p} \le 1,
\qquad \forall i,p
\]

### (C2) Shared 10-band limit — unchanged
\[
\sum_{p \in \mathcal{P}} \delta^{\text{load}}_{i,p} + \sum_{p \in \mathcal{P}} \delta^{\text{off}}_{i,p} \le 10,
\qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero — unchanged
\[
q^{\text{load}}_{i,t,p} \le \overline{Q}^{E}_i \delta^{\text{load}}_{i,p},
\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p} \le \overline{Q}^{E}_i \delta^{\text{off}}_{i,p},
\qquad \forall i,t,p
\]

---

### (C3b)–(C3d) Energy hard clearing logic — modified

#### Before
Original constraints:
- uncleared-band quantity forced to zero via \(\alpha^{\text{load}},\alpha^{\text{off}}\)
- hard forecast-clearing inequalities using Big-M and \(\hat P^E_t\)

#### After
#### [Rec 3] Soft clearing replaces hard binary clearing for energy bids
Delete the following original energy-clearing constraints:

- original C3b for load-up
- original C3b for load-down
- original C3c
- original C3d

and replace them by:

### (C3b\(^\star\)) Soft load-up clearing condition
\[
p^{\text{load}}_{i,p} - \tilde P^E_t LF_i \le s^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\]

### (C3d\(^\star\)) Soft load-down clearing condition
\[
p^{\text{off}}_{i,p} - \tilde P^E_t LF_i \le s^{\text{off}}_{i,t,p},
\qquad \forall i,t,p
\]

with
\[
s^{\text{load}}_{i,t,p}\ge 0,\qquad s^{\text{off}}_{i,t,p}\ge 0
\]

**Causal logic [Rec 3]:**  
Previously, a small change in forecast price could flip \(\alpha\) from 0 to 1 and create a discontinuous quantity jump. The revised form allows forecast-threshold exceedance but penalizes it smoothly in the objective.

**Note on quantity gating:**  
Per the recommendation, energy bid construction is no longer driven by endogenous hard acceptance binaries. Quantities are therefore governed by activation, self-dispatch, output, and physical feasibility constraints rather than binary forecast acceptance.

---

### (C4) Self-dispatch level and commitment — unchanged
\[
\underline{Q}^{E}_i u_{i,t} \le Q^{\text{self}}_{i,t} \le \overline{Q}^{E}_i u_{i,t},
\qquad \forall i,t
\]

### (C5) Intermediate variable definitions — unchanged
\[
Q^{\text{load}}_{i,t} = \sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p},\qquad
Q^{\text{off}}_{i,t} = \sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p},
\]
\[
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},
\qquad \forall i,t
\]
\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q}q^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,f
\]

### (C5e) FCAS uncleared-band quantity forced to zero — unchanged
\[
q^{\text{AS}}_{i,t,q,f} \le \overline{Q}^{E}_i\alpha^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition — unchanged
\[
p^{\text{AS}}_{i,q,f} \le \hat P^{\text{AS}}_{f,t} + M(1-\alpha^{\text{AS}}_{i,t,q,f}),
\qquad \forall i,t,q,f
\]

---

### (C6) Dispatched output physical bounds — unchanged
\[
\underline{Q}^{E}_i u_{i,t} \le Q^E_{i,t} \le \overline{Q}^{E}_i u_{i,t},
\qquad \forall i,t
\]

### (C7) Load-up quantity upper bound — unchanged
\[
Q^{\text{load}}_{i,t} \le \overline{Q}^{E}_i - Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL — unchanged
\[
Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

### (C11) Load-up price monotonicity — unchanged
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}}LF_i\delta^{\text{load}}_{i,p},\qquad \forall i,p
\]

### (C12) Load-down price monotonicity and range — unchanged
\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}}LF_i \le p^{\text{off}}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

### (C13) Load-up price floor — unchanged
\[
c^{\text{MC}}_{i,\min} =
\frac{c^{\text{fuel}}_i}{LF_i}
\left[a_i+2b_i\underline Q^E_i+3c_i(\underline Q^E_i)^2\right]
+c^{\text{VOC}}_i
\]
\[
p^{\text{load}}_{i,p}\ge c^{\text{MC}}_{i,\min}LF_i\delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

---

## 4.2 Unit physical operation constraints

### (C15) Ramp-up — unchanged in form, but linked to rolling inherited state
For \(t>t_r\):
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30,\qquad \forall i
\]

For the first interval of each rolling solve:
#### [Rec 4]
\[
Q^E_{i,t_r}-Q^{E,\text{init}}_i \le R^{\text{up}}_i\cdot 30,\qquad \forall i
\]

### (C16) Ramp-down — unchanged in form, but linked to rolling inherited state
For \(t>t_r\):
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30,\qquad \forall i
\]

For the first interval of each rolling solve:
#### [Rec 4]
\[
Q^{E,\text{init}}_i-Q^E_{i,t_r}\le R^{\text{dn}}_i\cdot 30,\qquad \forall i
\]

---

## 4.3 Unit commitment constraints

### (C26a) Startup/shutdown logic — modified only at horizon boundary

#### Before
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad u_{i,0}=1
\]

#### After
#### [Rec 4]
For \(t>t_r\):
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i
\]

At the first interval of each rolling solve:
\[
v_{i,t_r}-w_{i,t_r}=u_{i,t_r}-u^{\text{init}}_i,\qquad \forall i
\]

This preserves the original commitment logic while using inherited state rather than a fixed day-start assumption.

---

### (C26b) Startup/shutdown mutual exclusivity — unchanged
\[
v_{i,t}+w_{i,t}\le 1,\qquad \forall i,t
\]

---

### (C27) Minimum up time — modified for residual obligation carry-forward

#### Before
\[
\sum_{s=\max(1,t-MUT_i+1)}^{t} v_{i,s}\le u_{i,t}
\]

#### After
#### [Rec 4]
The original minimum-up-time structure is preserved **within each rolling horizon**, but it must also respect inherited residual up-time obligations.

For all \(i\), if \(\text{RMUT}_i>0\), then for the first \(\text{RMUT}_i\) intervals of the rolling horizon:
\[
u_{i,t}=1,\qquad t=t_r,\dots,\min(t_r+\text{RMUT}_i-1,\ t_r+H-1)
\]

In addition, for all \(t\in\mathcal T^{(r)}\), the original intra-horizon minimum-up-time constraint remains:
\[
\sum_{s=\max(t_r,\, t-MUT_i+1)}^{t} v_{i,s}\le u_{i,t},\qquad \forall i,t
\]

---

### (C28) Minimum down time — modified for residual obligation carry-forward

#### Before
\[
\sum_{s=\max(1,t-MDT_i+1)}^{t} w_{i,s}\le 1-u_{i,t}
\]

#### After
#### [Rec 4]
If \(\text{RMDT}_i>0\), then for the first \(\text{RMDT}_i\) intervals of the rolling horizon:
\[
u_{i,t}=0,\qquad t=t_r,\dots,\min(t_r+\text{RMDT}_i-1,\ t_r+H-1)
\]

In addition, for all \(t\in\mathcal T^{(r)}\), the original intra-horizon minimum-down-time constraint remains:
\[
\sum_{s=\max(t_r,\, t-MDT_i+1)}^{t} w_{i,s}\le 1-u_{i,t},\qquad \forall i,t
\]

---

### (C28\(^\star\)) Near-term commitment freeze
#### [Rec 4]
For intervals already operationally fixed from the previous rolling solve, commitment decisions are frozen over the near-term window \(F\).

Let \(u^{\text{fix}}_{i,t}\) denote the pre-committed status for frozen intervals. Then:
\[
u_{i,t}=u^{\text{fix}}_{i,t},\qquad
\forall i,\ t\in\{t_r,\dots,t_r+F-1\}
\]
whenever such values exist from prior decisions.

This is the explicit recourse-control mechanism recommended in Rec 4.

---

## 4.4 FCAS technical feasibility constraints

All FCAS technical constraints are **unchanged**.

### (C19) FCAS price monotonicity — unchanged
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},\qquad \forall i,q=1,\dots,9,f
\]

### (C21) FCAS response capability upper bound — unchanged
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f
\]

### (C22) FCAS enablement limits — unchanged
\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f}),\qquad \forall i,t,f
\]
\[
Q^{\text{AS}}_{i,t,f}\le Mz_{i,t,f},\qquad \forall i,t,f
\]

### (C23) Response-time-implied ramp capability — unchanged
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

---

## 4.5 Co-optimisation capacity sharing constraints

### (C24) Raise FCAS headroom — unchanged
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

### (C25) Lower FCAS footroom — unchanged
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
\ge \underline Q^E_i u_{i,t},\qquad \forall i,t
\]

---

# 5. Rolling-Horizon Decision Flow

This part makes the strategy **complete and executable** over all time periods.

## 5.1 Before refinement
The original strategy solved all \(48\) intervals of the day in one batch.

## 5.2 After refinement
#### [Rec 4]
The strategy now operates as a sequence of rolling optimizations.

At each rolling step \(r\):

1. **Observe inherited unit state**
   \[
   \left(u^{\text{init}}_i,\ Q^{E,\text{init}}_i,\ \text{RMUT}_i,\ \text{RMDT}_i\right),\quad \forall i
   \]

2. **Construct the energy price inputs**
   - start from raw point forecast \(P^{E,\text{raw}}_t\)
   - apply bias correction:
     \[
     \tilde P^E_t=P^{E,\text{raw}}_t+b_t
     \]
   - generate scenario paths:
     \[
     P^E_{t,s}
     \]

3. **Solve the refined optimization** over horizon \(\mathcal T^{(r)}=\{t_r,\dots,t_r+H-1\}\)

4. **Implement only the first \(F\) intervals** of decisions:
   - commitment \(u_{i,t}\)
   - startup/shutdown \(v_{i,t},w_{i,t}\)
   - dispatch \(Q^E_{i,t}\)
   - FCAS enablement \(Q^{\text{AS}}_{i,t,f}\)
   - bid quantities and prices for those intervals

5. **Advance the clock by \(F\) intervals**, update inherited state, and repeat until the trading day ends.

This directly addresses the recommendation that early commitment should not be locked against an unreliable full-day path.

---

# 6. Comparative Summary: Before vs After

---

## 6.1 Energy price treatment

### Before
- Single deterministic forecast \(\hat P^E_t\) used directly in objective and bid-clearing constraints.

### After
#### [Rec 1] + [Rec 2]
- Raw forecast first bias-corrected:
  \[
  \tilde P^E_t=P^{E,\text{raw}}_t+b_t
  \]
- Scenario prices \(P^E_{t,s}\) used for objective valuation.
- Objective becomes expected energy revenue minus risk penalty.

**Expected effect:** less sensitivity to one erroneous price path and less systematic under-valuation of generation.

---

## 6.2 Energy bid clearing logic

### Before
- Forecast price directly triggered hard binary clearing:
  \[
  p^{\text{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
  \]

### After
#### [Rec 3]
- Hard energy clearing binaries removed.
- Soft slack-based clearing used:
  \[
  p^{\text{load}}_{i,p}-\tilde P^E_tLF_i \le s^{\text{load}}_{i,t,p}
  \]
- Slack penalized in objective.

**Expected effect:** smoother decision response near threshold prices; reduced active-set jumps.

---

## 6.3 Unit commitment timing

### Before
- One daily solve over all \(48\) intervals with fixed initial condition \(u_{i,0}=1\).

### After
#### [Rec 4]
- Repeated rolling solves over horizon \(H\)
- inherited unit state and residual MUT/MDT carried forward
- near-term freeze window \(F\)

**Expected effect:** lower commitment regret on over-forecast days and better adaptation as price information updates.

---

## 6.4 FCAS treatment

### Before
- FCAS revenues, prices, and clearing remain forecast-driven.

### After
- **Unchanged**

Reason: the recommendation report explicitly states FCAS forecast error is not the primary current bottleneck, so no extra FCAS reform is introduced.

---

# 7. Complete Refined Strategy Statement

The refined Bayswater joint bidding strategy is:

1. For each rolling decision time \(t_r\), construct a bias-corrected energy forecast
   \[
   \tilde P^E_t = P^{E,\text{raw}}_t + b_t
   \]
   with initial uplift \(b_t=15\) USD/MWh.  
   **Source:** [Rec 2]

2. Around this corrected baseline, generate energy price scenarios \(P^E_{t,s}\) with probabilities \(\pi_s\), and optimize against expected scenario-weighted energy revenue rather than a single price path, while penalizing downside scenario revenue:
   \[
   \max \ \mathbb E[R^E] - \lambda^{\text{risk}}\text{RiskPenalty} + \text{FCAS revenue} - \text{variable cost} - \text{startup cost} - \text{soft-clearing penalty}
   \]
   **Source:** [Rec 1]

3. Replace hard energy-band forecast-clearing binaries with soft exceedance slacks \(s^{\text{load}}_{i,t,p}, s^{\text{off}}_{i,t,p}\), and penalize them in the objective:
   \[
   p^{\text{load}}_{i,p}-\tilde P^E_tLF_i \le s^{\text{load}}_{i,t,p},\qquad
   p^{\text{off}}_{i,p}-\tilde P^E_tLF_i \le s^{\text{off}}_{i,t,p}
   \]
   **Source:** [Rec 3]

4. Re-solve the model in a rolling horizon of length \(H=16\) with freeze window \(F=2\), carrying forward commitment state, dispatch level, and residual MUT/MDT:
   \[
   \left(u^{\text{init}}_i,Q^{E,\text{init}}_i,\text{RMUT}_i,\text{RMDT}_i\right)
   \]
   **Source:** [Rec 4]

5. Keep all physical operating constraints, startup/shutdown logic, PWL costs, FCAS co-optimization, and capacity-sharing constraints **unchanged**, except for the rolling-horizon state initialization and the replacement of hard energy clearing constraints.

---

If you want, I can next present this refined model in a **fully consolidated mathematical formulation** section-by-section as a clean final specification, without the explanatory comparison text.
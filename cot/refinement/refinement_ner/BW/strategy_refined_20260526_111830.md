# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined strategy logic** obtained by applying the recommendation report **exactly and traceably**.  
I keep the original optimization framework and market/plant structure wherever the recommendations do **not** require change, and I explicitly mark those parts as **unchanged**.

Because the recommendation report contains both an **immediate safeguard layer** and a **target-architecture structural replacement**, the refined model is described as a **complete executable strategy with regime logic**:

1. **Immediate input calibration and commitment safeguard**  
   - **Rec 2**: bias-correct the energy price forecast before optimization  
   - **Rec 4**: activate a rule-based commitment fallback when forecast usability is INVALID

2. **Structural replacement of energy-price monetization and clearing**  
   - **Rec 1**: replace deterministic single-path energy-price optimization with **scenario-based robust optimization**
   - **Rec 3**: replace hard forecast-based binary energy clearing with **soft clearing fractions**

This is consistent with the report’s recommendation hierarchy and dependency notes: **Rec 1 incorporates Rec 2**, and **Rec 4 acts only when forecast usability remains INVALID**.

---

## 1. Refined Strategy Overview

## 1.1 Core change summary

### Unchanged
The following components remain **unchanged**:
- Unit set, interval set, FCAS service set
- Unit physical limits, ramp rates, MUT/MDT definitions
- FCAS bid-band structure and FCAS co-optimization logic
- PWL variable cost approximation
- Startup cost treatment
- Energy bid-band monotonicity and shared 10-band structure
- Self-dispatch/load-up/load-down bidding form

### Changed
The following components are modified:

- **Energy-price input** is no longer used as a raw point forecast; it is first **bias-corrected** (**Rec 2**), then embedded in a **scenario set** (**Rec 1**).
- **Energy revenue term** becomes a **scenario-weighted expected revenue minus downside risk penalty** (**Rec 1**).
- **Forecast-based hard binary energy clearing** is replaced by **continuous soft-clearing fractions** for energy bands (**Rec 3**).
- **Commitment starts** are constrained by a **rule-based start-allowance gate** when forecast usability is INVALID (**Rec 4**).

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

All original sets are **unchanged**, and the following set is added.

### New set
| Symbol | Type | Description |
|---|---|---|
| \(\mathcal{S}=\{1,\dots,S\}\) | Set | Energy price scenarios used in robust/scenario-based optimization |

**Recommended size:** \(S \in [5,15]\) per **Rec 1**.

---

## 2.2 Parameters

## 2.2.1 Original parameters retained unchanged
All physical, FCAS, cost, and market-rule parameters are **unchanged** unless redefined below.

---

## 2.2.2 Updated energy-price forecast parameters

### Original parameter replaced in energy logic
The original point forecast \(\hat{P}^{E}_t\) is **not deleted**, but it is no longer used directly in the energy objective or energy-clearing logic.

### New parameters

| Symbol | Unit | Description | Source |
|---|---|---|---|
| \(\hat{P}^{E,\text{cal}}_t\) | USD/MWh | Bias-corrected energy price forecast for interval \(t\) | **Rec 2** |
| \(b_t\) | USD/MWh | Bias correction applied to raw forecast | **Rec 2** |
| \(\hat{P}^{E}_{t,s}\) | USD/MWh | Scenario energy price in interval \(t\), scenario \(s\) | **Rec 1** |
| \(\pi_s\) | — | Probability weight of scenario \(s\), with \(\sum_{s\in\mathcal S}\pi_s=1\) | **Rec 1** |
| \(\lambda_{\text{risk}}\) | — | Weight on downside-risk penalty | **Rec 1** |
| \(\beta\) | — | CVaR confidence level | **Rec 1** |

### Bias-corrected point forecast
Per **Rec 2**, define:
\[
\hat{P}^{E,\text{cal}}_t = \hat{P}^{E}_t + b_t
\]

Immediate implementation:
\[
b_t = 34.90,\qquad \forall t\in\mathcal T
\]
as recommended in **Rec 2**.

Optional enhanced implementation, also explicitly recommended in **Rec 2**:
\[
b_t = b_{\text{hour}(t)}
\]
where \(b_{\text{hour}(t)}\) is estimated from rolling residuals by hour-of-day.

### Scenario generation centered on calibrated forecast
Per the dependency note under **Rec 1** and **Rec 2**, the scenario path must be based on the **bias-corrected** forecast center:
\[
\hat{P}^{E}_{t,s} = \hat{P}^{E,\text{cal}}_t + \varepsilon_{t,s}, \qquad \forall t,s
\]
where \(\varepsilon_{t,s}\) is the residual draw or scenario deviation.

This preserves the original **forecast-input form** while improving it structurally, as required.

---

## 2.2.3 Soft-clearing calibration parameters

| Symbol | Unit | Description | Source |
|---|---|---|---|
| \(W^{\text{clr}}\) | USD/MWh | Spread transition width used in soft clearing | **Rec 3** |

Recommended calibration range from **Rec 3**:
\[
W^{\text{clr}} \in [10,20]\ \text{USD/MWh}
\]

---

## 2.2.4 Commitment fallback parameters

| Symbol | Unit | Description | Source |
|---|---|---|---|
| \(\Gamma^{\text{use}}\) | categorical | Forecast usability flag | **Rec 4** |
| \(A^{\text{start}}_{i,t}\) | \(\{0,1\}\) | Exogenous start-allowance flag for unit \(i\) at interval \(t\) | **Rec 4** |
| \(\kappa^{\text{SU}}\) | — | Startup safety multiplier | **Rec 4** |
| \(L^{\text{GA}}\) | intervals | Look-ahead window for robust gross-margin screen | **Rec 4** |

Recommended values from **Rec 4**:
\[
\kappa^{\text{SU}} = 1.3,\qquad
L^{\text{GA}} = \max(MUT_i,6)
\]

---

## 2.3 Decision variables

## 2.3.1 Unchanged variables
The following original variables remain **unchanged**:
- \(p^{\text{load}}_{i,p}\), \(p^{\text{off}}_{i,p}\)
- \(q^{\text{load}}_{i,t,p}\), \(q^{\text{off}}_{i,t,p}\)
- \(\delta^{\text{load}}_{i,p}\), \(\delta^{\text{off}}_{i,p}\)
- \(Q^{\text{self}}_{i,t}\)
- \(u_{i,t}, v_{i,t}, w_{i,t}\)
- \(p^{\text{AS}}_{i,q,f}, q^{\text{AS}}_{i,t,q,f}\)
- \(\alpha^{\text{AS}}_{i,t,q,f}\)
- \(z_{i,t,f}\)
- \(C^{\text{var,PWL}}_{i,t}\)

## 2.3.2 Removed from energy-clearing logic
The following variables are **removed only from the energy-clearing mechanism** because this is explicitly required by **Rec 3**:
- \(\alpha^{\text{load}}_{i,t,p}\)
- \(\alpha^{\text{off}}_{i,t,p}\)

They are replaced by continuous soft-clearing variables below.

## 2.3.3 New variables for soft scenario clearing

| Symbol | Domain | Description | Source |
|---|---|---|---|
| \(y^{\text{load}}_{i,t,p,s}\) | \([0,1]\) | Soft clearing fraction of load-up band \(p\) for unit \(i\), interval \(t\), scenario \(s\) | **Rec 3**, **Rec 1** |
| \(y^{\text{off}}_{i,t,p,s}\) | \([0,1]\) | Soft clearing fraction of load-down band \(p\) for unit \(i\), interval \(t\), scenario \(s\) | **Rec 3**, **Rec 1** |
| \(q^{\text{load}}_{i,t,p,s}\) | \(\mathbb{R}_+\) | Scenario-cleared load-up quantity | **Rec 1**, **Rec 3** |
| \(q^{\text{off}}_{i,t,p,s}\) | \(\mathbb{R}_+\) | Scenario-cleared load-down quantity | **Rec 1**, **Rec 3** |
| \(Q^{E}_{i,t,s}\) | \(\mathbb{R}_+\) | Scenario energy dispatch of unit \(i\) in interval \(t\) | **Rec 1** |
| \(Q^{\text{load}}_{i,t,s}\) | \(\mathbb{R}_+\) | Scenario total load-up quantity | **Rec 1** |
| \(Q^{\text{off}}_{i,t,s}\) | \(\mathbb{R}_+\) | Scenario total load-down quantity | **Rec 1** |

These make clearing and dispatch **scenario-dependent**, while bids and commitment remain **non-anticipative**, as required by **Rec 1**.

---

## 2.3.4 New variables for CVaR downside control

| Symbol | Domain | Description | Source |
|---|---|---|---|
| \(\eta\) | \(\mathbb{R}\) | VaR-like auxiliary threshold for CVaR | **Rec 1** |
| \(\xi_s\) | \(\mathbb{R}_+\) | Excess loss variable in scenario \(s\) | **Rec 1** |
| \(\Pi_s\) | \(\mathbb{R}\) | Profit in scenario \(s\) | **Rec 1** |

---

# 3. Refined Intermediate Variables

For each \(i,t,s\), define:
\[
Q^{\text{load}}_{i,t,s} = \sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p,s}
\]
\[
Q^{\text{off}}_{i,t,s} = \sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p,s}
\]
\[
Q^{E}_{i,t,s} = Q^{\text{load}}_{i,t,s} + Q^{\text{off}}_{i,t,s}
\]

FCAS aggregate quantity remains **unchanged**:
\[
Q^{\text{AS}}_{i,t,f} = \sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

---

# 4. Updated Objective Function

## 4.1 Before vs after

### Before
The original objective used a single point forecast:
\[
\max \Pi =
\sum_i \left[
\Delta t\sum_t \hat P^E_t LF_i Q^E_{i,t}
+ \Delta t\sum_{t,f}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_t C^{\text{var,PWL}}_{i,t}
-\sum_t C_i^{SU} v_{i,t}
\right]
\]

### After
Per **Rec 1**, this is replaced by **scenario-weighted expected profit with CVaR downside control**, because the report explicitly states the deterministic point-forecast arbitrage logic must be replaced.

---

## 4.2 Scenario profit definition

For each scenario \(s\in\mathcal S\), define:
\[
\Pi_s
=
\sum_{i\in\mathcal I}
\Bigg[
\Delta t\sum_{t\in\mathcal T}\hat P^E_{t,s} LF_i Q^E_{i,t,s}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t} Q^{AS}_{i,t,f}
-\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t,s}
-\sum_{t\in\mathcal T} C_i^{SU} v_{i,t}
\Bigg]
\]

Here:
- energy revenue is **scenario-dependent**,
- FCAS prices remain point forecasts because the recommendation report explicitly says FCAS forecast error is secondary and the changes focus on the energy-price channel,
- commitment \(u,v,w\) is **shared across scenarios** (non-anticipative),
- energy bids are **shared across scenarios** (non-anticipative),
- realized energy dispatch/clearing is scenario-dependent.

### PWL cost in the refined model
Since dispatch becomes scenario-dependent, variable generation cost also becomes scenario-dependent:
\[
C^{\text{var,PWL}}_{i,t,s}
=
\text{PWL}\!\left(Q^{E}_{i,t,s}; \{x_i^k,y_i^k\}_{k=0}^{K}\right)
\qquad \forall i,t,s
\]

This is a necessary completeness update implied by **Rec 1**.

---

## 4.3 CVaR downside-risk term

Define scenario loss as:
\[
L_s = -\Pi_s
\]

Then the CVaR linearization is:
\[
\xi_s \ge L_s - \eta,\qquad \forall s\in\mathcal S
\]
\[
\xi_s \ge 0,\qquad \forall s\in\mathcal S
\]

The refined objective is:
\[
\max \quad
\sum_{s\in\mathcal S}\pi_s \Pi_s
-
\lambda_{\text{risk}}
\left(
\eta + \frac{1}{1-\beta}\sum_{s\in\mathcal S}\pi_s \xi_s
\right)
\]

Recommended parameter values from **Rec 1**:
\[
\beta = 0.90,\qquad \lambda_{\text{risk}} \in [0.10,0.30]
\]

### Traceability
- **Why changed:** raw point energy forecast was invalid and structurally dominant in the objective
- **What changed:** single-path spot revenue replaced by scenario expectation plus CVaR penalty
- **Expected effect:** lower sensitivity to biased and heavy-tailed energy price forecast  
- **Source:** **Rec 1**

---

# 5. Updated Constraint Set

## 5.1 Energy bidding structure constraints

## 5.1.1 Constraints unchanged

The following original constraints are **unchanged**:
- **(C1)** Price band mutual exclusivity
- **(C2)** Shared 10-band limit
- **(C4)** Self-dispatch level and unit commitment
- **(C11)** Load-up price monotonicity
- **(C12)** Load-down price monotonicity and range
- **(C13)** Load-up price floor

That is, their mathematical forms remain exactly as in the original model.

---

## 5.1.2 Replacement of hard energy clearing by soft scenario clearing  
**Source: Rec 3**, integrated into **Rec 1**

### Before
Original hard-clearing structure:
\[
q^{\text{load}}_{i,t,p} \le \overline Q_i^E \alpha^{\text{load}}_{i,t,p}
\]
\[
p^{\text{load}}_{i,p} \le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]
and similarly for load-down.

This caused discontinuous zero/nonzero flips.

### After
Replace \(\alpha^{\text{load}}_{i,t,p},\alpha^{\text{off}}_{i,t,p}\) by continuous scenario clearing fractions.

#### (RC3a) Soft-clearing quantity upper bounds
\[
q^{\text{load}}_{i,t,p,s}
\le
\overline Q_i^E \, y^{\text{load}}_{i,t,p,s},
\qquad \forall i,t,p,s
\]
\[
q^{\text{off}}_{i,t,p,s}
\le
\overline Q_i^E \, y^{\text{off}}_{i,t,p,s},
\qquad \forall i,t,p,s
\]

#### (RC3b) Activation consistency with bid-band selection
\[
y^{\text{load}}_{i,t,p,s} \le \delta^{\text{load}}_{i,p},
\qquad \forall i,t,p,s
\]
\[
y^{\text{off}}_{i,t,p,s} \le \delta^{\text{off}}_{i,p},
\qquad \forall i,t,p,s
\]

This preserves the original bid-band activation structure.

#### (RC3c) Soft-clearing spread logic
Per **Rec 3**, the clearing mechanism is smoothed as a function of forecast price spread. A complete piecewise-linear implementation is:

For load-up bands, let the spread be
\[
\Delta^{\text{load}}_{i,t,p,s}
=
\hat P^E_{t,s} LF_i - p^{\text{load}}_{i,p}
\]

For load-down bands, let the spread be
\[
\Delta^{\text{off}}_{i,t,p,s}
=
\hat P^E_{t,s} LF_i - p^{\text{off}}_{i,p}
\]

Then impose a piecewise-linear soft acceptance rule:
\[
y^{\text{load}}_{i,t,p,s} =
\phi\!\left(\Delta^{\text{load}}_{i,t,p,s}\right),
\qquad \forall i,t,p,s
\]
\[
y^{\text{off}}_{i,t,p,s} =
\phi\!\left(\Delta^{\text{off}}_{i,t,p,s}\right),
\qquad \forall i,t,p,s
\]
where \(\phi(\cdot)\) is a nondecreasing piecewise-linear transition function calibrated with width \(W^{\text{clr}}\), for example:
\[
\phi(\Delta)=
\begin{cases}
0, & \Delta \le -W^{\text{clr}} \\
\dfrac{\Delta + W^{\text{clr}}}{2W^{\text{clr}}}, & -W^{\text{clr}} < \Delta < W^{\text{clr}} \\
1, & \Delta \ge W^{\text{clr}}
\end{cases}
\]

This satisfies the report’s recommendation of a **piecewise-linear approximation of clearing probability or clearing fraction** with transition width \(10\)–\(20\) USD/MWh.

### Traceability
- **Why changed:** hard binaries amplified heavy-tail forecast error into unstable all-or-nothing dispatch changes
- **What changed:** binary acceptance replaced by smooth fractional clearing linked to price spread
- **Expected effect:** lower threshold instability and smoother dispatch/commitment response
- **Source:** **Rec 3**

---

## 5.1.3 Scenario energy quantity definitions  
**Source: Rec 1**

Replace original deterministic energy quantity definitions by scenario-indexed definitions:
\[
Q^{\text{load}}_{i,t,s} = \sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p,s},
\qquad \forall i,t,s
\]
\[
Q^{\text{off}}_{i,t,s} = \sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p,s},
\qquad \forall i,t,s
\]
\[
Q^E_{i,t,s}=Q^{\text{load}}_{i,t,s}+Q^{\text{off}}_{i,t,s},
\qquad \forall i,t,s
\]

The FCAS aggregate definition remains **unchanged**:
\[
Q^{\text{AS}}_{i,t,f} = \sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}
\]

---

## 5.1.4 Energy physical bounds become scenario-dependent  
**Source: Rec 1**

### Before
\[
\underline Q_i^E u_{i,t} \le Q^E_{i,t}\le \overline Q_i^E u_{i,t}
\]

### After
\[
\underline Q_i^E u_{i,t} \le Q^E_{i,t,s}\le \overline Q_i^E u_{i,t},
\qquad \forall i,t,s
\]

This preserves common commitment and allows scenario-dependent dispatch.

---

## 5.1.5 Load-up upper bound becomes scenario-dependent  
**Source: Rec 1**

### Before
\[
Q^{\text{load}}_{i,t} \le \overline Q_i^E - Q^{\text{self}}_{i,t}
\]

### After
\[
Q^{\text{load}}_{i,t,s} \le \overline Q_i^E - Q^{\text{self}}_{i,t},
\qquad \forall i,t,s
\]

---

## 5.1.6 Load-down quantity equals self-dispatch, now scenario-dependent  
**Source: Rec 1**

The original model required:
\[
Q^{\text{off}}_{i,t} = Q^{\text{self}}_{i,t}
\]

To keep the load-down structure complete under scenario clearing, the refined form is:
\[
Q^{\text{off}}_{i,t,s} = Q^{\text{self}}_{i,t},
\qquad \forall i,t,s
\]

This is the minimal scenario extension of original constraint **(C8)**.

---

## 5.2 Unit physical operation constraints

## 5.2.1 Ramp constraints become scenario-dependent  
**Source: Rec 1**

### Before
\[
Q^E_{i,t} - Q^E_{i,t-1} \le R_i^{\text{up}}\cdot 30
\]
\[
Q^E_{i,t-1} - Q^E_{i,t} \le R_i^{\text{dn}}\cdot 30
\]

### After
\[
Q^E_{i,t,s} - Q^E_{i,t-1,s} \le R_i^{\text{up}}\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]
\[
Q^E_{i,t-1,s} - Q^E_{i,t,s} \le R_i^{\text{dn}}\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]

### Traceability
- **Why changed:** dispatch becomes scenario-dependent under robust optimization
- **What changed:** ramp feasibility enforced in every scenario
- **Expected effect:** complete physical feasibility across all modeled price paths
- **Source:** **Rec 1**

---

## 5.3 Unit commitment constraints

## 5.3.1 Original UC logic remains unchanged
The following constraints are **unchanged**:
- **(C26a)** startup/shutdown logic
- **(C26b)** startup/shutdown mutual exclusivity
- **(C27)** minimum up time
- **(C28)** minimum down time

Commitment remains **non-anticipative** across scenarios.

---

## 5.3.2 Rule-based commitment fallback gate  
**Source: Rec 4**

This is a new safeguard layer that activates only when forecast usability is INVALID.

### Gross-margin screening rule
For each unit \(i\) and candidate start interval \(t\), define an exogenous start allowance:
\[
A^{\text{start}}_{i,t}\in\{0,1\}
\]

The allowance is computed outside the optimization using a robust gross-margin test over a look-ahead window \(L^{\text{GA}}\). A complete rule consistent with **Rec 4** is:

Let
\[
GM_{i,t}^{\text{rob}}
\]
denote the precomputed robust gross margin over intervals
\[
\{t,\dots,\min(t+L^{\text{GA}}-1,48)\}
\]
using the calibrated/scenario price information.

Then:
\[
A^{\text{start}}_{i,t} =
\begin{cases}
1, & GM_{i,t}^{\text{rob}} \ge \kappa^{\text{SU}} C_i^{SU} \\
0, & \text{otherwise}
\end{cases}
\]
with
\[
\kappa^{\text{SU}} = 1.3
\]

### Commitment fallback constraint
If \(\Gamma^{\text{use}}=\text{INVALID}\), impose:
\[
v_{i,t} \le A^{\text{start}}_{i,t},
\qquad \forall i,t
\]

Equivalently, whenever \(A^{\text{start}}_{i,t}=0\), the model forces:
\[
v_{i,t}=0
\]

If forecast usability is not INVALID, this fallback gate is **inactive**, and original UC optimization is **unchanged**.

### Traceability
- **Why changed:** startup decisions are irreversible across MUT/MDT windows and were exposed to invalid energy-price arbitrage signals
- **What changed:** starts are allowed only when a robust rule-based margin screen passes, but only in INVALID forecast regime
- **Expected effect:** fewer spurious starts/stops and lower commitment fragility
- **Source:** **Rec 4**

---

## 5.4 FCAS technical feasibility constraints

All FCAS constraints are **unchanged**, because the recommendation report explicitly focuses on the energy-price channel and states FCAS forecast error remains secondary.

Therefore the following remain unchanged:
- **(C19)** FCAS enablement price monotonicity
- **(C21)** FCAS response capability upper bound
- **(C22)** FCAS enablement limit constraints
- **(C23)** response-time-implied ramp capability constraints

---

## 5.5 Co-optimisation capacity sharing constraints

Because energy dispatch is now scenario-dependent while FCAS enablement remains non-anticipative, the shared-capacity constraints must hold in every scenario.

### Before
\[
Q^{E}_{i,t} + \sum_{f\in\mathcal F^{\text{raise}}}Q^{AS}_{i,t,f}
\le \overline Q_i^E u_{i,t}
\]
\[
Q^{E}_{i,t} - \sum_{f\in\mathcal F^{\text{lower}}}Q^{AS}_{i,t,f}
\ge \underline Q_i^E u_{i,t}
\]

### After
\[
Q^{E}_{i,t,s} + \sum_{f\in\mathcal F^{\text{raise}}}Q^{AS}_{i,t,f}
\le \overline Q_i^E u_{i,t},
\qquad \forall i,t,s
\]
\[
Q^{E}_{i,t,s} - \sum_{f\in\mathcal F^{\text{lower}}}Q^{AS}_{i,t,f}
\ge \underline Q_i^E u_{i,t},
\qquad \forall i,t,s
\]

### Traceability
- **Why changed:** under scenario-based energy dispatch, FCAS-energy coexistence must remain feasible in each scenario
- **What changed:** co-optimization capacity sharing becomes scenario-wise
- **Expected effect:** robust physical feasibility of joint energy/FCAS positions
- **Source:** **Rec 1**

---

# 6. Complete Refined Decision Flow

## Step 1: Preprocess raw energy forecast  
**Source: Rec 2**

For every interval \(t\):
\[
\hat P^{E,\text{cal}}_t = \hat P^E_t + b_t
\]
with either:
- global bias correction \(b_t=34.90\), or
- hourly bias correction \(b_t=b_{\text{hour}(t)}\).

This corrects the first-order downward distortion before optimization.

---

## Step 2: Build scenario set around calibrated forecast  
**Source: Rec 1**

For each scenario \(s\):
\[
\hat P^E_{t,s}=\hat P^{E,\text{cal}}_t+\varepsilon_{t,s}
\]
and assign probability \(\pi_s\), with
\[
\sum_{s\in\mathcal S}\pi_s=1
\]

Bids and commitment are scenario-independent; energy clearing and dispatch are scenario-dependent.

---

## Step 3: Compute start-allowance screen when usability is INVALID  
**Source: Rec 4**

If \(\Gamma^{\text{use}}=\text{INVALID}\):
- compute \(GM^{\text{rob}}_{i,t}\) over look-ahead window \(L^{GA}\),
- set \(A^{\text{start}}_{i,t}\) from the startup safety rule,
- enforce \(v_{i,t}\le A^{\text{start}}_{i,t}\).

If \(\Gamma^{\text{use}}\neq\text{INVALID}\), no additional start gate is imposed.

---

## Step 4: Optimize bids, commitment, FCAS, and scenario dispatch  
**Source: Rec 1 + Rec 3**

Solve the refined model:
- choose non-anticipative bid prices \(p^{\text{load}}, p^{\text{off}}, p^{AS}\),
- choose bid-band activations \(\delta^{\text{load}}, \delta^{\text{off}}\),
- choose self-dispatch \(Q^{\text{self}}\),
- choose commitment \(u,v,w\),
- choose FCAS quantities \(q^{AS}\),
- choose scenario soft-clearing fractions \(y^{\text{load}}, y^{\text{off}}\),
- choose scenario energy quantities \(q^{\text{load}}_{i,t,p,s}, q^{\text{off}}_{i,t,p,s}, Q^E_{i,t,s}\),

to maximize expected scenario profit minus CVaR downside penalty.

---

# 7. Comparative Explanation of Differences from the Original Model

## 7.1 Recommendation-by-recommendation mapping

### Change A: Bias correction of energy forecast  
**Source: Rec 2**

**Before:**  
Raw \(\hat P^E_t\) used directly everywhere in energy logic.

**After:**  
\[
\hat P^{E,\text{cal}}_t=\hat P^E_t+b_t
\]
and all downstream energy-price logic is centered on \(\hat P^{E,\text{cal}}_t\), not raw \(\hat P^E_t\).

**Why:**  
The report identified persistent negative bias \(MBE=-34.90\), causing systematic under-commitment.

**Expected effect:**  
Reduce false non-profitable intervals and improve calibration of all energy decisions.

---

### Change B: Single-path objective replaced by scenario objective with CVaR  
**Source: Rec 1**

**Before:**  
\[
\Delta t\sum_{i,t}\hat P^E_t LF_i Q^E_{i,t}
\]

**After:**  
\[
\max \sum_s \pi_s \Pi_s - \lambda_{\text{risk}}\cdot \text{CVaR}_\beta(\text{loss})
\]

**Why:**  
The report states the point forecast is INVALID and the arbitrage logic cannot be trusted.

**Expected effect:**  
Reduce over-sensitivity to one biased path and stabilize dispatch/commitment.

---

### Change C: Hard energy-clearing binaries replaced by soft clearing fractions  
**Source: Rec 3**

**Before:**  
All-or-nothing clearing via \(\alpha^{\text{load}},\alpha^{\text{off}}\).

**After:**  
\[
0\le y^{\text{load}}_{i,t,p,s}\le 1,\qquad
0\le y^{\text{off}}_{i,t,p,s}\le 1
\]
with quantity linked continuously to scenario price spread through a PWL transition function.

**Why:**  
Heavy-tail errors made binary threshold logic unstable.

**Expected effect:**  
Lower active-set switching and smoother quantity response near thresholds.

---

### Change D: Rule-based commitment fallback in INVALID regime  
**Source: Rec 4**

**Before:**  
Commitment entirely optimized from forecast-driven economics.

**After:**  
When \(\Gamma^{\text{use}}=\text{INVALID}\), starts are allowed only if:
\[
GM^{\text{rob}}_{i,t}\ge \kappa^{SU} C_i^{SU}
\]
and therefore:
\[
v_{i,t}\le A^{\text{start}}_{i,t}
\]

**Why:**  
Startup/shutdown decisions are irreversible over MUT/MDT and should be protected from invalid forecasts.

**Expected effect:**  
Lower commitment-error variance and fewer fragile starts.

---

## 7.2 What remains unchanged

To satisfy the **Minimal Modification Principle**, all logic not explicitly targeted by the recommendation report remains **unchanged**, including:
- unit physics,
- startup cost structure,
- FCAS offer and feasibility logic,
- FCAS revenue term,
- bid monotonicity,
- shared 10-band NEM structure,
- PWL cost approximation methodology.

---

# 8. Final Refined Optimization Model

The refined strategy is therefore:

\[
\max \quad
\sum_{s\in\mathcal S}\pi_s \Pi_s
-
\lambda_{\text{risk}}
\left(
\eta + \frac{1}{1-\beta}\sum_{s\in\mathcal S}\pi_s\xi_s
\right)
\]

subject to:

1. **All unchanged original bid-structure, commitment, FCAS, and cost constraints**, except where explicitly replaced below;
2. **Bias-corrected and scenario-based energy prices**:
   \[
   \hat P^{E,\text{cal}}_t=\hat P^E_t+b_t,\qquad
   \hat P^E_{t,s}=\hat P^{E,\text{cal}}_t+\varepsilon_{t,s}
   \]
3. **Soft scenario energy clearing**:
   \[
   q^{\text{load}}_{i,t,p,s}\le \overline Q_i^E y^{\text{load}}_{i,t,p,s},\quad
   q^{\text{off}}_{i,t,p,s}\le \overline Q_i^E y^{\text{off}}_{i,t,p,s}
   \]
   \[
   y^{\text{load}}_{i,t,p,s}\le \delta^{\text{load}}_{i,p},\quad
   y^{\text{off}}_{i,t,p,s}\le \delta^{\text{off}}_{i,p}
   \]
   \[
   y^{\text{load}}_{i,t,p,s}=\phi(\hat P^E_{t,s}LF_i-p^{\text{load}}_{i,p}),\quad
   y^{\text{off}}_{i,t,p,s}=\phi(\hat P^E_{t,s}LF_i-p^{\text{off}}_{i,p})
   \]
4. **Scenario energy quantity definitions**:
   \[
   Q^{\text{load}}_{i,t,s}=\sum_p q^{\text{load}}_{i,t,p,s},\quad
   Q^{\text{off}}_{i,t,s}=\sum_p q^{\text{off}}_{i,t,p,s},\quad
   Q^E_{i,t,s}=Q^{\text{load}}_{i,t,s}+Q^{\text{off}}_{i,t,s}
   \]
5. **Scenario energy feasibility and ramping**:
   \[
   \underline Q_i^E u_{i,t}\le Q^E_{i,t,s}\le \overline Q_i^E u_{i,t}
   \]
   \[
   Q^{\text{load}}_{i,t,s}\le \overline Q_i^E-Q^{\text{self}}_{i,t}
   \]
   \[
   Q^{\text{off}}_{i,t,s}=Q^{\text{self}}_{i,t}
   \]
   \[
   Q^E_{i,t,s}-Q^E_{i,t-1,s}\le R_i^{up}\cdot 30
   \]
   \[
   Q^E_{i,t-1,s}-Q^E_{i,t,s}\le R_i^{dn}\cdot 30
   \]
6. **Scenario-wise FCAS-energy sharing**:
   \[
   Q^E_{i,t,s}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}\le \overline Q_i^E u_{i,t}
   \]
   \[
   Q^E_{i,t,s}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}\ge \underline Q_i^E u_{i,t}
   \]
7. **Commitment fallback when usability is INVALID**:
   \[
   v_{i,t}\le A^{\text{start}}_{i,t}
   \quad \text{if } \Gamma^{\text{use}}=\text{INVALID}
   \]
8. **CVaR constraints**:
   \[
   \xi_s\ge -\Pi_s-\eta,\qquad \xi_s\ge 0
   \]

---

# 9. Practical Interpretation of the Refined Strategy

In natural language, the refined strategy works as follows:

- The station no longer trusts the raw energy price forecast as a single “truth”.
- It first **corrects the known downward bias** in the forecast (**Rec 2**).
- It then evaluates bidding and commitment decisions against **multiple possible price paths**, not just one (**Rec 1**).
- Instead of assuming each energy bid band either fully clears or does not clear at all, the model uses a **smooth clearing fraction** that changes gradually with price spread (**Rec 3**).
- If the forecast quality is explicitly diagnosed as **INVALID**, the model applies a **commitment safeguard**: units are not allowed to start unless a pre-screened robust margin test exceeds startup cost by a safety factor (**Rec 4**).
- All physical and market constraints remain respected, including ramping, minimum load, minimum up/down times, and FCAS co-optimization.

If you want, I can next rewrite this into a **clean formal model document** with numbered refined constraints \(RC1, RC2, \dots\) in publication style.
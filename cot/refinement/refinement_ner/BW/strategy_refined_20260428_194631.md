# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic** obtained by applying the recommendation report **exactly and minimally**.  
I preserve the original **point-forecast-based optimisation framework** and modify only the parts explicitly required by **Rec 1–Rec 4**.  
All logic not covered by the recommendations is marked **unchanged**.

---

# 1. Refinement Overview and Recommendation Traceability

## 1.1 What changes

The refined strategy introduces four modifications:

1. **Energy-price bias correction before optimisation**  
   **Source:** **Rec 2**  
   Replace direct use of \(\hat P^E_t\) by adjusted energy-price forecast \(\hat P^{E,\mathrm{adj}}_t\).

2. **Conservative soft-clearing logic for load-up energy bands**  
   **Source:** **Rec 1**  
   Replace the original hard load-up price-clearing threshold with a conservative threshold plus nonnegative soft-clearing slack penalised in the objective.

3. **Dispatch-smoothing regularisation**  
   **Source:** **Rec 3**  
   Add nonnegative upward/downward movement variables and penalise unnecessary dispatch movement in the objective.

4. **Minimum active-band spacing and load-up bid safety margin**  
   **Source:** **Rec 4**  
   Strengthen the load-up bid stack by enforcing minimum spacing between adjacent active load-up bands and increasing the load-up floor by a margin.

## 1.2 What remains unchanged

The following parts are **unchanged** because the recommendations did not request changes to them:

- Unit set, time set, FCAS service set
- Load-down bidding structure and its negativity/range logic
- FCAS bidding structure and FCAS price-clearing logic
- Unit commitment logic \(u,v,w\), startup/shutdown constraints, MUT/MDT
- Physical output bounds
- Ramp-rate hard feasibility limits
- FCAS enablement limits and response capability constraints
- Raise/lower co-optimisation capacity-sharing constraints
- PWL variable-cost approximation structure
- Startup cost structure
- Point-forecast input form for FCAS prices

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

All sets and indices are **unchanged**:

- \(\mathcal I = \{1,2,3,4\}\): units
- \(\mathcal T = \{1,\dots,288\}\): 5-minute intervals
- \(\mathcal P = \{1,\dots,10\}\): energy bands
- \(\mathcal Q = \{1,\dots,10\}\): FCAS bands
- \(\mathcal F\): FCAS services
- \(\mathcal F^{\mathrm{raise}}, \mathcal F^{\mathrm{lower}}\): FCAS raise/lower subsets

---

## 2.2 Decision variables

### 2.2.1 Existing variables

All original decision variables remain **unchanged**, including:

- Energy bid prices and quantities:
  \[
  p^{\mathrm{load}}_{i,p},\quad p^{\mathrm{off}}_{i,p},\quad q^{\mathrm{load}}_{i,t,p},\quad q^{\mathrm{off}}_{i,t,p}
  \]
- Band activation binaries:
  \[
  \delta^{\mathrm{load}}_{i,p},\quad \delta^{\mathrm{off}}_{i,p}
  \]
- Self-dispatch:
  \[
  Q^{\mathrm{self}}_{i,t}
  \]
- Clearing binaries:
  \[
  \alpha^{\mathrm{load}}_{i,t,p},\quad \alpha^{\mathrm{off}}_{i,t,p},\quad \alpha^{\mathrm{AS}}_{i,t,q,f}
  \]
- Unit commitment:
  \[
  u_{i,t},\ v_{i,t},\ w_{i,t}
  \]
- FCAS bid prices and quantities:
  \[
  p^{\mathrm{AS}}_{i,q,f},\quad q^{\mathrm{AS}}_{i,t,q,f}
  \]
- FCAS auxiliary binary:
  \[
  z_{i,t,f}
  \]
- PWL variable cost:
  \[
  C^{\mathrm{var,PWL}}_{i,t}
  \]

### 2.2.2 New variables

#### (N1) Soft-clearing slack for load-up energy bids  
**Source:** **Rec 1**

\[
s^{\mathrm{load}}_{i,t,p} \in \mathbb{R}_+, \qquad \forall i \in \mathcal I,\ t \in \mathcal T,\ p \in \mathcal P
\]

Interpretation: nonnegative slack allowing limited relaxation of the conservative load-up clearing condition, with explicit penalty in the objective.

#### (N2) Dispatch-movement variables  
**Source:** **Rec 3**

\[
r^{\mathrm{up}}_{i,t} \in \mathbb{R}_+, \qquad \forall i \in \mathcal I,\ t \in \mathcal T\setminus\{1\}
\]

\[
r^{\mathrm{dn}}_{i,t} \in \mathbb{R}_+, \qquad \forall i \in \mathcal I,\ t \in \mathcal T\setminus\{1\}
\]

Interpretation: upward and downward dispatch movement magnitudes used to penalise unnecessary volatility in \(Q^E_{i,t}\).

---

## 2.3 Intermediate variables

All original intermediate variables remain **unchanged**:

\[
Q^{\mathrm{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\mathrm{load}}_{i,t,p},
\qquad
Q^{\mathrm{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\mathrm{off}}_{i,t,p},
\]
\[
Q^{E}_{i,t}=Q^{\mathrm{load}}_{i,t}+Q^{\mathrm{off}}_{i,t},
\qquad
Q^{\mathrm{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\mathrm{AS}}_{i,t,q,f}
\]

No additional intermediate variables are required beyond \(s^{\mathrm{load}}_{i,t,p}\), \(r^{\mathrm{up}}_{i,t}\), and \(r^{\mathrm{dn}}_{i,t}\).

---

## 2.4 Parameters

### 2.4.1 Existing parameters unchanged

All original physical, cost, FCAS, and market-rule parameters are **unchanged**, except that the energy-price forecast is now used through an adjusted form where recommended.

### 2.4.2 New / refined parameters

#### (P1) Energy-price bias correction parameter  
**Source:** **Rec 2**

Define either a scalar or blockwise energy-price bias estimate.

- Scalar form:
  \[
  b_E \in \mathbb R
  \]
- More generally, blockwise form:
  \[
  \hat b_{\mathrm{block}(t)} \in \mathbb R
  \]

The adjusted energy-price forecast is:

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - b_E
\]

Using the reported initial estimate \(b_E=-7.74\), this becomes:

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t + 7.74
\]

If a blockwise correction is used:

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - \hat b_{\mathrm{block}(t)}
\]

This preserves the original **point forecast** structure.

#### (P2) Conservative energy clearing margin  
**Source:** **Rec 1**

\[
m_E \ge 0
\]

Recommended initial value: \(m_E=8.8\ \mathrm{USD/MWh}\).

#### (P3) Soft-clearing slack penalty coefficient  
**Source:** **Rec 1**

\[
\lambda^{\mathrm{clear}} > 0
\]

Recommended initial value:

\[
\lambda^{\mathrm{clear}} = 300
\]

#### (P4) Ramp-regularisation coefficient  
**Source:** **Rec 3**

\[
\lambda^{\mathrm{ramp}} > 0
\]

Recommended initial value:

\[
\lambda^{\mathrm{ramp}} = 0.5
\]

with units of USD/MW per 5-minute interval.

#### (P5) Minimum adjacent active load-up band spacing  
**Source:** **Rec 4**

\[
\Delta p_{\min} \ge 0
\]

Recommended initial value:

\[
\Delta p_{\min}=2\ \mathrm{USD/MWh}
\]

#### (P6) Load-up bid safety margin above marginal cost floor  
**Source:** **Rec 4**

\[
m_{\mathrm{bid}} \ge 0
\]

Recommended initial value:

\[
m_{\mathrm{bid}}=4\ \mathrm{USD/MWh}
\]

---

# 3. Updated Objective Function

## 3.1 Refined complete objective

The original objective is modified only in the energy-price input and by adding two new penalty terms.  
**Source:** **Rec 2**, **Rec 1**, **Rec 3**

\[
\boxed{
\begin{aligned}
\max \ \Pi^{\mathrm{ref}} = \sum_{i \in \mathcal{I}} \Bigg[
&\Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E,\mathrm{adj}}_t \cdot LF_i \cdot Q^{E}_{i,t} \\
&+ \Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\mathrm{AS}}_{f,t} \cdot Q^{\mathrm{AS}}_{i,t,f} \\
&- \sum_{t \in \mathcal{T}} C^{\mathrm{var,PWL}}_{i,t} \\
&- \sum_{t \in \mathcal{T}} C^{\mathrm{SU}}_i \cdot v_{i,t}
\Bigg]
-\lambda^{\mathrm{clear}} \sum_{i \in \mathcal{I}} \sum_{t \in \mathcal{T}} \sum_{p \in \mathcal{P}} s^{\mathrm{load}}_{i,t,p}
-\lambda^{\mathrm{ramp}} \sum_{i \in \mathcal{I}} \sum_{t=2}^{288} \left(r^{\mathrm{up}}_{i,t}+r^{\mathrm{dn}}_{i,t}\right)
\end{aligned}
}
\]

## 3.2 Comparative explanation

### Before
The original model used:
\[
\Delta t\sum_t \hat P^E_t LF_i Q^E_{i,t}
\]
with no explicit penalty for:
- soft override of the energy-clearing threshold
- unnecessary dispatch movement

### After
The refined model uses:
- \(\hat P^{E,\mathrm{adj}}_t\) instead of \(\hat P^E_t\)  
  **Source:** **Rec 2**
- subtracts a load-up soft-clearing penalty
  \[
  \lambda^{\mathrm{clear}}\sum s^{\mathrm{load}}_{i,t,p}
  \]
  **Source:** **Rec 1**
- subtracts a dispatch-movement penalty
  \[
  \lambda^{\mathrm{ramp}}\sum(r^{\mathrm{up}}_{i,t}+r^{\mathrm{dn}}_{i,t})
  \]
  **Source:** **Rec 3**

### Expected effect
- **Rec 2:** removes systematic under-valuation of energy
- **Rec 1:** reduces binary acceptance instability from small forecast errors
- **Rec 3:** discourages jagged dispatch that creates false ramp/headroom scarcity

FCAS revenue, PWL variable cost, and startup cost are **unchanged**.

---

# 4. Updated Constraint Set

Below I present the complete executable logic, clearly marking changed and unchanged parts.

---

## 4.1 Energy bidding structure constraints

### (C1) Price band mutual exclusivity — **unchanged**

\[
\delta^{\mathrm{load}}_{i,p} + \delta^{\mathrm{off}}_{i,p} \le 1,
\qquad \forall i,p
\]

### (C2) Shared 10-band limit — **unchanged**

\[
\sum_{p \in \mathcal{P}} \delta^{\mathrm{load}}_{i,p}
+
\sum_{p \in \mathcal{P}} \delta^{\mathrm{off}}_{i,p}
\le 10,
\qquad \forall i
\]

### (C3a) Inactive band quantity forced to zero — **unchanged**

\[
q^{\mathrm{load}}_{i,t,p} \le \overline Q^E_i \delta^{\mathrm{load}}_{i,p},
\qquad \forall i,t,p
\]

\[
q^{\mathrm{off}}_{i,t,p} \le \overline Q^E_i \delta^{\mathrm{off}}_{i,p},
\qquad \forall i,t,p
\]

### (C3b) Uncleared band quantity forced to zero — **unchanged**

\[
q^{\mathrm{load}}_{i,t,p} \le \overline Q^E_i \alpha^{\mathrm{load}}_{i,t,p},
\qquad \forall i,t,p
\]

\[
q^{\mathrm{off}}_{i,t,p} \le \overline Q^E_i \alpha^{\mathrm{off}}_{i,t,p},
\qquad \forall i,t,p
\]

### (C3c-refined) Load-up price clearing condition with conservative soft-clearing — **changed**  
**Source:** **Rec 1**, dependent on **Rec 2**

#### Before
\[
p^{\mathrm{load}}_{i,p} \le \hat P^E_t LF_i + M(1-\alpha^{\mathrm{load}}_{i,t,p})
\]

#### After
\[
\boxed{
p^{\mathrm{load}}_{i,p}
\le
\left(\hat P^{E,\mathrm{adj}}_t - m_E\right) LF_i
+ M\left(1-\alpha^{\mathrm{load}}_{i,t,p}\right)
+ s^{\mathrm{load}}_{i,t,p}
}
\qquad \forall i,t,p
\]

with

\[
s^{\mathrm{load}}_{i,t,p} \ge 0,\qquad \forall i,t,p
\]

#### Causal logic
- **Why modified:** the original hard threshold caused binary acceptance flips under moderate energy-price forecast error.
- **What changed:** the clearing threshold is shifted conservatively downward by \(m_E\) and can be exceeded only via penalised slack \(s^{\mathrm{load}}_{i,t,p}\).
- **Expected effect:** lower sensitivity of \(\alpha^{\mathrm{load}}\), \(q^{\mathrm{load}}\), \(Q^{\mathrm{load}}\), and \(Q^E\) to small forecast misses.

### (C3d) Load-down price clearing condition — **unchanged structurally, but use adjusted energy forecast where energy price appears**  
**Source:** **Rec 2**

The recommendation report states that every use of \(\hat P^E_t\) in clearing terms should be replaced by \(\hat P^{E,\mathrm{adj}}_t\). Therefore the structure is unchanged, but the input is bias-corrected:

\[
\boxed{
p^{\mathrm{off}}_{i,p}
\le
\hat P^{E,\mathrm{adj}}_t LF_i + M(1-\alpha^{\mathrm{off}}_{i,t,p})
}
\qquad \forall i,t,p
\]

#### Comparative note
- **Structure:** unchanged
- **Input:** \(\hat P^E_t \rightarrow \hat P^{E,\mathrm{adj}}_t\) per **Rec 2**

### (C4) Self-dispatch level and unit commitment — **unchanged**

\[
\underline Q^E_i u_{i,t} \le Q^{\mathrm{self}}_{i,t} \le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

### (C5) Intermediate variable definitions — **unchanged**

\[
Q^{\mathrm{load}}_{i,t} = \sum_{p \in \mathcal P} q^{\mathrm{load}}_{i,t,p},
\quad
Q^{\mathrm{off}}_{i,t} = \sum_{p \in \mathcal P} q^{\mathrm{off}}_{i,t,p},
\quad
Q^{E}_{i,t}=Q^{\mathrm{load}}_{i,t}+Q^{\mathrm{off}}_{i,t},
\qquad \forall i,t
\]

\[
Q^{\mathrm{AS}}_{i,t,f} = \sum_{q \in \mathcal Q} q^{\mathrm{AS}}_{i,t,q,f},
\qquad \forall i,t,f
\]

### (C5e) Uncleared FCAS band quantity forced to zero — **unchanged**

\[
q^{\mathrm{AS}}_{i,t,q,f} \le \overline Q^E_i \alpha^{\mathrm{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
\]

### (C5f) FCAS price clearing condition — **unchanged**

\[
p^{\mathrm{AS}}_{i,q,f} \le \hat P^{\mathrm{AS}}_{f,t} + M(1-\alpha^{\mathrm{AS}}_{i,t,q,f}),
\qquad \forall i,t,q,f
\]

No FCAS change is introduced because the report explicitly states FCAS forecast error is zero.

### (C6) Dispatched output physical bounds — **unchanged**

\[
\underline Q^E_i u_{i,t} \le Q^E_{i,t} \le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

### (C7) Load-up quantity upper bound — **unchanged**

\[
Q^{\mathrm{load}}_{i,t} \le \overline Q^E_i - Q^{\mathrm{self}}_{i,t},
\qquad \forall i,t
\]

### (C8) Load-down quantity equals SDL — **unchanged**

\[
Q^{\mathrm{off}}_{i,t} = Q^{\mathrm{self}}_{i,t},
\qquad \forall i,t
\]

### (C11-refined) Load-up price monotonicity with minimum active-band spacing — **changed**  
**Source:** **Rec 4**

#### Before
\[
p^{\mathrm{load}}_{i,p+1} \ge p^{\mathrm{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

#### After
\[
\boxed{
p^{\mathrm{load}}_{i,p+1}
\ge
p^{\mathrm{load}}_{i,p}
+
\Delta p_{\min}\left(\delta^{\mathrm{load}}_{i,p+1}+\delta^{\mathrm{load}}_{i,p}-1\right)
}
\qquad \forall i,\ p=1,\dots,9
\]

The existing upper-bound activation logic remains **unchanged**:

\[
p^{\mathrm{load}}_{i,p}
\le
\overline P^{\mathrm{MPC}} LF_i \delta^{\mathrm{load}}_{i,p},
\qquad \forall i,p
\]

#### Causal logic
- **Why modified:** adjacent active bands were clustering near the forecast-clearing threshold.
- **What changed:** if both adjacent bands are active, their prices must differ by at least \(\Delta p_{\min}\); otherwise the additional term is inactive.
- **Expected effect:** reduced bid-stack reshuffling and less marginal acceptance instability.

### (C12) Load-down price monotonicity and range — **unchanged**

\[
p^{\mathrm{off}}_{i,p+1} \ge p^{\mathrm{off}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

\[
\underline P^{\mathrm{MFP}} LF_i \le p^{\mathrm{off}}_{i,p} \le -10^{-6},
\qquad \forall i,p
\]

### (C13-refined) Load-up price floor with safety margin — **changed**  
**Source:** **Rec 4**

Marginal cost at minimum output remains defined as before:

\[
c^{\mathrm{MC}}_{i,\min}
=
\frac{c^{\mathrm{fuel}}_i}{LF_i}
\left[
a_i + 2b_i \underline Q^E_i + 3c_i(\underline Q^E_i)^2
\right]
+ c^{\mathrm{VOC}}_i
\]

#### Before
\[
p^{\mathrm{load}}_{i,p} \ge c^{\mathrm{MC}}_{i,\min} LF_i \delta^{\mathrm{load}}_{i,p}
\]

#### After
\[
\boxed{
p^{\mathrm{load}}_{i,p}
\ge
\left(c^{\mathrm{MC}}_{i,\min} + m_{\mathrm{bid}}\right) LF_i \delta^{\mathrm{load}}_{i,p}
}
\qquad \forall i,p
\]

#### Causal logic
- **Why modified:** the load-up stack was too sensitive at the margin.
- **What changed:** each active load-up band must sit at least \(m_{\mathrm{bid}}\) above the minimum-output marginal cost floor.
- **Expected effect:** more robust bid-stack calibration and less threshold clustering.

---

## 4.2 Unit physical operation constraints

### (C15) Ramp-up hard feasibility limit — **unchanged**

\[
Q^{E}_{i,t} - Q^{E}_{i,t-1} \le R^{\mathrm{up}}_i \cdot 5,
\qquad \forall i,\ t\ge 2
\]

### (C16) Ramp-down hard feasibility limit — **unchanged**

\[
Q^{E}_{i,t-1} - Q^{E}_{i,t} \le R^{\mathrm{dn}}_i \cdot 5,
\qquad \forall i,\ t\ge 2
\]

### (C16a-new) Upward movement linking constraint — **new**  
**Source:** **Rec 3**

\[
\boxed{
r^{\mathrm{up}}_{i,t} \ge Q^E_{i,t} - Q^E_{i,t-1}
}
\qquad \forall i,\ t\ge 2
\]

### (C16b-new) Downward movement linking constraint — **new**  
**Source:** **Rec 3**

\[
\boxed{
r^{\mathrm{dn}}_{i,t} \ge Q^E_{i,t-1} - Q^E_{i,t}
}
\qquad \forall i,\ t\ge 2
\]

### (C16c-new) Nonnegativity of movement variables — already by definition

\[
r^{\mathrm{up}}_{i,t} \ge 0,\qquad r^{\mathrm{dn}}_{i,t} \ge 0
\qquad \forall i,\ t\ge 2
\]

#### Causal logic
- **Why modified:** the optimiser previously had no preference between smooth and highly volatile feasible dispatch.
- **What changed:** movement magnitudes are measured explicitly and penalised in the objective.
- **Expected effect:** fewer unnecessary movements, lower incidence of false ramp/headroom bottlenecks, improved energy/FCAS coexistence.

---

## 4.3 Unit commitment constraints

All unit commitment constraints are **unchanged**, as the report shows \(u,v,w\) are stable and should not be altered.

### (C26a) Startup/shutdown logic — **unchanged**

\[
v_{i,t} - w_{i,t} = u_{i,t} - u_{i,t-1},
\qquad \forall i,t
\]

with \(u_{i,0}=1\).

### (C26b) Startup/shutdown mutual exclusivity — **unchanged**

\[
v_{i,t} + w_{i,t} \le 1,
\qquad \forall i,t
\]

### (C27) Minimum up time — **unchanged**

\[
\sum_{s=\max(1,t-MUT_i+1)}^{t} v_{i,s} \le u_{i,t},
\qquad \forall i,t
\]

### (C28) Minimum down time — **unchanged**

\[
\sum_{s=\max(1,t-MDT_i+1)}^{t} w_{i,s} \le 1-u_{i,t},
\qquad \forall i,t
\]

---

## 4.4 FCAS technical feasibility constraints

All FCAS technical feasibility constraints are **unchanged**.

### (C19) FCAS enablement price monotonicity — **unchanged**

\[
p^{\mathrm{AS}}_{i,q+1,f} \ge p^{\mathrm{AS}}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f
\]

### (C21) FCAS response capability upper bound — **unchanged**

\[
Q^{\mathrm{AS}}_{i,t,f} \le \overline R_{i,f} u_{i,t},
\qquad \forall i,t,f
\]

### (C22) FCAS enablement limit constraints — **unchanged**

\[
Q^E_{i,t} \ge Q^{\mathrm{en,min}}_{i,f} - M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

\[
Q^E_{i,t} \le Q^{\mathrm{en,max}}_{i,f} + M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

\[
Q^{\mathrm{AS}}_{i,t,f} \le M z_{i,t,f},
\qquad \forall i,t,f
\]

### (C23) Response-time-implied ramp capability constraints — **unchanged**

\[
Q^{\mathrm{AS}}_{i,t,f} \le R^{\mathrm{up}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\mathrm{raise}}
\]

\[
Q^{\mathrm{AS}}_{i,t,f} \le R^{\mathrm{dn}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\mathrm{lower}}
\]

---

## 4.5 Co-optimisation capacity-sharing constraints

These constraints remain **unchanged** structurally.  
The recommendations explicitly say the issue is not mis-set physical limits, so these must not be relaxed.

### (C24) Raise FCAS headroom constraint — **unchanged**

\[
Q^E_{i,t} + \sum_{f\in\mathcal F^{\mathrm{raise}}} Q^{\mathrm{AS}}_{i,t,f}
\le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

### (C25) Lower FCAS footroom constraint — **unchanged**

\[
Q^E_{i,t} - \sum_{f\in\mathcal F^{\mathrm{lower}}} Q^{\mathrm{AS}}_{i,t,f}
\ge \underline Q^E_i u_{i,t},
\qquad \forall i,t
\]

The expected improvement comes indirectly from smoother and more robust energy dispatch, not from altering these physical constraints.

---

# 5. Complete Refined Decision Logic

This section states the strategy as an executable optimisation logic over all units and all intervals.

## Step 1: Bias-correct the energy-price forecast  
**Source:** **Rec 2**

For each interval \(t\), construct the adjusted point forecast:

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - b_E
\]

or, if using blockwise calibration,

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - \hat b_{\mathrm{block}(t)}
\]

This adjusted forecast replaces the raw energy-price forecast everywhere energy-price input enters:
- spot revenue term in the objective
- load-up clearing condition
- load-down clearing condition

FCAS forecasts remain unchanged:

\[
\hat P^{\mathrm{AS}}_{f,t}\ \text{unchanged}
\]

## Step 2: Build the load-up energy bid stack with added robustness  
**Source:** **Rec 4**

For each unit \(i\) and energy band \(p\):

- active load-up bands must satisfy
  \[
  p^{\mathrm{load}}_{i,p} \ge (c^{\mathrm{MC}}_{i,\min}+m_{\mathrm{bid}})LF_i\,\delta^{\mathrm{load}}_{i,p}
  \]
- adjacent active load-up bands must satisfy
  \[
  p^{\mathrm{load}}_{i,p+1} \ge p^{\mathrm{load}}_{i,p}
  + \Delta p_{\min}\left(\delta^{\mathrm{load}}_{i,p+1}+\delta^{\mathrm{load}}_{i,p}-1\right)
  \]

All load-down and FCAS bid-stack rules remain unchanged.

## Step 3: Determine conservative load-up clearing feasibility  
**Source:** **Rec 1**

For each \((i,t,p)\), load-up band \(p\) can clear only if its offer is below the conservative adjusted threshold, or the model pays for an override through slack:

\[
p^{\mathrm{load}}_{i,p}
\le
(\hat P^{E,\mathrm{adj}}_t-m_E)LF_i
+ M(1-\alpha^{\mathrm{load}}_{i,t,p})
+ s^{\mathrm{load}}_{i,t,p}
\]

with

\[
q^{\mathrm{load}}_{i,t,p}\le \overline Q^E_i \alpha^{\mathrm{load}}_{i,t,p},
\qquad
s^{\mathrm{load}}_{i,t,p}\ge 0
\]

Thus:
- the model is **more conservative by default** via \(m_E\),
- but can still clear marginal bands when justified, by using \(s^{\mathrm{load}}_{i,t,p}\) and paying \(\lambda^{\mathrm{clear}}\).

## Step 4: Determine load-down and FCAS clearing  
**Source:** unchanged except for **Rec 2** energy-price replacement in load-down

- Load-down:
  \[
  p^{\mathrm{off}}_{i,p}
  \le
  \hat P^{E,\mathrm{adj}}_t LF_i + M(1-\alpha^{\mathrm{off}}_{i,t,p})
  \]
- FCAS:
  \[
  p^{\mathrm{AS}}_{i,q,f} \le \hat P^{\mathrm{AS}}_{f,t} + M(1-\alpha^{\mathrm{AS}}_{i,t,q,f})
  \]

FCAS logic is otherwise unchanged.

## Step 5: Dispatch and commitment remain physically feasible  
**Source:** unchanged + **Rec 3**

For every unit and interval:
- satisfy output bounds
- satisfy self-dispatch/load-down relation
- satisfy ramp-rate hard limits
- satisfy commitment logic
- satisfy FCAS enablement and co-optimisation constraints

Additionally, dispatch movement is measured by:

\[
r^{\mathrm{up}}_{i,t} \ge Q^E_{i,t} - Q^E_{i,t-1},
\qquad
r^{\mathrm{dn}}_{i,t} \ge Q^E_{i,t-1} - Q^E_{i,t}
\]

These do not alter feasibility; they only affect the objective through a penalty.

## Step 6: Optimise expected profit net of robustness penalties  
**Source:** **Rec 1**, **Rec 2**, **Rec 3**

The model selects:
- bid prices,
- band quantities,
- self-dispatch levels,
- unit commitment status,
- FCAS offers,

to maximise:

\[
\text{energy revenue on } \hat P^{E,\mathrm{adj}}_t
+ \text{FCAS revenue}
- \text{variable cost}
- \text{startup cost}
- \text{soft-clearing slack penalty}
- \text{dispatch-movement penalty}
\]

over all \(i\in\mathcal I\) and \(t\in\mathcal T\).

---

# 6. Consolidated Mathematical Formulation

## 6.1 Objective

\[
\boxed{
\begin{aligned}
\max \ \Pi^{\mathrm{ref}} = \sum_{i \in \mathcal{I}} \Bigg[
&\Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E,\mathrm{adj}}_t \cdot LF_i \cdot Q^{E}_{i,t}
+ \Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\mathrm{AS}}_{f,t} \cdot Q^{\mathrm{AS}}_{i,t,f} \\
&- \sum_{t \in \mathcal{T}} C^{\mathrm{var,PWL}}_{i,t}
- \sum_{t \in \mathcal{T}} C^{\mathrm{SU}}_i v_{i,t}
\Bigg]
-\lambda^{\mathrm{clear}} \sum_{i,t,p} s^{\mathrm{load}}_{i,t,p}
-\lambda^{\mathrm{ramp}} \sum_{i}\sum_{t=2}^{288}\left(r^{\mathrm{up}}_{i,t}+r^{\mathrm{dn}}_{i,t}\right)
\end{aligned}
}
\]

## 6.2 Key changed constraints

\[
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - b_E
\quad \text{or} \quad
\hat P^{E,\mathrm{adj}}_t = \hat P^E_t - \hat b_{\mathrm{block}(t)}
\]

\[
p^{\mathrm{load}}_{i,p}
\le
(\hat P^{E,\mathrm{adj}}_t-m_E)LF_i
+M(1-\alpha^{\mathrm{load}}_{i,t,p})
+s^{\mathrm{load}}_{i,t,p}
\]

\[
p^{\mathrm{off}}_{i,p}
\le
\hat P^{E,\mathrm{adj}}_t LF_i + M(1-\alpha^{\mathrm{off}}_{i,t,p})
\]

\[
p^{\mathrm{load}}_{i,p+1}
\ge
p^{\mathrm{load}}_{i,p}
+
\Delta p_{\min}(\delta^{\mathrm{load}}_{i,p+1}+\delta^{\mathrm{load}}_{i,p}-1)
\]

\[
p^{\mathrm{load}}_{i,p}
\ge
(c^{\mathrm{MC}}_{i,\min}+m_{\mathrm{bid}})LF_i\delta^{\mathrm{load}}_{i,p}
\]

\[
r^{\mathrm{up}}_{i,t} \ge Q^E_{i,t}-Q^E_{i,t-1}
\]

\[
r^{\mathrm{dn}}_{i,t} \ge Q^E_{i,t-1}-Q^E_{i,t}
\]

All remaining constraints are unchanged from the current model.

---

# 7. Before-vs-After Summary by Recommendation

## 7.1 Rec 2: Energy-price bias correction

### Before
Raw forecast used directly:
\[
\hat P^E_t
\]

### After
Bias-corrected forecast used everywhere energy price enters:
\[
\hat P^{E,\mathrm{adj}}_t=\hat P^E_t-b_E
\]

### Why
To remove the known systematic under-forecast bias before it distorts bidding and dispatch.

### Expected effect
Less systematic under-dispatch and under-clearing.

---

## 7.2 Rec 1: Conservative soft-clearing for load-up bands

### Before
Hard binary threshold:
\[
p^{\mathrm{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\mathrm{load}}_{i,t,p})
\]

### After
Conservative threshold plus penalised slack:
\[
p^{\mathrm{load}}_{i,p}
\le
(\hat P^{E,\mathrm{adj}}_t-m_E)LF_i
+M(1-\alpha^{\mathrm{load}}_{i,t,p})
+s^{\mathrm{load}}_{i,t,p}
\]

and objective penalty:
\[
-\lambda^{\mathrm{clear}}\sum s^{\mathrm{load}}_{i,t,p}
\]

### Why
To reduce discrete acceptance flips caused by moderate price forecast error.

### Expected effect
Smoother acceptance behaviour and reduced downstream dispatch instability.

---

## 7.3 Rec 3: Dispatch-smoothing regularisation

### Before
Only hard ramp limits existed.

### After
Keep hard ramp limits unchanged, and add:
\[
r^{\mathrm{up}}_{i,t}\ge Q^E_{i,t}-Q^E_{i,t-1},\qquad
r^{\mathrm{dn}}_{i,t}\ge Q^E_{i,t-1}-Q^E_{i,t}
\]
with objective penalty:
\[
-\lambda^{\mathrm{ramp}}\sum (r^{\mathrm{up}}_{i,t}+r^{\mathrm{dn}}_{i,t})
\]

### Why
To make the optimiser prefer smooth feasible dispatch over jagged feasible dispatch.

### Expected effect
Fewer false bottlenecks in ramp and FCAS-sharing constraints.

---

## 7.4 Rec 4: Minimum band spacing and load-up safety margin

### Before
Simple monotonicity and basic marginal-cost floor:
\[
p^{\mathrm{load}}_{i,p+1}\ge p^{\mathrm{load}}_{i,p}
\]
\[
p^{\mathrm{load}}_{i,p}\ge c^{\mathrm{MC}}_{i,\min}LF_i\delta^{\mathrm{load}}_{i,p}
\]

### After
Spaced active-band monotonicity:
\[
p^{\mathrm{load}}_{i,p+1}
\ge
p^{\mathrm{load}}_{i,p}
+\Delta p_{\min}(\delta^{\mathrm{load}}_{i,p+1}+\delta^{\mathrm{load}}_{i,p}-1)
\]

and safety-margin floor:
\[
p^{\mathrm{load}}_{i,p}
\ge
(c^{\mathrm{MC}}_{i,\min}+m_{\mathrm{bid}})LF_i\delta^{\mathrm{load}}_{i,p}
\]

### Why
To prevent bid-band clustering near the clearing threshold.

### Expected effect
More stable load-up bid-stack shape and less marginal band switching.

---

# 8. Final Refined Strategy Statement

The refined Bayswater joint bidding strategy remains a **point-forecast MILP co-optimisation model** over energy and FCAS, but now with four targeted robustness improvements:

1. **Energy prices are first bias-corrected**:
   \[
   \hat P^{E,\mathrm{adj}}_t=\hat P^E_t-b_E
   \]
   (**Rec 2**)

2. **Load-up energy band clearing is no longer governed by a purely hard threshold**.  
   Instead, each load-up offer must satisfy a **conservative adjusted clearing threshold**:
   \[
   p^{\mathrm{load}}_{i,p}\le (\hat P^{E,\mathrm{adj}}_t-m_E)LF_i + M(1-\alpha^{\mathrm{load}}_{i,t,p}) + s^{\mathrm{load}}_{i,t,p}
   \]
   and any use of slack is penalised in the objective.
   (**Rec 1**)

3. **Load-up bid prices are made more robust** by requiring:
   - a minimum spacing between adjacent active load-up bands,
   - a positive safety margin above the marginal-cost floor.
   (**Rec 4**)

4. **Dispatch volatility is explicitly penalised** via movement variables:
   \[
   r^{\mathrm{up}}_{i,t},\ r^{\mathrm{dn}}_{i,t}
   \]
   so the optimiser prefers smoother feasible trajectories while still respecting the original hard ramp and FCAS-sharing constraints.
   (**Rec 3**)

Everything else in the original model remains **unchanged**.

If you want, I can next rewrite this into a **clean “paper-style” formulation** with numbered equations only, or into a **short operational decision-flow version** for traders.
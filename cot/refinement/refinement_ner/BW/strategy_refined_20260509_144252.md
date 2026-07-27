# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete decision logic** obtained by applying the recommendation report **exactly and only where recommended**.  
I keep the original optimization structure, unit-commitment structure, FCAS co-optimisation structure, and bidding form **unchanged unless explicitly modified by a recommendation**.

---

# 1. Refinement Summary by Recommendation ID

- **[Rec 1]** Replace deterministic single-path energy-price treatment with **scenario-based expected energy revenue**, with an optional downside-risk penalty.
- **[Rec 2]** Replace hard deterministic forecast-threshold energy clearing binaries with **probabilistic clearing treatment** for energy bids.
- **[Rec 3]** Replace hard full-stack load-up monotonicity with **soft monotonicity** using slack penalties.
- **[Rec 4]** Add **internal ramp scheduling margins** to ramp-up and ramp-down constraints.
- **[Rec 5]** Recalibrate **FCAS enablement lower bounds** by service and add a service-specific safety offset.

All other logic is **unchanged**.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and Indices

The following original sets remain **unchanged**:

- Units: \(\mathcal I=\{1,2,3,4\}\)
- Trading intervals: \(\mathcal T=\{1,\dots,48\}\)
- Energy bid bands: \(\mathcal P=\{1,\dots,10\}\)
- FCAS bid bands: \(\mathcal Q=\{1,\dots,10\}\)
- FCAS services: \(\mathcal F\)
- Raise and lower FCAS subsets: \(\mathcal F^{\text{raise}}, \mathcal F^{\text{lower}}\)

### New set introduced by [Rec 1]

- \(\Omega=\{1,\dots,S\}\): set of energy-price scenarios

---

## 2.2 Decision Variables

## 2.2.1 Energy bidding variables

The following variables remain **unchanged**:

- \(p^{\text{load}}_{i,p}\): load-up band price
- \(p^{\text{off}}_{i,p}\): load-down band price
- \(q^{\text{load}}_{i,t,p}\): load-up band quantity
- \(q^{\text{off}}_{i,t,p}\): load-down band quantity
- \(\delta^{\text{load}}_{i,p}\): load-up band activation binary
- \(\delta^{\text{off}}_{i,p}\): load-down band activation binary
- \(Q^{\text{self}}_{i,t}\): self-dispatch level

### Modified variable by [Rec 2]

- \(a^{\text{load}}_{i,t,p} \in [0,1]\): continuous cleared/accepted fraction of load-up band \(p\) of unit \(i\) at interval \(t\)

This variable replaces the original binary clearing variable \(\alpha^{\text{load}}_{i,t,p}\) in the load-up energy clearing logic only.

### Unchanged variables

- \(\alpha^{\text{off}}_{i,t,p}\in\{0,1\}\): load-down band clearing binary — **unchanged**
- \(\alpha^{\text{AS}}_{i,t,q,f}\in\{0,1\}\): FCAS clearing binary — **unchanged**
- \(u_{i,t},v_{i,t},w_{i,t}\): unit commitment variables — **unchanged**
- \(p^{\text{AS}}_{i,q,f}, q^{\text{AS}}_{i,t,q,f}\): FCAS bidding variables — **unchanged**
- \(z_{i,t,f}\): FCAS service provision binary — **unchanged**
- \(C^{\text{var,PWL}}_{i,t}\): variable cost approximation — **unchanged**

---

## 2.2.2 New decision variables introduced by [Rec 3]

To soften load-up price monotonicity:

- \(\xi^{\text{mono}}_{i,p} \in \mathbb R_+\): nonnegative monotonicity slack between load-up bands \(p\) and \(p+1\), for \(p=1,\dots,9\)

Optional downside-risk term from [Rec 1]:

- \(\text{RiskDown} \ge 0\): downside-risk penalty proxy  
  Since the report allows either CVaR or worst-case regret and does not mandate one exact form, this term is included as a generic risk penalty placeholder. If the operator chooses not to activate downside-risk control, set \(\lambda_{\text{risk}}=0\).

---

## 2.3 Intermediate Variables

The following definitions remain **unchanged**:

\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p},\qquad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p},
\]
\[
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},
\qquad
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f}.
\]

---

## 2.4 Parameters

## 2.4.1 Energy-price forecast inputs

### Replaced by [Rec 1]

The original point forecast \(\hat P^E_t\) used in the objective is replaced by scenario inputs:

- \(P^{E,\omega}_t\): energy price in scenario \(\omega\) at interval \(t\)
- \(\pi_\omega\): probability weight of scenario \(\omega\), satisfying
\[
\pi_\omega \ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1
\]

Recommended initialization from [Rec 1]:

- \(S=5\)
- scenarios corresponding to rolling empirical forecast-error quantiles P10/P30/P50/P70/P90

### New parameter introduced by [Rec 2]

- \(\bar a^{\text{load}}_{i,t,p}\in[0,1]\): exogenous acceptance-probability cap for load-up band \(p\) of unit \(i\) at interval \(t\)

This is estimated from historical residual/clearing behavior.

Optional operational cutoff from [Rec 2]:

- if \(\bar a^{\text{load}}_{i,t,p}<0.10\), the band may be operationally suppressed by setting its available cleared fraction to zero.

---

## 2.4.2 Monotonicity softening parameter from [Rec 3]

- \(\rho^{\text{mono}} \ge 0\): penalty coefficient on monotonicity slack

Recommended initial value:
\[
\rho^{\text{mono}} = 10
\]

---

## 2.4.3 Ramp margin parameters from [Rec 4]

- \(\gamma^{\text{up}} \in [0,1)\): internal ramp-up scheduling margin
- \(\gamma^{\text{dn}} \in [0,1)\): internal ramp-down scheduling margin

Recommended initial values:
\[
\gamma^{\text{up}}=0.10,\qquad \gamma^{\text{dn}}=0.05
\]

Define effective scheduled ramp limits:
\[
\widetilde R^{\text{up}}_i=(1-\gamma^{\text{up}})R^{\text{up}}_i,\qquad
\widetilde R^{\text{dn}}_i=(1-\gamma^{\text{dn}})R^{\text{dn}}_i
\]

---

## 2.4.4 FCAS lower-bound recalibration parameters from [Rec 5]

The original common \(Q^{\text{en,min}}_{i,f}\) calibration is replaced by service-specific calibration.

- \(r^{\text{en,min}}_f\): service-specific enablement minimum ratio
- \(m^{\text{en}}_f \ge 0\): service-specific enablement offset in MW

Effective FCAS enablement lower bound:
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m^{\text{en}}_f
\]

Recommended initial values from [Rec 5]:
\[
(r^{\text{en,min}}_f)_{f\in\mathcal F}
=
[0.22,\,0.22,\,0.18,\,0.18,\,0.15,\,0.15,\,0.18,\,0.18,\,0.22,\,0.22]
\]
\[
(m^{\text{en}}_f)_{f\in\mathcal F}
=
[0,\,0,\,15,\,15,\,20,\,20,\,15,\,15,\,0,\,0]
\]

and
\[
Q^{\text{en,min}}_{i,f}=r^{\text{en,min}}_f\cdot \overline Q^E_i
\]

---

## 2.4.5 Risk parameter from [Rec 1]

- \(\lambda_{\text{risk}}\ge 0\): weight on downside-risk penalty

Recommended initial range:
\[
\lambda_{\text{risk}} \in [0.10,\,0.20],\qquad \text{start at }0.15
\]

---

# 3. Updated Objective Function

## 3.1 Refined objective

### Before
The original model maximized deterministic spot revenue using one point forecast \(\hat P^E_t\).

### After: [Rec 1], [Rec 3]
The refined model maximizes **scenario-weighted expected energy revenue**, plus FCAS revenue, minus variable cost, startup cost, and monotonicity-slack penalty, and optionally minus downside-risk penalty:

\[
\max \ \Pi^{\text{ref}}
=
\underbrace{
\sum_{\omega\in\Omega}\pi_\omega
\left[
\Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T} P^{E,\omega}_t \, LF_i \, Q^E_{i,t}
\right]
}_{\text{[Rec 1] Expected scenario-based energy revenue}}
\]
\[
\qquad
+\underbrace{
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}
\hat P^{\text{AS}}_{f,t}\,Q^{\text{AS}}_{i,t,f}
}_{\text{FCAS revenue, unchanged}}
-\underbrace{
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
}_{\text{Variable cost, unchanged}}
-\underbrace{
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C^{\text{SU}}_i\,v_{i,t}
}_{\text{Startup cost, unchanged}}
\]
\[
\qquad
-\underbrace{
\rho^{\text{mono}}\sum_{i\in\mathcal I}\sum_{p=1}^{9}\xi^{\text{mono}}_{i,p}
}_{\text{[Rec 3] Soft monotonicity penalty}}
-\underbrace{
\lambda_{\text{risk}}\cdot \text{RiskDown}
}_{\text{[Rec 1] Optional downside-risk penalty}}
\]

### Causal logic
- **Why modified:** [Rec 1] identifies the single energy-price forecast as invalid and a major source of objective instability.
- **What changed:** deterministic energy revenue is replaced by scenario-weighted expected energy revenue; a risk penalty is optionally added.
- **Expected effect:** less sensitivity to one erroneous price path, less unstable energy positioning, and reduced spillover into C3/C11/C15 behavior.

### Unchanged
- FCAS revenue term: **unchanged**
- Variable cost term: **unchanged**
- Startup cost term: **unchanged**
- PWL cost representation: **unchanged**

---

# 4. Updated Constraint Set

---

## 4.1 Energy bidding structure constraints

## (C1) Price band mutual exclusivity — unchanged

\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,
\qquad \forall i\in\mathcal I,\ p\in\mathcal P
\]

## (C2) Shared 10-band limit — unchanged

\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}
+\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}
\le 10,
\qquad \forall i\in\mathcal I
\]

## (C3a-load) Inactive load-up band quantity forced to zero — unchanged

\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \,\delta^{\text{load}}_{i,p},
\qquad \forall i,t,p
\]

## (C3a-off) Inactive load-down band quantity forced to zero — unchanged

\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i \,\delta^{\text{off}}_{i,p},
\qquad \forall i,t,p
\]

---

## (C3b-load) Load-up probabilistic clearing quantity coupling — modified by [Rec 2]

### Before
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \,\alpha^{\text{load}}_{i,t,p}
\]

with binary \(\alpha^{\text{load}}_{i,t,p}\).

### After
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \, a^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\]

where
\[
0\le a^{\text{load}}_{i,t,p}\le 1
\]

### Causal logic
- **Why modified:** [Rec 2] found hard threshold clearing created discontinuous 0/1 jumps.
- **What changed:** binary acceptance is replaced by a continuous accepted fraction.
- **Expected effect:** smoother response of cleared load-up quantity to forecast uncertainty.

---

## (C3c-load) Exogenous probabilistic acceptance cap — added by [Rec 2]

### Before
\[
p^{\text{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]

### After
\[
a^{\text{load}}_{i,t,p}\le \bar a^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\]

Optional operational cutoff, if used:
\[
\bar a^{\text{load}}_{i,t,p}<0.10 \ \Rightarrow\ a^{\text{load}}_{i,t,p}=0
\]

### Causal logic
- **Why modified:** [Rec 2] explicitly recommends removing the hard Big-\(M\) threshold against a single forecast and using probabilistic acceptance.
- **What changed:** forecast-threshold clearing is replaced by an exogenous probability cap.
- **Expected effect:** removes structural threshold-flipping around bid prices.

---

## (C3b-off) Uncleared load-down band quantity forced to zero — unchanged

\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i \,\alpha^{\text{off}}_{i,t,p},
\qquad \forall i,t,p
\]

## (C3d-off) Load-down price clearing condition — unchanged

\[
p^{\text{off}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p}),
\qquad \forall i,t,p
\]

### Note on traceability
[Rec 2] explicitly targets the **load-up** hard forecast-threshold clearing family \(C3c\_load\_price\_clear\_*\).  
The report does **not** recommend changing load-down clearing logic, so it remains **unchanged**.

---

## (C4) Self-dispatch level and unit commitment — unchanged

\[
\underline Q^E_i\,u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

## (C5) Intermediate-variable definitions — unchanged

\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p},\quad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p},\quad
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},
\qquad \forall i,t
\]

\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q} q^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,f
\]

## (C5e) Uncleared FCAS band quantity forced to zero — unchanged

\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i \,\alpha^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
\]

## (C5f) FCAS price clearing condition — unchanged

\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),
\qquad \forall i,t,q,f
\]

---

## (C6) Dispatched output physical bounds — unchanged

\[
\underline Q^E_i\,u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t
\]

## (C7) Load-up quantity upper bound — unchanged

\[
Q^{\text{load}}_{i,t}\le \overline Q^E_i-Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

## (C8) Load-down quantity equals SDL — unchanged

\[
Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

---

## (C11) Load-up price monotonicity — modified by [Rec 3]

### Before
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

### After
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi^{\text{mono}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
\xi^{\text{mono}}_{i,p}\ge 0,
\qquad \forall i,\ p=1,\dots,9
\]

The original upper-bound activation linkage remains **unchanged**:
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}} LF_i \,\delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

### Causal logic
- **Why modified:** [Rec 3] found hard monotonic chaining propagates one band mispricing into the entire stack.
- **What changed:** monotonicity is softened via nonnegative slack \(\xi^{\text{mono}}_{i,p}\), penalized in the objective.
- **Expected effect:** local forecast error causes local bid adjustment rather than full-stack cascade.

### Note
The report allows either **soft monotonicity** or **segmented monotonicity**.  
I adopt **soft monotonicity**, because it is explicitly specified mathematically in [Rec 3] and preserves the full original 10-band structure with minimal modification.

---

## (C12) Load-down price monotonicity and range — unchanged

\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

\[
\underline P^{\text{MFP}}LF_i\le p^{\text{off}}_{i,p}\le -10^{-6},
\qquad \forall i,p
\]

## (C13) Load-up price floor — unchanged

\[
c^{\text{MC}}_{i,\min}
=
\frac{c^{\text{fuel}}_i}{LF_i}
\left[
a_i+2b_i\underline Q^E_i+3c_i(\underline Q^E_i)^2
\right]
+c^{\text{VOC}}_i
\]

\[
p^{\text{load}}_{i,p}\ge c^{\text{MC}}_{i,\min} LF_i\,\delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

---

# 4.2 Unit physical operation constraints

## (C15) Ramp-up constraint — modified by [Rec 4]

### Before
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30
\]

### After
\[
Q^E_{i,t}-Q^E_{i,t-1}\le \widetilde R^{\text{up}}_i \cdot 30
=
(1-\gamma^{\text{up}})R^{\text{up}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

### Causal logic
- **Why modified:** [Rec 4] found scheduling at the full physical ramp leaves no internal recovery margin.
- **What changed:** the effective scheduled ramp-up rate is reduced by margin \(\gamma^{\text{up}}\).
- **Expected effect:** preserves operational headroom to recover from under-forecast price paths.

---

## (C16) Ramp-down constraint — modified by [Rec 4]

### Before
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30
\]

### After
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \widetilde R^{\text{dn}}_i \cdot 30
=
(1-\gamma^{\text{dn}})R^{\text{dn}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

### Causal logic
- **Why modified:** [Rec 4] recommends adding a smaller internal margin on down-ramp scheduling as well.
- **What changed:** effective scheduled ramp-down capability is reduced by \(\gamma^{\text{dn}}\).
- **Expected effect:** smoother energy trajectory and less brittle ramp saturation.

---

# 4.3 Unit commitment constraints

All unit commitment constraints remain **unchanged**:

## (C26a) Startup/shutdown logic — unchanged

\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},
\qquad \forall i,t
\]

with \(u_{i,0}=1\).

## (C26b) Startup/shutdown mutual exclusivity — unchanged

\[
v_{i,t}+w_{i,t}\le 1,
\qquad \forall i,t
\]

## (C27) Minimum up time — unchanged

\[
\sum_{s=\max(1,t-MUT_i+1)}^t v_{i,s}\le u_{i,t},
\qquad \forall i,t
\]

## (C28) Minimum down time — unchanged

\[
\sum_{s=\max(1,t-MDT_i+1)}^t w_{i,s}\le 1-u_{i,t},
\qquad \forall i,t
\]

---

# 4.4 FCAS technical feasibility constraints

## (C19) FCAS enablement price monotonicity — unchanged

\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f\in\mathcal F
\]

## (C21) FCAS response capability upper bound — unchanged

\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}u_{i,t},
\qquad \forall i,t,f
\]

---

## (C22a) FCAS enablement lower bound — modified by [Rec 5]

### Before
\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

### After
\[
Q^E_{i,t}\ge Q^{\text{en,min,eff}}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]
with
\[
Q^{\text{en,min,eff}}_{i,f}
=
Q^{\text{en,min}}_{i,f}-m^{\text{en}}_f
=
r^{\text{en,min}}_f\,\overline Q^E_i-m^{\text{en}}_f
\]

### Causal logic
- **Why modified:** [Rec 5] found a common lower-bound ratio across all services was too blunt and falsely binding.
- **What changed:** service-specific lower-bound ratios are used, plus a service-specific downward MW offset.
- **Expected effect:** fewer spurious FCAS-energy corner solutions when energy schedules move.

---

## (C22b) FCAS enablement upper bound — unchanged

\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

## (C22c) FCAS-service activation linkage — unchanged

\[
Q^{\text{AS}}_{i,t,f}\le M z_{i,t,f},
\qquad \forall i,t,f
\]

## (C23) Response-time ramp capability constraints — unchanged

\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{up}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]

\[
Q^{\text{AS}}_{i,t,f}\le R^{\text{dn}}_i \tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

---

# 4.5 Co-optimisation capacity sharing constraints

These remain **unchanged**:

## (C24) Raise FCAS headroom constraint — unchanged

\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
\le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

## (C25) Lower FCAS footroom constraint — unchanged

\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
\ge \underline Q^E_i u_{i,t},
\qquad \forall i,t
\]

---

# 5. PWL Variable Cost Approximation

This section is **unchanged**.

Breakpoints:
\[
x_i^k=\frac{k}{K}\overline Q^E_i,\qquad k=0,1,\dots,K
\]

Cost values:
\[
y_i^k=
\Delta t\left[
\frac{c^{\text{fuel}}_i}{LF_i}
\left(a_ix_i^k+b_i(x_i^k)^2+c_i(x_i^k)^3\right)
+c^{\text{VOC}}_i x_i^k
\right]
\]

PWL relation:
\[
C^{\text{var,PWL}}_{i,t}
=
\text{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right),
\qquad \forall i,t
\]

---

# 6. Complete Refined Strategy Logic

The refined strategy is therefore:

1. For every unit \(i\), interval \(t\), bid band \(p\), FCAS service \(f\), and FCAS band \(q\), choose:
   - energy bid prices and quantities,
   - FCAS prices and quantities,
   - self-dispatch levels,
   - unit commitment states,
   - FCAS enablement decisions,
   - probabilistic load-up clearing fractions,
   - monotonicity slack variables.

2. Maximize:
   - **scenario-weighted expected energy revenue** [Rec 1],
   - plus FCAS enablement revenue,
   - minus generation variable cost,
   - minus startup cost,
   - minus soft-monotonicity penalty [Rec 3],
   - minus optional downside-risk penalty [Rec 1].

3. Subject to:
   - original band-count and activation rules,
   - revised probabilistic load-up clearing rules [Rec 2],
   - unchanged load-down and FCAS clearing rules,
   - unchanged self-dispatch and energy-balance rules,
   - softened load-up price monotonicity [Rec 3],
   - ramp constraints with internal scheduling margins [Rec 4],
   - unchanged unit commitment logic,
   - FCAS lower enablement bounds recalibrated by service with offsets [Rec 5],
   - unchanged FCAS upper enablement, response-time, and co-optimisation sharing limits.

---

# 7. Comparative Explanation: Before vs After

## 7.1 Energy-price treatment

### Before
A single point forecast \(\hat P^E_t\) directly determined:
- spot-revenue value in the objective,
- load-up clearing threshold through hard Big-\(M\) logic.

### After
By **[Rec 1]**, the objective uses:
\[
\sum_{\omega}\pi_\omega P^{E,\omega}_t
\]
instead of one \(\hat P^E_t\).

By **[Rec 2]**, load-up clearing is no longer triggered by a hard threshold against one forecast, but by:
\[
a^{\text{load}}_{i,t,p}\le \bar a^{\text{load}}_{i,t,p}
\]

### Effect expected
Less sensitivity to invalid point-forecast errors and fewer binary threshold jumps.

---

## 7.2 Load-up clearing logic

### Before
Load-up clearing used binary \(\alpha^{\text{load}}_{i,t,p}\) and Big-\(M\) threshold logic.

### After
By **[Rec 2]**, binary threshold clearing is replaced by continuous probabilistic clearing fraction \(a^{\text{load}}_{i,t,p}\in[0,1]\).

### Unchanged
- Load-down clearing remains unchanged.
- FCAS clearing remains unchanged.

---

## 7.3 Load-up monotonicity

### Before
Strict full-chain monotonicity:
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}
\]

### After
By **[Rec 3]**, soft monotonicity:
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi^{\text{mono}}_{i,p}
\]
with objective penalty
\[
-\rho^{\text{mono}}\sum\xi^{\text{mono}}_{i,p}
\]

### Effect expected
Localizes bid-stack adaptation and avoids cascade effects across all bands.

---

## 7.4 Ramp scheduling

### Before
Energy schedule could use 100% of physical ramp.

### After
By **[Rec 4]**, effective scheduled ramp is reduced to:
\[
(1-\gamma^{\text{up}})R^{\text{up}}_i,\qquad
(1-\gamma^{\text{dn}})R^{\text{dn}}_i
\]

### Effect expected
Creates internal maneuvering room under forecast miss.

---

## 7.5 FCAS lower enablement bounds

### Before
One common ratio calibration was effectively used across services.

### After
By **[Rec 5]**, lower enablement bounds are service-specific and offset-adjusted:
\[
Q^{\text{en,min,eff}}_{i,f}=r^{\text{en,min}}_f\overline Q^E_i-m^{\text{en}}_f
\]

### Effect expected
Reduces false lower-bound binding, especially for slower and regulation services.

---

# 8. Final Refined Optimization Model

For clarity, the **complete refined executable model** is:

\[
\max \ \Pi^{\text{ref}}
=
\sum_{\omega\in\Omega}\pi_\omega
\left[
\Delta t \sum_{i,t} P^{E,\omega}_t LF_i Q^E_{i,t}
\right]
+\Delta t\sum_{i,t,f}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-\sum_{i,t}C^{\text{var,PWL}}_{i,t}
-\sum_{i,t}C^{\text{SU}}_iv_{i,t}
-\rho^{\text{mono}}\sum_{i,p}\xi^{\text{mono}}_{i,p}
-\lambda_{\text{risk}}\text{RiskDown}
\]

subject to:

### Unchanged constraints
\[
\text{(C1), (C2), (C3a-load), (C3a-off), (C3b-off), (C3d-off), (C4), (C5), (C5e), (C5f), (C6), (C7), (C8), (C12), (C13), (C19), (C21), (C22b), (C22c), (C23), (C24), (C25), (C26a), (C26b), (C27), (C28)}
\]

### Modified / added constraints
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i a^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\tag{Rec 2}
\]
\[
0\le a^{\text{load}}_{i,t,p}\le \bar a^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\tag{Rec 2}
\]
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi^{\text{mono}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\tag{Rec 3}
\]
\[
\xi^{\text{mono}}_{i,p}\ge 0,
\qquad \forall i,\ p=1,\dots,9
\tag{Rec 3}
\]
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\gamma^{\text{up}})R^{\text{up}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\tag{Rec 4}
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\gamma^{\text{dn}})R^{\text{dn}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\tag{Rec 4}
\]
\[
Q^E_{i,t}\ge \bigl(r^{\text{en,min}}_f\overline Q^E_i-m^{\text{en}}_f\bigr)-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\tag{Rec 5}
\]

with scenario probabilities:
\[
\pi_\omega\ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1
\tag{Rec 1}
\]

---

If you want, I can next rewrite this into a **clean “paper-ready” formulation section** with renumbered constraints and a compact academic style.
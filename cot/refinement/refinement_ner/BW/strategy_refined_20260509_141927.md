# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic** obtained by applying the recommendation report **exactly and minimally**.  
I keep all original logic **unchanged unless a recommendation explicitly requires modification**.

---

# 1. Refinement overview and traceability

The following changes are introduced:

1. **[Rec 1]** Replace deterministic single-path energy-price treatment with a **scenario-based expected energy revenue** formulation, with an optional downside-risk penalty.
2. **[Rec 2]** Replace hard deterministic energy-band clearing against one point forecast with **probabilistic clearing** using continuous acceptance variables bounded by exogenous acceptance probabilities.
3. **[Rec 3]** Replace hard full-stack load-up price monotonicity with **soft monotonicity** using slack penalties.
4. **[Rec 4]** Add internal scheduling margins to ramp-up and ramp-down constraints.
5. **[Rec 5]** Recalibrate FCAS enablement lower bounds using service-specific effective lower bounds with offsets.

Everything not covered by these five recommendations is **unchanged**.

---

# 2. Updated notation and definitions

## 2.1 Sets and indices

All original sets remain **unchanged**, and one new set is added.

- **Unchanged**
  - Units: \(\mathcal I=\{1,2,3,4\}\)
  - Trading intervals: \(\mathcal T=\{1,\dots,48\}\)
  - Energy bid bands: \(\mathcal P=\{1,\dots,10\}\)
  - FCAS bid bands: \(\mathcal Q=\{1,\dots,10\}\)
  - FCAS services: \(\mathcal F\)
  - Raise/lower subsets: \(\mathcal F^{\text{raise}}, \mathcal F^{\text{lower}}\)

- **New [Rec 1]**
  - \(\Omega=\{1,\dots,S\}\): set of energy-price scenarios

---

## 2.2 Decision variables

## 2.2.1 Energy bidding variables

These variables remain **unchanged**:

- \(p^{\text{load}}_{i,p}\): load-up band price
- \(p^{\text{off}}_{i,p}\): load-down band price
- \(q^{\text{load}}_{i,t,p}\): load-up band quantity
- \(q^{\text{off}}_{i,t,p}\): load-down band quantity
- \(\delta^{\text{load}}_{i,p}\), \(\delta^{\text{off}}_{i,p}\): load-up/load-down band activation binaries
- \(Q^{\text{self}}_{i,t}\): self-dispatch level

## 2.2.2 Energy clearing variables

- **Modified [Rec 2]**
  - \(\alpha^{\text{load}}_{i,t,p}\in[0,1]\): continuous effective acceptance level of load-up band \(p\) of unit \(i\) at time \(t\)

- **Unchanged**
  - \(\alpha^{\text{off}}_{i,t,p}\in\{0,1\}\): load-down clearing binary remains unchanged because no recommendation asked to modify it
  - \(\alpha^{\text{AS}}_{i,t,q,f}\in\{0,1\}\): FCAS clearing binary remains unchanged

## 2.2.3 Unit commitment variables

All remain **unchanged**:

- \(u_{i,t}\), \(v_{i,t}\), \(w_{i,t}\)

## 2.2.4 FCAS variables

All remain **unchanged**:

- \(p^{\text{AS}}_{i,q,f}\)
- \(q^{\text{AS}}_{i,t,q,f}\)

## 2.2.5 New auxiliary variables

- **New [Rec 3]**
  - \(\xi_{i,p}\ge 0\): slack variable for soft load-up monotonicity between bands \(p\) and \(p+1\)

- **New optional risk variables [Rec 1]**
  - If downside risk is activated, define scenario profit shortfall variables \(d_\omega\ge 0\), \(\forall \omega\in\Omega\), or an equivalent downside-risk measure.
  
To keep the formulation executable and aligned with the recommendation, I define a generic downside penalty term. If risk aversion is not activated, set \(\lambda_{\text{risk}}=0\).

---

## 2.3 Intermediate variables

All original intermediate variables remain **unchanged**:

\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P}q^{\text{load}}_{i,t,p},\qquad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P}q^{\text{off}}_{i,t,p},
\]
\[
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},
\qquad
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q}q^{\text{AS}}_{i,t,q,f}.
\]

- **New [Rec 5]**
  - \(Q^{\text{en,min,eff}}_{i,f}\): effective FCAS enablement lower bound for unit \(i\), service \(f\)

defined by
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m_{i,f}.
\]

---

## 2.4 Parameters

## 2.4.1 Energy-price forecast inputs

- **Modified [Rec 1]**
  - Replace point forecast \(\hat P^E_t\) in the objective by:
    - \(P^{E,\omega}_t\): energy price in scenario \(\omega\) at interval \(t\)
    - \(\pi_\omega\): probability weight of scenario \(\omega\), satisfying
      \[
      \pi_\omega\ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1
      \]

- **Unchanged**
  - \(\hat P^{\text{AS}}_{f,t}\): FCAS price point forecast remains unchanged

## 2.4.2 New clearing input

- **New [Rec 2]**
  - \(\bar a_{i,t,p}\in[0,1]\): exogenous upper bound on expected acceptance/clearing probability for load-up band \(p\) of unit \(i\) at interval \(t\)

This is the optimization input derived from historical residual distributions or historical clearing behavior.

## 2.4.3 New soft-monotonicity and risk parameters

- **New [Rec 3]**
  - \(\rho^{\text{mono}}>0\): penalty coefficient for monotonicity slack

- **New [Rec 1]**
  - \(\lambda_{\text{risk}}\ge 0\): weight on downside-risk penalty

## 2.4.4 Ramp scheduling margins

- **New [Rec 4]**
  - \(\gamma_i^{\text{up}}\in[0,1)\): internal ramp-up margin
  - \(\gamma_i^{\text{dn}}\in[0,1)\): internal ramp-down margin

Recommended initial values from the report:
\[
\gamma_i^{\text{up}}=0.10,\qquad \gamma_i^{\text{dn}}=0.05
\]
for all units unless unit-specific tuning is later applied.

## 2.4.5 FCAS enablement lower-bound calibration

- **New [Rec 5]**
  - \(m_{i,f}\ge 0\): service-specific FCAS enablement lower-bound offset

Equivalently, if portfolio-wide defaults are used first, \(m_{i,f}=m_f\).

All other physical, cost, commitment, and market parameters remain **unchanged** unless explicitly modified above.

---

# 3. Updated objective function

## 3.1 Refined objective

### Before
The original objective maximized deterministic profit using one energy-price forecast path \(\hat P^E_t\).

### After
**[Rec 1]** The energy revenue term is replaced by **scenario-weighted expected energy revenue**, and  
**[Rec 3]** a soft-monotonicity penalty is added.  
An optional downside-risk penalty is included exactly as recommended.

The refined objective is:

\[
\max \ \Pi^{\text{ref}}
=
\underbrace{
\sum_{\omega\in\Omega}\pi_\omega
\left[
\Delta t \sum_{i\in\mathcal I}\sum_{t\in\mathcal T}
P^{E,\omega}_t \, LF_i \, Q^E_{i,t}
\right]
}_{\text{[Rec 1] Expected energy revenue}}
\]
\[
+\underbrace{
\Delta t\sum_{i\in\mathcal I}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}
\hat P^{\text{AS}}_{f,t}\,Q^{\text{AS}}_{i,t,f}
}_{\text{unchanged FCAS revenue}}
-\underbrace{
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C^{\text{var,PWL}}_{i,t}
}_{\text{unchanged variable cost}}
-\underbrace{
\sum_{i\in\mathcal I}\sum_{t\in\mathcal T} C_i^{\text{SU}} v_{i,t}
}_{\text{unchanged startup cost}}
\]
\[
-\underbrace{
\rho^{\text{mono}}\sum_{i\in\mathcal I}\sum_{p=1}^{9}\xi_{i,p}
}_{\text{[Rec 3] monotonicity-slack penalty}}
-\underbrace{
\lambda_{\text{risk}}\cdot \text{DownsidePenalty}
}_{\text{[Rec 1] optional downside-risk control}}.
\]

### Downside penalty definition
To keep the formulation complete, define a generic scenario downside penalty. One valid implementation consistent with the recommendation is a worst-case regret or CVaR-style term. A simple executable downside specification is:

\[
\text{DownsidePenalty}=\sum_{\omega\in\Omega}\pi_\omega d_\omega
\]

with
\[
d_\omega \ge \Pi^{\text{target}}-\Pi^\omega,\qquad d_\omega\ge 0,
\]

where \(\Pi^\omega\) is scenario-\(\omega\) operating profit and \(\Pi^{\text{target}}\) is a chosen benchmark.  
If no downside-risk layer is used initially, set
\[
\lambda_{\text{risk}}=0,
\]
so the objective reduces to expected-profit maximization.

### Causal logic
- **Why modified:** the report states the single energy forecast is invalid and causes unstable arbitrage decisions.
- **What changed:** one-path energy revenue is replaced by scenario-weighted expected revenue.
- **Expected effect:** less sensitivity to one erroneous price path; reduced instability in energy-linked dispatch and bidding.

---

# 4. Updated constraint set

Below I restate the full constraint logic, marking what changes and what remains unchanged.

---

## 4.1 Energy bidding structure constraints

## (C1) Price band mutual exclusivity — **unchanged**
\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,
\qquad \forall i\in\mathcal I,\ p\in\mathcal P
\]

## (C2) Shared 10-band limit — **unchanged**
\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}+\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}\le 10,
\qquad \forall i\in\mathcal I
\]

## (C3a) Inactive band quantity forced to zero — **unchanged**
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\delta^{\text{load}}_{i,p},
\qquad \forall i,t,p
\]
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i\delta^{\text{off}}_{i,p},
\qquad \forall i,t,p
\]

## (C3b-load) Load-up quantity linked to effective acceptance — **modified [Rec 2]**

### Before
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \alpha^{\text{load}}_{i,t,p},
\qquad \alpha^{\text{load}}_{i,t,p}\in\{0,1\}
\]

### After
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \alpha^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\]
with
\[
0\le \alpha^{\text{load}}_{i,t,p}\le 1.
\]

This preserves the same quantity-acceptance linkage but removes the hard binary jump.

## (C3b-off) Load-down quantity forced to zero if uncleared — **unchanged**
\[
q^{\text{off}}_{i,t,p}\le \overline Q^E_i \alpha^{\text{off}}_{i,t,p},
\qquad \forall i,t,p
\]

## (C3c-load) Load-up clearing condition — **replaced [Rec 2]**

### Before
\[
p^{\text{load}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{load}}_{i,t,p}),
\qquad \forall i,t,p
\]

### After
\[
\alpha^{\text{load}}_{i,t,p}\le \bar a_{i,t,p},
\qquad \forall i,t,p
\]

This is the key structural replacement required by **Rec 2**: remove hard deterministic point-forecast threshold clearing and use exogenous acceptance probability bounds instead.

### Optional implementation rule from recommendation
If desired operationally, one may further impose:
\[
q^{\text{load}}_{i,t,p}=0 \quad \text{whenever } \bar a_{i,t,p}<0.10,
\]
but this is optional; therefore it is not imposed as mandatory core logic.

## (C3d) Load-down price clearing condition — **unchanged**
\[
p^{\text{off}}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{\text{off}}_{i,t,p}),
\qquad \forall i,t,p
\]

Reason: the recommendation only targeted the hard deterministic threshold mechanism for **load-up** acceptance through the cited C3c / accept\_load logic. No explicit recommendation required revising load-down clearing, so it remains unchanged.

---

## (C4) Self-dispatch level and unit commitment — **unchanged**
\[
\underline Q^E_i u_{i,t}\le Q^{\text{self}}_{i,t}\le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

## (C5) Intermediate variable definitions — **unchanged**
\[
Q^{\text{load}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load}}_{i,t,p},
\quad
Q^{\text{off}}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off}}_{i,t,p},
\quad
Q^E_{i,t}=Q^{\text{load}}_{i,t}+Q^{\text{off}}_{i,t},
\qquad \forall i,t
\]
\[
Q^{\text{AS}}_{i,t,f}=\sum_{q\in\mathcal Q}q^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,f
\]

## (C5e) Uncleared FCAS band quantity forced to zero — **unchanged**
\[
q^{\text{AS}}_{i,t,q,f}\le \overline Q^E_i \alpha^{\text{AS}}_{i,t,q,f},
\qquad \forall i,t,q,f
\]

## (C5f) FCAS price clearing condition — **unchanged**
\[
p^{\text{AS}}_{i,q,f}\le \hat P^{\text{AS}}_{f,t}+M(1-\alpha^{\text{AS}}_{i,t,q,f}),
\qquad \forall i,t,q,f
\]

---

## (C6) Dispatched output physical bounds — **unchanged**
\[
\underline Q^E_i u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

## (C7) Load-up quantity upper bound — **unchanged**
\[
Q^{\text{load}}_{i,t}\le \overline Q^E_i-Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

## (C8) Load-down quantity equals SDL — **unchanged**
\[
Q^{\text{off}}_{i,t}=Q^{\text{self}}_{i,t},
\qquad \forall i,t
\]

---

## (C11) Load-up price monotonicity — **modified [Rec 3]**

### Before
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

### After: soft monotonicity
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
\xi_{i,p}\ge 0,
\qquad \forall i,\ p=1,\dots,9
\]

The activation-linked upper bound remains **unchanged**:
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}} LF_i \delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

### Causal logic
- **Why modified:** hard monotonicity propagates a pricing error in one band through the whole stack.
- **What changed:** limited local violations are allowed via slack \(\xi_{i,p}\), but penalized in the objective.
- **Expected effect:** more local adjustment of bid-stack prices; less cascade into neighboring bands.

---

## (C12) Load-down price monotonicity and range — **unchanged**
\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}} LF_i \le p^{\text{off}}_{i,p}\le -10^{-6},
\qquad \forall i,p
\]

## (C13) Load-up price floor — **unchanged**
\[
c^{\text{MC}}_{i,\min}
=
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

## (C15) Ramp-up constraint — **modified [Rec 4]**

### Before
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{\text{up}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

### After
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\gamma_i^{\text{up}})R^{\text{up}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

## (C16) Ramp-down constraint — **modified [Rec 4]**

### Before
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R^{\text{dn}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

### After
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\gamma_i^{\text{dn}})R^{\text{dn}}_i\cdot 30,
\qquad \forall i,\ t\ge 2
\]

### Causal logic
- **Why modified:** scheduling against full physical ramp leaves no internal buffer for forecast recovery.
- **What changed:** the planning model uses only a fraction of the physical ramp.
- **Expected effect:** lower probability of binding too early on upward movements; more operational flexibility when realized prices differ from forecast/scenario center.

---

## 4.3 Unit commitment constraints

All unit commitment constraints remain **unchanged**.

## (C26a) Startup/shutdown logic — **unchanged**
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},
\qquad \forall i,t
\]

## (C26b) Startup/shutdown mutual exclusivity — **unchanged**
\[
v_{i,t}+w_{i,t}\le 1,
\qquad \forall i,t
\]

## (C27) Minimum up time — **unchanged**
\[
\sum_{s=\max(1,t-MUT_i+1)}^{t} v_{i,s}\le u_{i,t},
\qquad \forall i,t
\]

## (C28) Minimum down time — **unchanged**
\[
\sum_{s=\max(1,t-MDT_i+1)}^{t} w_{i,s}\le 1-u_{i,t},
\qquad \forall i,t
\]

---

## 4.4 FCAS technical feasibility constraints

## (C19) FCAS enablement price monotonicity — **unchanged**
\[
p^{\text{AS}}_{i,q+1,f}\ge p^{\text{AS}}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f\in\mathcal F
\]

## (C21) FCAS response capability upper bound — **unchanged**
\[
Q^{\text{AS}}_{i,t,f}\le \overline R_{i,f}u_{i,t},
\qquad \forall i,t,f
\]

## (C22a) FCAS enablement lower bound — **modified [Rec 5]**

### Before
\[
Q^E_{i,t}\ge Q^{\text{en,min}}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

### After
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m_{i,f},
\qquad \forall i,f
\]
\[
Q^E_{i,t}\ge Q^{\text{en,min,eff}}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

where \(Q^{\text{en,min}}_{i,f}\) is now calibrated by service, and \(m_{i,f}\) is the service-specific offset.

## (C22b) FCAS enablement upper bound — **unchanged**
\[
Q^E_{i,t}\le Q^{\text{en,max}}_{i,f}+M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

## (C22c) FCAS provision linked to enablement binary — **unchanged**
\[
Q^{\text{AS}}_{i,t,f}\le M z_{i,t,f},
\qquad \forall i,t,f
\]

### Causal logic
- **Why modified:** one common lower-bound calibration is too rigid and becomes falsely binding when energy schedules move.
- **What changed:** lower bounds become service-specific and are reduced by a safety offset where sensitivity was concentrated.
- **Expected effect:** fewer false FCAS-energy corner solutions and lower sensitivity of \(z_{i,t,f}\) and \(Q^{\text{AS}}_{i,t,f}\) to energy schedule shifts.

---

## (C23) Response-time-implied ramp capability constraints — **unchanged**
\[
Q^{\text{AS}}_{i,t,f}\le R_i^{\text{up}}\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}}
\]
\[
Q^{\text{AS}}_{i,t,f}\le R_i^{\text{dn}}\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}}
\]

---

## 4.5 Co-optimisation capacity sharing constraints

These remain **unchanged**.

## (C24) Raise FCAS headroom constraint — **unchanged**
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{\text{raise}}}Q^{\text{AS}}_{i,t,f}
\le \overline Q^E_i u_{i,t},
\qquad \forall i,t
\]

## (C25) Lower FCAS footroom constraint — **unchanged**
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{\text{lower}}}Q^{\text{AS}}_{i,t,f}
\ge \underline Q^E_i u_{i,t},
\qquad \forall i,t
\]

---

# 5. Complete refined strategy logic in decision-flow form

This section states the strategy as an executable decision process across all intervals and scenarios.

## Step 1: Inputs

For each trading day, the optimizer receives:

- unit physical and cost parameters — **unchanged**
- FCAS forecast \(\hat P^{\text{AS}}_{f,t}\) — **unchanged**
- energy-price scenarios \(\{P_t^{E,\omega}\}_{\omega\in\Omega,t\in\mathcal T}\) and scenario probabilities \(\pi_\omega\) — **[Rec 1]**
- load-up band acceptance-probability limits \(\bar a_{i,t,p}\) — **[Rec 2]**
- soft-monotonicity penalty \(\rho^{\text{mono}}\) — **[Rec 3]**
- ramp margins \(\gamma_i^{\text{up}},\gamma_i^{\text{dn}}\) — **[Rec 4]**
- service-specific FCAS lower-bound calibration \(Q^{\text{en,min}}_{i,f}\) and offsets \(m_{i,f}\) — **[Rec 5]**

## Step 2: Decision variables chosen jointly across the day

For all units \(i\), intervals \(t\), energy bands \(p\), FCAS services \(f\), and FCAS bands \(q\), the model chooses:

- energy bid prices and quantities
- self-dispatch level
- FCAS quantities and prices
- unit commitment states
- load-up effective acceptance levels \(\alpha^{\text{load}}_{i,t,p}\in[0,1]\)
- monotonicity slacks \(\xi_{i,p}\ge 0\)

## Step 3: Energy positioning logic

- The model no longer optimizes against one deterministic energy-price path.
- Instead, it chooses one schedule \(Q^E_{i,t}\) that maximizes expected energy revenue across all price scenarios \(\omega\in\Omega\), net of costs and penalties. **[Rec 1]**

## Step 4: Clearing logic

- Load-up band quantities are no longer triggered by hard threshold comparison to a single \(\hat P_t^E\).
- Instead, each load-up quantity is capped by a continuous acceptance level \(\alpha^{\text{load}}_{i,t,p}\), and that level is capped by exogenous acceptance probability \(\bar a_{i,t,p}\). **[Rec 2]**

Thus, for each \(i,t,p\):
\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i \alpha^{\text{load}}_{i,t,p}\le \overline Q^E_i \bar a_{i,t,p}.
\]

## Step 5: Bid-stack shape logic

- Load-up prices remain generally increasing across bands, but now only up to a penalized slack:
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi_{i,p}.
\]
This means local non-monotonicity is allowed if economically justified, but discouraged by the penalty \(\rho^{\text{mono}}\sum\xi_{i,p}\). **[Rec 3]**

## Step 6: Physical scheduling logic

- Dispatch remains subject to capacity, unit commitment, minimum generation, and co-optimised FCAS constraints — **unchanged**
- Ramp transitions now reserve internal headroom:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\gamma_i^{\text{up}})R_i^{\text{up}}30,
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\gamma_i^{\text{dn}})R_i^{\text{dn}}30.
\]
**[Rec 4]**

## Step 7: FCAS feasibility logic

- FCAS lower enablement thresholds are no longer a blunt common lower bound.
- For each service:
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m_{i,f},
\]
and FCAS is feasible only if:
\[
Q^E_{i,t}\ge Q^{\text{en,min,eff}}_{i,f}-M(1-z_{i,t,f}).
\]
**[Rec 5]**

---

# 6. Comparative explanation: before vs after

## 6.1 Energy-price treatment

### Before
- One deterministic forecast \(\hat P_t^E\) drove both objective revenue and effective dispatch incentives.

### After
- **[Rec 1]** The model uses scenario-based expected energy revenue:
\[
\sum_{\omega}\pi_\omega \Delta t\sum_{i,t}P_t^{E,\omega}LF_iQ^E_{i,t}.
\]

### Why
The recommendation report identified the point forecast as invalid and heavily biased/heavy-tailed.

### Expected effect
Reduced overreaction to one wrong forecast path; improved robustness of day-ahead energy positioning.

---

## 6.2 Clearing mechanism

### Before
- Load-up acceptance was binary and triggered by a hard threshold:
\[
p^{\text{load}}_{i,p}\le \hat P_t^E LF_i + M(1-\alpha^{\text{load}}_{i,t,p}).
\]

### After
- **[Rec 2]** Load-up acceptance becomes continuous and probability-bounded:
\[
0\le \alpha^{\text{load}}_{i,t,p}\le \bar a_{i,t,p},
\qquad
q^{\text{load}}_{i,t,p}\le \overline Q_i^E\alpha^{\text{load}}_{i,t,p}.
\]

### Why
The report showed small forecast errors near bid thresholds caused 0/1 flips and discontinuous dispatch changes.

### Expected effect
Smoother acceptance behavior, lower jump risk in \(Q^{\text{load}}\), \(Q^{\text{self}}\), and \(Q^E\).

---

## 6.3 Load-up monotonicity

### Before
- All load-up prices were tied by a hard increasing chain.

### After
- **[Rec 3]** Monotonicity is softened:
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi_{i,p},\quad \xi_{i,p}\ge 0,
\]
with penalty
\[
\rho^{\text{mono}}\sum_{i,p}\xi_{i,p}.
\]

### Why
The report found that one mispriced band propagated to neighboring bands and created large stack-wide distortions.

### Expected effect
More local band adjustments; lower cross-band error propagation.

---

## 6.4 Ramp scheduling

### Before
- Scheduling used 100% of physical ramp capability.

### After
- **[Rec 4]** Scheduling uses reduced effective ramps:
\[
(1-\գամma_i^{\text{up}})R_i^{\text{up}}30,\qquad
(1-\gamma_i^{\text{dn}})R_i^{\text{dn}}30.
\]

### Why
The report showed the model became trapped against C15 when later intervals turned out more profitable than forecast.

### Expected effect
Operational buffer for forecast recovery; fewer early ramp bottlenecks.

---

## 6.5 FCAS enablement lower bounds

### Before
- Common lower-bound calibration created excessive binding under shifting energy schedules.

### After
- **[Rec 5]** Service-specific effective lower bounds are used:
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m_{i,f}.
\]

### Why
The report showed concentrated sensitivity in C22a for specific services and intervals.

### Expected effect
Lower false FCAS-energy conflicts and fewer spurious corner solutions.

---

# 7. Complete refined optimization model

For clarity, the complete refined model is:

## Objective
\[
\max \ \Pi^{\text{ref}}
=
\sum_{\omega\in\Omega}\pi_\omega
\left[
\Delta t \sum_{i,t} P_t^{E,\omega}LF_iQ^E_{i,t}
\right]
+
\Delta t\sum_{i,t,f}\hat P^{\text{AS}}_{f,t}Q^{\text{AS}}_{i,t,f}
-\sum_{i,t}C^{\text{var,PWL}}_{i,t}
-\sum_{i,t}C_i^{\text{SU}}v_{i,t}
-\rho^{\text{mono}}\sum_{i,p}\xi_{i,p}
-\lambda_{\text{risk}}\cdot \text{DownsidePenalty}.
\]

## Subject to
- (C1), (C2), (C3a), (C3b-off), (C4), (C5), (C5e), (C5f), (C6), (C7), (C8), (C12), (C13), (C26a), (C26b), (C27), (C28), (C19), (C21), (C22b), (C22c), (C23), (C24), (C25): **unchanged**
- (C3b-load), (C3c-load): **modified by [Rec 2]**
- (C11): **modified by [Rec 3]**
- (C15), (C16): **modified by [Rec 4]**
- (C22a): **modified by [Rec 5]**
- objective energy term and optional downside penalty: **modified by [Rec 1]**

with the new/modified constraints explicitly:

\[
q^{\text{load}}_{i,t,p}\le \overline Q^E_i\alpha^{\text{load}}_{i,t,p},
\qquad \forall i,t,p
\]
\[
0\le \alpha^{\text{load}}_{i,t,p}\le \bar a_{i,t,p},
\qquad \forall i,t,p
\]
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p}-\xi_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
\xi_{i,p}\ge 0,
\qquad \forall i,\ p=1,\dots,9
\]
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\gamma_i^{\text{up}})R_i^{\text{up}}30,
\qquad \forall i,\ t\ge 2
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\gamma_i^{\text{dn}})R_i^{\text{dn}}30,
\qquad \forall i,\ t\ge 2
\]
\[
Q^{\text{en,min,eff}}_{i,f}=Q^{\text{en,min}}_{i,f}-m_{i,f},
\qquad \forall i,f
\]
\[
Q^E_{i,t}\ge Q^{\text{en,min,eff}}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f.
\]

---

# 8. Recommended initial calibration values from the report

Using only values explicitly recommended:

- **[Rec 1]**
  - \(S=5\) scenarios
  - scenarios based on rolling residuals at P10/P30/P50/P70/P90
  - \(\lambda_{\text{risk}}=0.15\) initially, or \(0\) if downside risk is deferred

- **[Rec 2]**
  - \(\bar a_{i,t,p}\) estimated from rolling 60-day empirical residual CDF

- **[Rec 3]**
  - \(\rho^{\text{mono}}=10\) initially

- **[Rec 4]**
  - \(\gamma_i^{\text{up}}=0.10\)
  - \(\gamma_i^{\text{dn}}=0.05\)

- **[Rec 5]**
  - service-specific \(Q^{\text{en,min}}_{i,f}\) calibration
  - offsets \(m_f\) initially around \(15\)–\(20\) MW for services where sensitivity is concentrated

---

# 9. Final traceability table

| Change | Recommendation ID | What changed | Unchanged parts |
|---|---|---|---|
| Scenario-based expected energy revenue; optional downside risk | **Rec 1** | Replaced deterministic energy revenue term based on \(\hat P_t^E\) with scenario-weighted expected revenue | FCAS revenue, variable cost, startup cost structure unchanged |
| Probabilistic load-up clearing | **Rec 2** | Replaced hard point-forecast threshold clearing for load-up bands with continuous acceptance bounded by exogenous acceptance probability | Load-down and FCAS clearing logic unchanged unless explicitly noted |
| Soft load-up monotonicity | **Rec 3** | Replaced hard C11 with slack-based monotonicity and penalty | Load-down monotonicity unchanged |
| Ramp scheduling margin | **Rec 4** | Tightened effective ramp limits by margin factors | Ramp-constraint structure otherwise unchanged |
| Service-specific FCAS lower-bound recalibration | **Rec 5** | Replaced blunt C22a lower bound with effective lower bound \(Q^{\text{en,min}}-m\) | C22b/C22c and rest of FCAS structure unchanged |

If you want, I can next rewrite this into a **clean “final model specification” format** with sections exactly matching:
1. Sets  
2. Parameters  
3. Variables  
4. Objective  
5. Constraints  
for direct inclusion in your strategy document.
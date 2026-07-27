# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic** obtained by applying the recommendation report **exactly and minimally**.  
I keep the model in the same **point-forecast input form** as the original strategy, because the original strategy uses point forecasts \(\hat P_t^E\) and \(\hat P^{AS}_{f,t}\), and the recommendations instruct us to improve robustness **on that basis**, not to switch to probabilistic forecasting.

---

# 1. Refinement summary by recommendation ID

## Change set applied
- **[Rec 1]** Remove deterministic energy-arbitrage dependence on raw \(\hat P_t^E\) from the objective and switch to a robust/rule-based energy scheduling logic with a deviation penalty around a base output profile.
- **[Rec 2]** Replace optimised energy load-up band prices with a fixed marginal-cost-plus monotone ladder.
- **[Rec 3]** Add explicit ramp safety margins to \(C15/C16\).
- **[Rec 4]** Replace binary FCAS enablement gating \(C22\) with soft enablement slack variables plus direct reserve headroom/footroom coupling.
- **[Rec 5]** Apply bias correction and haircut to the energy-price forecast before it is used in any remaining price-linked energy clearing logic.

## Unchanged components
The following parts remain **unchanged** because the recommendations do not request structural changes to them:
- Sets \(\mathcal I,\mathcal T,\mathcal P,\mathcal Q,\mathcal F\) and FCAS service taxonomy
- Unit commitment variables \(u_{i,t},v_{i,t},w_{i,t}\)
- FCAS bid prices \(p^{AS}_{i,q,f}\) and FCAS bid quantities \(q^{AS}_{i,t,q,f}\)
- Load-down price variables \(p^{off}_{i,p}\), load-up/load-down activation binaries \(\delta^{load}_{i,p},\delta^{off}_{i,p}\), and price-clearing binaries \(\alpha\), except where their use is indirectly affected by the revised forecast preprocessing
- Physical output bounds, minimum up/down constraints, FCAS response-time constraints \(C23\), and co-optimisation capacity sharing constraints \(C24/C25\), except where they interact with the new soft FCAS enablement formulation
- PWL variable cost approximation structure

---

# 2. Updated notation and definitions

## 2.1 Sets and indices
All sets and indices are **unchanged**.

---

## 2.2 Decision variables

## 2.2.1 Energy bidding and dispatch variables
These variables are retained, but their role changes where noted.

- \(p^{load}_{i,p}\): load-up band price for unit \(i\), band \(p\)  
  **Changed role under [Rec 2]:** no longer freely optimised; fixed by equality to a cost-based monotone ladder.

- \(p^{off}_{i,p}\): load-down band price  
  **Unchanged**

- \(q^{load}_{i,t,p}, q^{off}_{i,t,p}\): energy bid quantities  
  **Unchanged**

- \(\delta^{load}_{i,p}, \delta^{off}_{i,p}\): energy band activation binaries  
  **Unchanged**

- \(Q^{self}_{i,t}\): self-dispatch level  
  **Unchanged**

- \(\alpha^{load}_{i,t,p}, \alpha^{off}_{i,t,p}\): price-clearing binaries  
  **Unchanged in form**, but any remaining use of energy forecast in clearing now uses the debiased/haircut forecast \(\tilde P_t^E\) under [Rec 5].

---

## 2.2.2 FCAS variables

- \(p^{AS}_{i,q,f}\), \(q^{AS}_{i,t,q,f}\), \(\alpha^{AS}_{i,t,q,f}\)  
  **Unchanged**

- \(Q^{AS}_{i,t,f}\)  
  **Unchanged**

- \(z_{i,t,f}\)  
  **Changed under [Rec 4]: removed from the production FCAS enablement logic**.  
  It is no longer part of the executable refined strategy.

---

## 2.2.3 Unit commitment variables
- \(u_{i,t},v_{i,t},w_{i,t}\)  
  **Unchanged**

---

## 2.2.4 New decision variables introduced

### [Rec 1] Energy deviation absolute-value linearisation
To penalise deviation from a conservative base output profile:
- \(d^E_{i,t} \ge 0\): absolute deviation of dispatched energy from the base profile at unit \(i\), interval \(t\), in MW.

### [Rec 4] Soft FCAS enablement slacks
To replace binary FCAS eligibility with smooth penalised feasibility:
- \(s^{lo}_{i,t,f} \ge 0\): lower enablement slack for unit \(i\), interval \(t\), service \(f\), in MW.
- \(s^{hi}_{i,t,f} \ge 0\): upper enablement slack for unit \(i\), interval \(t\), service \(f\), in MW.

These slacks measure how far \(Q^E_{i,t}\) is below the lower enablement limit or above the upper enablement limit when FCAS is enabled.

---

## 2.3 Intermediate variables

The following remain **unchanged**:
\[
Q^{load}_{i,t}=\sum_{p\in\mathcal P} q^{load}_{i,t,p},\qquad
Q^{off}_{i,t}=\sum_{p\in\mathcal P} q^{off}_{i,t,p},\qquad
Q^E_{i,t}=Q^{load}_{i,t}+Q^{off}_{i,t}
\]
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}
\]

The original binary auxiliary \(z_{i,t,f}\) is **removed** from the refined production logic under [Rec 4].

---

## 2.4 Parameters

## 2.4.1 Original parameters retained
All original unit physical parameters, startup costs, market price limits, FCAS technical parameters, and PWL parameters are **unchanged**, except that raw \(\hat P_t^E\) is no longer used directly in production logic.

---

## 2.4.2 New and updated parameters

### [Rec 5] Debiased and haircut-adjusted energy price forecast
Define:
- \(\hat P^{E,\text{raw}}_t\): raw point forecast of energy price at interval \(t\)
- \(b^E \ge 0\): bias correction parameter, recommended \(b^E=90\) USD/MWh
- \(\gamma^E \ge 0\): risk haircut factor, recommended \(\gamma^E=0.25\)
- \(e^E \ge 0\): error proxy, recommended \(e^E=143\) USD/MWh

Then define the adjusted forecast:
\[
\tilde P^E_t = \hat P^{E,\text{raw}}_t - b^E - \gamma^E e^E
\]
This replaces direct use of raw \(\hat P_t^E\) in all remaining price-linked energy clearing logic.

### [Rec 1] Base energy profile and deviation penalty
- \(Q^{base}_{i,t}\): exogenous conservative base energy output profile for unit \(i\), interval \(t\), in MW
- \(\lambda^{E}_{rob} \ge 0\): penalty coefficient on deviation from \(Q^{base}_{i,t}\), recommended range \(10\)–\(20\) USD/MWh

### [Rec 2] Fixed marginal-cost-plus energy ladder
- \(\bar q_{i,p}\): reference output level associated with energy band \(p\) for unit \(i\), used to evaluate marginal cost in the fixed ladder
- \(m_p\): fixed nondecreasing premium vector by band \(p\)

Recommended premium vector:
\[
(m_1,\dots,m_{10})=(0,5,10,20,35,50,75,100,150,250)
\quad \text{USD/MWh}
\]

### [Rec 3] Ramp safety margins
- \(\rho^{up}\in[0,1)\): ramp-up safety margin, recommended \(\rho^{up}=0.15\)
- \(\rho^{dn}\in[0,1)\): ramp-down safety margin, recommended \(\rho^{dn}=0.10\)

### [Rec 4] Soft FCAS enablement penalty
- \(\lambda^{en}\ge 0\): penalty coefficient on FCAS enablement slack, recommended \(\lambda^{en}=500\) USD/MW-interval

---

# 3. Refined objective function

## 3.1 Original objective
Originally:
\[
\max \Pi =
\Delta t \sum_{i,t}\hat P^E_t LF_i Q^E_{i,t}
+
\Delta t \sum_{i,t,f}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{i,t}C^{var,PWL}_{i,t}
-\sum_{i,t}C^{SU}_iv_{i,t}
\]

## 3.2 Refined objective
### [Rec 1]
The deterministic energy-arbitrage term based on raw \(\hat P^E_t\) is removed and replaced by a robustness penalty around a base output profile:
\[
\max \Pi'=
\sum_{i\in\mathcal I}\Bigg[
\underbrace{\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}}_{\text{FCAS revenue, unchanged}}
-\underbrace{\sum_{t\in\mathcal T}C^{var,PWL}_{i,t}}_{\text{variable cost, unchanged}}
-\underbrace{\sum_{t\in\mathcal T}C^{SU}_iv_{i,t}}_{\text{startup cost, unchanged}}
-\underbrace{\lambda^E_{rob}\Delta t\sum_{t\in\mathcal T} d^E_{i,t}}_{\text{energy deviation penalty, new [Rec 1]}}
-\underbrace{\lambda^{en}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\left(s^{lo}_{i,t,f}+s^{hi}_{i,t,f}\right)}_{\text{soft FCAS enablement penalty, new [Rec 4]}}
\Bigg]
\]

## 3.3 Why this change is made
- **Source:** [Rec 1]
- **Why:** The report states that deterministic use of raw \(\hat P_t^E\) in the objective is structurally invalid because forecast quality is unusable.
- **What changes:** The spot revenue term is removed from the optimisation objective.
- **Expected effect:** The model stops chasing unreliable energy arbitrage and instead prefers a stable dispatch close to a conservative base profile.

Additionally:
- **Source:** [Rec 4]
- **Why:** Binary FCAS enablement caused discontinuous objective and dispatch changes.
- **What changes:** Enablement slacks are penalised smoothly.
- **Expected effect:** FCAS decisions become less brittle at enablement boundaries.

---

# 4. Refined constraints

Below I present the complete executable logic, marking each changed and unchanged part.

---

## 4.1 Energy bidding structure

## (C1) Price band mutual exclusivity
**Unchanged**
\[
\delta^{load}_{i,p}+\delta^{off}_{i,p}\le 1,\qquad \forall i,p
\]

## (C2) Shared 10-band limit
**Unchanged**
\[
\sum_{p\in\mathcal P}\delta^{load}_{i,p}+\sum_{p\in\mathcal P}\delta^{off}_{i,p}\le 10,\qquad \forall i
\]

## (C3a) Inactive band quantity forced to zero
**Unchanged**
\[
q^{load}_{i,t,p}\le \overline Q^E_i\,\delta^{load}_{i,p},\qquad \forall i,t,p
\]
\[
q^{off}_{i,t,p}\le \overline Q^E_i\,\delta^{off}_{i,p},\qquad \forall i,t,p
\]

## (C3b) Uncleared band quantity forced to zero
**Unchanged**
\[
q^{load}_{i,t,p}\le \overline Q^E_i\,\alpha^{load}_{i,t,p},\qquad \forall i,t,p
\]
\[
q^{off}_{i,t,p}\le \overline Q^E_i\,\alpha^{off}_{i,t,p},\qquad \forall i,t,p
\]

## (C3c) Load-up price clearing condition
### [Rec 5]
Original:
\[
p^{load}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{load}_{i,t,p})
\]
Refined:
\[
p^{load}_{i,p}\le \tilde P^E_t LF_i + M(1-\alpha^{load}_{i,t,p}),\qquad \forall i,t,p
\]

## (C3d) Load-down price clearing condition
### [Rec 5]
Original:
\[
p^{off}_{i,p}\le \hat P^E_t LF_i + M(1-\alpha^{off}_{i,t,p})
\]
Refined:
\[
p^{off}_{i,p}\le \tilde P^E_t LF_i + M(1-\alpha^{off}_{i,t,p}),\qquad \forall i,t,p
\]

### Causal explanation for (C3c)-(C3d)
- **Source:** [Rec 5]
- **Why:** Raw \(\hat P_t^E\) is positively biased and heavy-tailed.
- **What changes:** Replace \(\hat P_t^E\) with \(\tilde P_t^E=\hat P^{E,\text{raw}}_t-b^E-\gamma^Ee^E\).
- **Expected effect:** Energy acceptance thresholds become more conservative and less likely to clear on overstated forecast prices.

---

## (C4) Self-dispatch level and unit commitment
**Unchanged**
\[
\underline Q^E_i u_{i,t}\le Q^{self}_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

## (C5) Intermediate-variable definitions
**Unchanged**
\[
Q^{load}_{i,t}=\sum_{p\in\mathcal P}q^{load}_{i,t,p},\quad
Q^{off}_{i,t}=\sum_{p\in\mathcal P}q^{off}_{i,t,p},\quad
Q^E_{i,t}=Q^{load}_{i,t}+Q^{off}_{i,t},\qquad \forall i,t
\]
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q}q^{AS}_{i,t,q,f},\qquad \forall i,t,f
\]

## (C5e) Uncleared FCAS band quantity forced to zero
**Unchanged**
\[
q^{AS}_{i,t,q,f}\le \overline Q^E_i\,\alpha^{AS}_{i,t,q,f},\qquad \forall i,t,q,f
\]

## (C5f) FCAS price clearing condition
**Unchanged**
\[
p^{AS}_{i,q,f}\le \hat P^{AS}_{f,t}+M(1-\alpha^{AS}_{i,t,q,f}),\qquad \forall i,t,q,f
\]

## (C6) Dispatched output physical bounds
**Unchanged**
\[
\underline Q^E_i u_{i,t}\le Q^E_{i,t}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

## (C7) Load-up quantity upper bound
**Unchanged**
\[
Q^{load}_{i,t}\le \overline Q^E_i-Q^{self}_{i,t},\qquad \forall i,t
\]

## (C8) Load-down quantity equals SDL
**Unchanged**
\[
Q^{off}_{i,t}=Q^{self}_{i,t},\qquad \forall i,t
\]

---

## 4.2 Energy band price logic

## (C11) Load-up price monotonicity
### [Rec 2]
Original:
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}
\]
with \(p^{load}_{i,p}\) as free decision variables.

Refined approach: in robust-rule mode, \(p^{load}_{i,p}\) is fixed by equality to a monotone marginal-cost-plus ladder:
\[
p^{load}_{i,p}=\left(c_i^{MC}(\bar q_{i,p})+m_p\right)LF_i,\qquad \forall i,p
\]
where
\[
c_i^{MC}(Q)=\frac{c_i^{fuel}}{LF_i}\left(a_i+2b_iQ+3c_iQ^2\right)+c_i^{VOC}
\]
and \((m_p)\) is a fixed nondecreasing premium vector.

Because \(m_{p+1}\ge m_p\) and \(\bar q_{i,p}\) is chosen as a nondecreasing reference quantity ladder, monotonicity is satisfied **by construction**.

### Comparative statement
- **Before:** \(p^{load}_{i,p}\) was optimised subject to monotonicity inequalities.
- **After:** \(p^{load}_{i,p}\) is no longer a free response lever; it is fixed exogenously to a stable cost-based monotone ladder.

### Causal explanation
- **Source:** [Rec 2]
- **Why:** The optimiser was using band prices to overfit noisy \(\hat P^E_t\), making \(C11\) repeatedly sensitive.
- **What changes:** Replace optimised load-up prices with fixed equality constraints.
- **Expected effect:** Reduce bid-stack instability and remove \(C11\) as a frequent sensitivity amplifier.

---

## (C12) Load-down price monotonicity and range
**Unchanged**
\[
p^{off}_{i,p+1}\ge p^{off}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{MFP}LF_i\le p^{off}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

## (C13) Load-up price floor
### [Rec 2]
The original lower bound is no longer the operative mechanism for load-up pricing in robust mode, because prices are fixed exactly by the ladder.  
However, to preserve minimal modification and consistency, the refined fixed ladder must satisfy:
\[
p^{load}_{i,p}=\left(c_i^{MC}(\bar q_{i,p})+m_p\right)LF_i \ge c^{MC}_{i,\min}LF_i,\qquad \forall i,p
\]
Thus, the **economic protection intent of C13 is unchanged**, but it is now met automatically by construction rather than by optimisation.

---

## 4.3 Unit physical operation constraints

## (C15) Ramp-up constraint
### [Rec 3]
Original:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{up}\cdot 30,\qquad \forall i,\ t\ge 2
\]
Refined:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho^{up})R_i^{up}\cdot 30,\qquad \forall i,\ t\ge 2
\]

## (C16) Ramp-down constraint
### [Rec 3]
Original:
\[
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{dn}\cdot 30,\qquad \forall i,\ t\ge 2
\]
Refined:
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho^{dn})R_i^{dn}\cdot 30,\qquad \forall i,\ t\ge 2
\]

### Causal explanation
- **Source:** [Rec 3]
- **Why:** Full use of the physical ramp envelope made the dispatch path overreact to bad forecast signals.
- **What changes:** Only a fraction of the physical ramp is made commercially available in the optimiser.
- **Expected effect:** Lower forecast-driven output swings and fewer fragile ramp-binding intervals.

---

## 4.4 Unit commitment constraints

## (C26a) Startup/shutdown logic
**Unchanged**
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},\qquad \forall i,t
\]

## (C26b) Startup/shutdown mutual exclusivity
**Unchanged**
\[
v_{i,t}+w_{i,t}\le 1,\qquad \forall i,t
\]

## (C27) Minimum up time
**Unchanged**
\[
\sum_{s=\max(1,t-MUT_i+1)}^{t}v_{i,s}\le u_{i,t},\qquad \forall i,t
\]

## (C28) Minimum down time
**Unchanged**
\[
\sum_{s=\max(1,t-MDT_i+1)}^{t}w_{i,s}\le 1-u_{i,t},\qquad \forall i,t
\]

---

## 4.5 FCAS technical feasibility

## (C19) FCAS enablement price monotonicity
**Unchanged**
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},\qquad \forall i,q=1,\dots,9,f
\]

## (C21) FCAS response capability upper bound
**Unchanged**
\[
Q^{AS}_{i,t,f}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f
\]

---

## (C22) FCAS enablement feasibility
### [Rec 4]
This is the major FCAS structural change.

### Original binary-gated form
\[
Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f})
\]
\[
Q^E_{i,t}\le Q^{en,max}_{i,f}+M(1-z_{i,t,f})
\]
\[
Q^{AS}_{i,t,f}\le Mz_{i,t,f}
\]

### Refined soft-enablement form
Introduce \(s^{lo}_{i,t,f},s^{hi}_{i,t,f}\ge 0\), and replace binary gating by:

#### (C22a') Soft lower enablement condition
\[
Q^E_{i,t}+s^{lo}_{i,t,f}\ge Q^{en,min}_{i,f},\qquad \forall i,t,f
\]

#### (C22b') Soft upper enablement condition
\[
Q^E_{i,t}-s^{hi}_{i,t,f}\le Q^{en,max}_{i,f},\qquad \forall i,t,f
\]

#### (C22c') Direct FCAS-energy coupling without binary gate
FCAS quantity is bounded directly by available energy-position feasibility.

For raise services:
\[
Q^{AS}_{i,t,f}\le \overline Q^E_i u_{i,t}-Q^E_{i,t}+s^{hi}_{i,t,f},\qquad \forall i,t,\ f\in\mathcal F^{raise}
\]

For lower services:
\[
Q^{AS}_{i,t,f}\le Q^E_{i,t}-\underline Q^E_i u_{i,t}+s^{lo}_{i,t,f},\qquad \forall i,t,\ f\in\mathcal F^{lower}
\]

These constraints implement the report’s instruction to couple FCAS quantity directly to available headroom/footroom rather than through binary eligibility \(z_{i,t,f}\).

### Causal explanation
- **Source:** [Rec 4]
- **Why:** Small forecast errors in \(Q^E\) were flipping \(z_{i,t,f}\) between 0 and 1 and causing discontinuous FCAS decisions.
- **What changes:** Remove binary enablement gating and replace it with continuous slack-penalised feasibility plus direct reserve coupling.
- **Expected effect:** FCAS enablement changes smoothly near boundaries rather than abruptly.

---

## (C23) Response-time-implied ramp capability constraints
**Unchanged**
\[
Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{raise}
\]
\[
Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},\qquad \forall i,t,\ f\in\mathcal F^{lower}
\]

---

## 4.6 Co-optimisation capacity sharing constraints

## (C24) Raise FCAS headroom constraint
**Unchanged**
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}\le \overline Q^E_i u_{i,t},\qquad \forall i,t
\]

## (C25) Lower FCAS footroom constraint
**Unchanged**
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}\ge \underline Q^E_i u_{i,t},\qquad \forall i,t
\]

These remain valid and now work jointly with the soft enablement formulation from [Rec 4].

---

## 4.7 New robustness constraints

## (C29) Energy deviation absolute-value linearisation
### [Rec 1]
To support the deviation penalty in the objective:
\[
d^E_{i,t}\ge Q^E_{i,t}-Q^{base}_{i,t},\qquad \forall i,t
\]
\[
d^E_{i,t}\ge Q^{base}_{i,t}-Q^E_{i,t},\qquad \forall i,t
\]
\[
d^E_{i,t}\ge 0,\qquad \forall i,t
\]

### Causal explanation
- **Source:** [Rec 1]
- **Why:** Once spot-revenue arbitrage is removed, the model needs a stable energy scheduling anchor.
- **What changes:** Dispatch is discouraged from moving too far away from a conservative base profile.
- **Expected effect:** Reduced volatility in \(Q^E_{i,t}\) and lower propagation into ramp and FCAS sensitivity.

---

# 5. Refined complete model

The refined production strategy is therefore:

\[
\max \Pi'=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t\in\mathcal T}C^{var,PWL}_{i,t}
-\sum_{t\in\mathcal T}C^{SU}_iv_{i,t}
-\lambda^E_{rob}\Delta t\sum_{t\in\mathcal T} d^E_{i,t}
-\lambda^{en}\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}(s^{lo}_{i,t,f}+s^{hi}_{i,t,f})
\Bigg]
\]

subject to:
- all **unchanged** constraints \(C1,C2,C3a,C3b,C4,C5,C5e,C5f,C6,C7,C8,C12,C19,C21,C23,C24,C25,C26a,C26b,C27,C28\)
- revised price-clearing constraints \(C3c,C3d\) using \(\tilde P_t^E\) instead of raw \(\hat P_t^E\) **[Rec 5]**
- fixed load-up energy ladder equalities replacing free \(C11\)-driven optimisation of \(p^{load}_{i,p}\) **[Rec 2]**
- ramp constraints with safety margins replacing full physical ramp availability **[Rec 3]**
- soft FCAS enablement constraints \(C22a',C22b',C22c'\) replacing binary gate \(z_{i,t,f}\) **[Rec 4]**
- new deviation linearisation constraints \(C29\) **[Rec 1]**

---

# 6. Comparative explanation: before vs after

## 6.1 Energy objective logic
- **Before:** The strategy maximised forecast energy revenue directly using \(\hat P_t^E\).
- **After [Rec 1]:** The strategy no longer treats raw energy forecast as an arbitrage objective signal. Energy dispatch is stabilised around \(Q^{base}_{i,t}\) and only FCAS revenue remains forecast-driven in the objective.

## 6.2 Use of energy price forecast
- **Before:** Raw \(\hat P_t^E\) entered both objective and clearing constraints.
- **After [Rec 5]:** Any remaining use of energy price in clearing uses the debiased/haircut forecast \(\tilde P_t^E\). Raw \(\hat P_t^E\) is not used directly.

## 6.3 Energy bid price formation
- **Before:** Load-up band prices \(p^{load}_{i,p}\) were optimised subject to monotonicity.
- **After [Rec 2]:** Load-up band prices are fixed to a marginal-cost-plus monotone ladder:
  \[
  p^{load}_{i,p}=\left(c_i^{MC}(\bar q_{i,p})+m_p\right)LF_i
  \]
  so monotonicity is enforced by construction, not by forecast-responsive optimisation.

## 6.4 Ramp logic
- **Before:** The strategy used the full physical ramp limits.
- **After [Rec 3]:** Only \((1-\rho^{up})\) of ramp-up and \((1-\rho^{dn})\) of ramp-down capability are made available to the optimiser.

## 6.5 FCAS enablement logic
- **Before:** FCAS enablement depended on binary \(z_{i,t,f}\), causing abrupt on/off changes.
- **After [Rec 4]:** FCAS enablement is softened through slack variables and direct headroom/footroom coupling, with violations penalised in the objective.

---

# 7. Operational decision flow of the refined strategy

For each trading day and each interval \(t\in\mathcal T\):

1. **Preprocess energy forecast** using [Rec 5]:
   \[
   \tilde P^E_t=\hat P^{E,\text{raw}}_t-b^E-\gamma^E e^E
   \]

2. **Construct fixed load-up bid prices** for each unit and band using [Rec 2]:
   \[
   p^{load}_{i,p}=\left(c_i^{MC}(\bar q_{i,p})+m_p\right)LF_i
   \]

3. **Optimise unit commitment, dispatch, energy quantities, and FCAS quantities** using:
   - FCAS revenue forecasts \(\hat P^{AS}_{f,t}\)
   - conservative deviation penalty around \(Q^{base}_{i,t}\) from [Rec 1]
   - ramp safety margins from [Rec 3]
   - soft FCAS enablement from [Rec 4]
   - energy clearing thresholds based on \(\tilde P^E_t\) from [Rec 5]

4. **Apply this logic for all units \(i\), all intervals \(t\), all energy bands \(p\), all FCAS bands \(q\), and all FCAS services \(f\)**.

This is a complete executable decision logic under the recommendation set.

---

# 8. Final refined parameter recommendations

Consistent with the report, the refined production settings are:

- **[Rec 1]** \(\lambda^E_{rob}\in[10,20]\) USD/MWh
- **[Rec 2]**
  \[
  (m_1,\dots,m_{10})=(0,5,10,20,35,50,75,100,150,250)
  \]
- **[Rec 3]** \(\rho^{up}=0.15,\ \rho^{dn}=0.10\)
- **[Rec 4]** \(\lambda^{en}=500\) USD/MW-interval
- **[Rec 5]** \(b^E=90,\ \gamma^E=0.25,\ e^E=143\)

---

If you want, I can next reformat this into a **clean “final model specification” document** with numbered equations only, suitable for direct inclusion in a strategy paper or validation memo.
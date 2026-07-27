# Refined Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

Below is the **refined complete strategy logic**, modified **only** where required by the recommendation report.  
For every change, I explicitly mark the source recommendation ID and state whether other original logic remains **unchanged**.

---

# 1. Refinement Overview

## 1.1 Change summary by recommendation ID

- **[Rec 1]** Replace deterministic single-point energy-price treatment with **scenario-based robust treatment**, and **remove direct single-forecast arbitrage dependence** from acceptance/revenue logic.
- **[Rec 3]** Before constructing the scenario inputs, apply **bias correction and conservative margin** to the raw energy price forecast.
- **[Rec 2]** Replace strict load-band monotonicity with **minimum-spread monotonicity**, allow nonnegative slack, and add **bid-shape regularization penalties**.
- **[Rec 4]** Derate usable ramp rates by operational safety margins.
- **[Rec 5]** Replace binary FCAS enablement gating \(z_{i,t,f}\) with a **soft continuous enablement envelope** using derating factor \(r_{i,t,f}\) and slacks.
- **[Rec 6]** Add conservative margins to **upper energy bands / high-band load floors**, and optionally to upper-band clearing thresholds.

## 1.2 Unchanged parts

Unless explicitly modified below, the following remain **unchanged**:

- Generator set \(\mathcal I\), time set \(\mathcal T\), energy-band set \(\mathcal P\), FCAS-band set \(\mathcal Q\), FCAS service set \(\mathcal F\)
- Load-up / load-down bid architecture
- Unit commitment variables \(u_{i,t}, v_{i,t}, w_{i,t}\)
- FCAS bid prices \(p^{AS}_{i,q,f}\) and quantities \(q^{AS}_{i,t,q,f}\)
- Physical output bounds, startup logic, minimum up/down times
- FCAS response capability constraints C21, response-time ramp constraints C23, and co-optimisation sharing constraints C24/C25
- PWL variable cost structure and startup cost structure

---

# 2. Updated Notation and Definitions

---

## 2.1 Sets and indices

### Existing sets
All original sets remain **unchanged**, and we add:

\[
\mathcal S = \{1,\dots,S\}
\]

where \(\mathcal S\) is the set of **energy-price scenarios**.

---

## 2.2 Decision variables

## 2.2.1 Variables unchanged from the original model

The following remain **unchanged**:

- Energy bid prices:
  \[
  p^{load}_{i,p},\quad p^{off}_{i,p}
  \]
- Energy bid quantities:
  \[
  q^{load}_{i,t,p},\quad q^{off}_{i,t,p}
  \]
- Energy-band activation binaries:
  \[
  \delta^{load}_{i,p},\quad \delta^{off}_{i,p}
  \]
- Self-dispatch level:
  \[
  Q^{self}_{i,t}
  \]
- FCAS bid prices and quantities:
  \[
  p^{AS}_{i,q,f},\quad q^{AS}_{i,t,q,f}
  \]
- Unit commitment variables:
  \[
  u_{i,t},\ v_{i,t},\ w_{i,t}
  \]

## 2.2.2 Modified / new variables

### A. Scenario-indexed energy and FCAS clearing binaries  
**[Rec 1]**

To make clearing depend on energy-price scenarios rather than one invalid point forecast, define:

\[
\alpha^{load}_{i,t,p,s} \in \{0,1\},\qquad \forall i,t,p,s
\]

\[
\alpha^{off}_{i,t,p,s} \in \{0,1\},\qquad \forall i,t,p,s
\]

\[
\alpha^{AS}_{i,t,q,f,s} \in \{0,1\},\qquad \forall i,t,q,f,s
\]

### B. Scenario-indexed dispatch and FCAS enablement quantities  
**[Rec 1]**

\[
Q^{load}_{i,t,s} \ge 0,\quad
Q^{off}_{i,t,s} \ge 0,\quad
Q^E_{i,t,s} \ge 0,\quad
Q^{AS}_{i,t,f,s} \ge 0
\]

These are scenario-specific cleared quantities and dispatch outcomes.

### C. Scenario-indexed energy / FCAS band-cleared quantities  
**[Rec 1]**

\[
q^{load}_{i,t,p,s} \in \mathbb Z_+,\qquad
q^{off}_{i,t,p,s} \in \mathbb Z_+,\qquad
q^{AS}_{i,t,q,f,s} \in \mathbb Z_+
\]

These are needed so that scenario-dependent price clearing produces scenario-dependent dispatch consistently.

### D. Scenario-indexed self-dispatch and variable cost  
**[Rec 1]**

\[
Q^{self}_{i,t,s} \ge 0,\qquad
C^{var,PWL}_{i,t,s} \ge 0
\]

### E. Load-band monotonicity slack  
**[Rec 2]**

\[
s^{mono}_{i,p} \ge 0,\qquad \forall i,\ p=1,\dots,9
\]

This slack allows controlled violation of minimum band separation, penalized in the objective.

### F. FCAS soft enablement variables  
**[Rec 5]**

Replace binary \(z_{i,t,f}\) by:

\[
r_{i,t,f,s} \in [0,1],\qquad \forall i,t,f,s
\]

This is the **continuous enablement/derating factor**.

Also define nonnegative soft-envelope slacks:

\[
s^-_{i,t,f,s} \ge 0,\qquad s^+_{i,t,f,s} \ge 0,\qquad \forall i,t,f,s
\]

---

## 2.3 Intermediate variables

### Unchanged in interpretation, but now scenario-indexed where affected by price uncertainty  
**[Rec 1]**

\[
Q^{load}_{i,t,s} = \sum_{p\in\mathcal P} q^{load}_{i,t,p,s}
\]

\[
Q^{off}_{i,t,s} = \sum_{p\in\mathcal P} q^{off}_{i,t,p,s}
\]

\[
Q^E_{i,t,s} = Q^{load}_{i,t,s} + Q^{off}_{i,t,s}
\]

\[
Q^{AS}_{i,t,f,s} = \sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f,s}
\]

Unchanged components not driven by energy-price uncertainty remain as before.

---

## 2.4 Parameters

## 2.4.1 Original parameters unchanged

All original physical and market parameters remain **unchanged**, except where specifically refined below.

## 2.4.2 New / modified forecast-related parameters

### A. Raw and corrected energy-price forecast  
**[Rec 3]**

Let the original raw point forecast be:

\[
P^{E,raw}_t
\]

Introduce a rolling bias correction profile and conservative risk margin profile:

\[
b_t \quad \text{(bias correction)}
\]
\[
m_t \quad \text{(risk margin)}
\]

The corrected central energy-price input is:

\[
\tilde P^E_t = P^{E,raw}_t - b_t - m_t
\]

Recommended initialization from the report:

- flat initial \(b_t \approx -4.67\ \text{USD/MWh}\) in sign-consistent implementation
- conservative \(m_t \in [6,10]\ \text{USD/MWh}\)

### B. Scenario energy prices and probabilities  
**[Rec 1]**

Construct scenario prices around the bias-corrected input:

\[
P^E_{t,s},\qquad \forall t,s
\]

with probabilities

\[
\pi_s \ge 0,\qquad \sum_{s\in\mathcal S}\pi_s = 1
\]

These are the scenario-based energy-price inputs used in clearing and expected-profit evaluation.

### C. CVaR risk parameters  
**[Rec 1]**

\[
\lambda_{risk} \ge 0
\]
risk-aversion weight

\[
\beta \in (0,1)
\]
CVaR confidence level

Recommended values from the report:

\[
\lambda_{risk}\in[0.15,0.30],\qquad \beta=0.90
\]

### D. Minimum band spread and bid-shape penalties  
**[Rec 2]**

\[
\Delta p^{min} > 0
\]

minimum required separation between adjacent load-up bands.

\[
\lambda_{mono} \ge 0
\]

penalty on monotonicity slack.

\[
\lambda_{band} \ge 0
\]

penalty on the number of active load-up bands.

Recommended values:

\[
\Delta p^{min}=5\ \text{USD/MWh},\quad
\lambda_{mono}=200,\quad
\lambda_{band}=20
\]

### E. Ramp derating margins  
**[Rec 4]**

\[
\rho^{up}\in[0,1),\qquad \rho^{dn}\in[0,1)
\]

Recommended starting values:

\[
\rho^{up}=0.10,\qquad \rho^{dn}=0.10
\]

### F. FCAS soft enablement parameters  
**[Rec 5]**

\[
\epsilon > 0
\]

small denominator stabilizer, recommended \(\epsilon=10^{-3}\)

\[
\lambda_{en} \ge 0
\]

penalty on FCAS enablement soft-envelope slacks, recommended \(\lambda_{en}=1000\)

### G. Upper-band load floor adders and optional clearing margins  
**[Rec 6]**

For high bands \(p \ge p^*\), define adder:

\[
\gamma_p \ge 0
\]

Recommended example:

\[
\gamma_p =
\begin{cases}
5,& p=7\\
8,& p=8\\
12,& p=9\\
15,& p=10\\
0,& \text{otherwise}
\end{cases}
\]

Optionally, define high-band clearing margin:

\[
m^{band}_p \ge 0
\]

Recommended example for upper bands:

\[
m^{band}_p = 2,4,6,8\ \text{USD/MWh}
\]

for bands \(7\) to \(10\), respectively.

---

# 3. Updated Objective Function

---

## 3.1 Before refinement

Originally, the strategy maximized deterministic profit using a single energy-price forecast:

\[
\max \sum_i \left[
\Delta t\sum_t \hat P^E_t LF_i Q^E_{i,t}
+
\Delta t\sum_{t,f}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-
\sum_t C^{var,PWL}_{i,t}
-
\sum_t C^{SU}_i v_{i,t}
\right]
\]

This direct arbitrage dependence on one invalid forecast is the key issue identified in **[Rec 1]**.

---

## 3.2 After refinement

### Updated robust/scenario-based objective  
**[Rec 1]**, with preprocessing dependence from **[Rec 3]**, plus penalties from **[Rec 2]** and **[Rec 5]**

Define scenario profit:

\[
\Pi_s =
\sum_{i\in\mathcal I}
\left[
\Delta t\sum_{t\in\mathcal T} P^E_{t,s} LF_i Q^E_{i,t,s}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} \hat P^{AS}_{f,t} Q^{AS}_{i,t,f,s}
-
\sum_{t\in\mathcal T} C^{var,PWL}_{i,t,s}
-
\sum_{t\in\mathcal T} C^{SU}_i v_{i,t}
\right]
\]

The refined objective is:

\[
\max\quad
\sum_{s\in\mathcal S}\pi_s \Pi_s
\;-\;
\lambda_{risk}\,\mathrm{CVaR}_{\beta}
\;-\;
\lambda_{mono}\sum_{i\in\mathcal I}\sum_{p=1}^{9} s^{mono}_{i,p}
\;-\;
\lambda_{band}\sum_{i\in\mathcal I}\sum_{p\in\mathcal P}\delta^{load}_{i,p}
\;-\;
\lambda_{en}\sum_{i,t,f,s}\left(s^-_{i,t,f,s}+s^+_{i,t,f,s}\right)
\]

### Causal logic of the changes

- **[Rec 1] Why modified:** single-forecast arbitrage was structurally over-sensitive because \(P_E\) forecast quality was classified invalid.
- **What changed:** revenue and acceptance now depend on a **distribution of prices** rather than one path.
- **Expected effect:** reduced binary acceptance flips, lower dispatch instability, and lower profit miss on large-error days.

- **[Rec 2] Why modified:** strict monotonicity permitted nearly identical adjacent bands.
- **What changed:** slacks and band-count penalties discourage degenerate bid ladders.
- **Expected effect:** more stable band usage and fewer acceptance flips.

- **[Rec 5] Why modified:** FCAS enablement had discontinuous binary cliffs.
- **What changed:** soft-envelope slacks are penalized instead of all-or-nothing enablement.
- **Expected effect:** smoother co-optimisation of energy and FCAS.

### CVaR representation  
**[Rec 1]**

To make the model complete, define standard auxiliary variables:

\[
\eta \in \mathbb R,\qquad \xi_s \ge 0 \ \forall s
\]

where \(\eta\) is the VaR threshold and \(\xi_s\) is the excess loss variable.

Let scenario loss be \(L_s = -\Pi_s\). Then:

\[
\xi_s \ge L_s - \eta,\qquad \forall s
\]
\[
\xi_s \ge 0,\qquad \forall s
\]

and

\[
\mathrm{CVaR}_{\beta}
=
\eta + \frac{1}{1-\beta}\sum_{s\in\mathcal S}\pi_s \xi_s
\]

This completes the risk term in the objective.

---

# 4. Updated Constraints

---

## 4.1 Energy bidding structure constraints

---

## (C1) Price band mutual exclusivity  
**Unchanged**

\[
\delta^{load}_{i,p} + \delta^{off}_{i,p} \le 1,\qquad \forall i,p
\]

## (C2) Shared 10-band limit  
**Unchanged**

\[
\sum_{p\in\mathcal P}\delta^{load}_{i,p}+\sum_{p\in\mathcal P}\delta^{off}_{i,p}\le 10,\qquad \forall i
\]

---

## (C3a) Inactive band quantity forced to zero  
### Updated to scenario-indexed quantities  
**[Rec 1]**

Before, quantities were indexed only by \((i,t,p)\).  
After refinement, clearing is scenario-specific, so quantities become scenario-specific as well:

\[
q^{load}_{i,t,p,s} \le \overline Q^E_i \delta^{load}_{i,p},\qquad \forall i,t,p,s
\]

\[
q^{off}_{i,t,p,s} \le \overline Q^E_i \delta^{off}_{i,p},\qquad \forall i,t,p,s
\]

**Why changed:** acceptance and dispatch are now scenario-dependent.  
**Expected effect:** the non-anticipative bid shape is preserved, but realized clearing is scenario-specific.

---

## (C3b) Uncleared band quantity forced to zero  
### Updated to scenario-indexed acceptance  
**[Rec 1]**

\[
q^{load}_{i,t,p,s} \le \overline Q^E_i \alpha^{load}_{i,t,p,s},\qquad \forall i,t,p,s
\]

\[
q^{off}_{i,t,p,s} \le \overline Q^E_i \alpha^{off}_{i,t,p,s},\qquad \forall i,t,p,s
\]

---

## (C3c) Load-up price clearing condition  
### Replace single forecast by scenario prices, and optionally conservative upper-band margin  
**[Rec 1]**, **[Rec 6]**

Before:

\[
p^{load}_{i,p} \le \hat P^E_t LF_i + M(1-\alpha^{load}_{i,t,p})
\]

After:

\[
p^{load}_{i,p}
\le
\left(P^E_{t,s} - m^{band}_p\right)LF_i + M\left(1-\alpha^{load}_{i,t,p,s}\right),
\qquad \forall i,t,p,s
\]

where \(m^{band}_p=0\) for non-upper bands if the optional clearing margin is not activated.

**Why changed:**  
- **[Rec 1]** removes dependence on a single invalid price path.
- **[Rec 6]** makes upper-band clearing less aggressive near noisy thresholds.

**Expected effect:** lower clear/no-clear oscillation, especially in high bands.

---

## (C3d) Load-down price clearing condition  
### Replace single forecast by scenario prices  
**[Rec 1]**

\[
p^{off}_{i,p}
\le
P^E_{t,s} LF_i + M\left(1-\alpha^{off}_{i,t,p,s}\right),
\qquad \forall i,t,p,s
\]

No extra band margin is recommended for load-down in the report, so this part is otherwise unchanged.

---

## (C4) Self-dispatch level and unit commitment  
### Scenario-indexed self-dispatch  
**[Rec 1]**

\[
\underline Q^E_i\,u_{i,t} \le Q^{self}_{i,t,s} \le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t,s
\]

Unit commitment remains **non-anticipative** across scenarios.

---

## (C5) Intermediate variable definitions  
### Updated to scenario-indexed dispatch  
**[Rec 1]**

\[
Q^{load}_{i,t,s}=\sum_{p\in\mathcal P} q^{load}_{i,t,p,s},\qquad
Q^{off}_{i,t,s}=\sum_{p\in\mathcal P} q^{off}_{i,t,p,s}
\]

\[
Q^E_{i,t,s}=Q^{load}_{i,t,s}+Q^{off}_{i,t,s},\qquad \forall i,t,s
\]

\[
Q^{AS}_{i,t,f,s}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f,s},\qquad \forall i,t,f,s
\]

---

## (C5e) Uncleared FCAS band quantity forced to zero  
### Scenario-indexed  
**[Rec 1]**

\[
q^{AS}_{i,t,q,f,s}\le \overline Q^E_i \alpha^{AS}_{i,t,q,f,s},
\qquad \forall i,t,q,f,s
\]

---

## (C5f) FCAS price clearing condition  
### Scenario-indexed acceptance, forecast input unchanged  
**[Rec 1]**

Because the recommendation report only requires structural change for **energy-price treatment**, FCAS price input remains point-forecast based. The modified constraint is only indexed by scenario so that FCAS clearing can align with scenario-specific dispatch:

\[
p^{AS}_{i,q,f}
\le
\hat P^{AS}_{f,t} + M\left(1-\alpha^{AS}_{i,t,q,f,s}\right),
\qquad \forall i,t,q,f,s
\]

This preserves the original forecast-input form for FCAS, consistent with the minimal modification principle.

---

## (C6) Dispatched output physical bounds  
### Scenario-indexed  
**[Rec 1]**

\[
\underline Q^E_i\,u_{i,t}\le Q^E_{i,t,s}\le \overline Q^E_i\,u_{i,t},
\qquad \forall i,t,s
\]

---

## (C7) Load-up quantity upper bound  
### Scenario-indexed  
**[Rec 1]**

\[
Q^{load}_{i,t,s} \le \overline Q^E_i - Q^{self}_{i,t,s},
\qquad \forall i,t,s
\]

---

## (C8) Load-down quantity equals SDL  
### Scenario-indexed  
**[Rec 1]**

\[
Q^{off}_{i,t,s}=Q^{self}_{i,t,s},\qquad \forall i,t,s
\]

---

## (C11) Load-up price monotonicity  
### Replace weak monotonicity by minimum-spread monotonicity with slack  
**[Rec 2]**

Before:

\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}
\]

After:

\[
p^{load}_{i,p+1}\ge p^{load}_{i,p} + \Delta p^{min} - s^{mono}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]

\[
s^{mono}_{i,p}\ge 0,\qquad \forall i,\ p=1,\dots,9
\]

The original activation-linked upper bound remains **unchanged**:

\[
p^{load}_{i,p}\le \overline P^{MPC} LF_i \delta^{load}_{i,p},\qquad \forall i,p
\]

### Causal explanation
- **Why modified:** adjacent bands were collapsing into nearly identical offers, making the bid ladder unstable.
- **What changed:** adjacent bands now require a minimum spread \(\Delta p^{min}\), unless the model pays slack penalty.
- **Expected effect:** fewer degenerate ladders, lower sensitivity of \(C11\), and more stable band activation.

---

## (C12) Load-down price monotonicity and range  
**Unchanged**

\[
p^{off}_{i,p+1}\ge p^{off}_{i,p},\qquad \forall i,\ p=1,\dots,9
\]

\[
\underline P^{MFP}LF_i \le p^{off}_{i,p}\le -10^{-6},\qquad \forall i,p
\]

The report does not recommend changing load-down band monotonicity.

---

## (C13) Load-up price floor  
### Add conservative floor margin for high bands  
**[Rec 6]**

Before:

\[
p^{load}_{i,p}\ge c^{MC}_{i,\min} LF_i \delta^{load}_{i,p}
\]

After:

\[
p^{load}_{i,p}\ge \left(c^{MC}_{i,\min}+\gamma_p\right)LF_i\delta^{load}_{i,p},
\qquad \forall i,p
\]

where:

- \(\gamma_p=0\) for non-high bands
- \(\gamma_p>0\) for upper bands \(p\ge p^*\)

### Causal explanation
- **Why modified:** high bands were too close to noisy forecast-clearing thresholds.
- **What changed:** high-band offers require a stronger margin over marginal cost.
- **Expected effect:** fewer unstable high-band clear/no-clear switches.

---

# 4.2 Unit physical operation constraints

---

## (C15) Ramp-up constraint  
### Derated with safety buffer and scenario-indexed dispatch  
**[Rec 4]**, with scenario indexing required by **[Rec 1]**

Before:

\[
Q^E_{i,t}-Q^E_{i,t-1}\le R^{up}_i\cdot 30
\]

After:

\[
Q^E_{i,t,s}-Q^E_{i,t-1,s}
\le
(1-\rho^{up})R^{up}_i\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]

---

## (C16) Ramp-down constraint  
### Derated with safety buffer and scenario-indexed dispatch  
**[Rec 4]**, with scenario indexing required by **[Rec 1]**

\[
Q^E_{i,t-1,s}-Q^E_{i,t,s}
\le
(1-\rho^{dn})R^{dn}_i\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]

### Causal explanation
- **Why modified:** full technical ramp was being used as full commercial ramp despite forecast timing error.
- **What changed:** only a derated fraction of physical ramp is used in the optimization.
- **Expected effect:** fewer premature ramp bindings and less dispatch distortion when forecast timing is wrong.

---

# 4.3 Unit commitment constraints

These remain **unchanged in logic**, because the recommendation report does not request commitment-structure changes.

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
\sum_{s'=\max(1,t-MUT_i+1)}^{t} v_{i,s'}\le u_{i,t},\qquad \forall i,t
\]

## (C28) Minimum down time  
**Unchanged**

\[
\sum_{s'=\max(1,t-MDT_i+1)}^{t} w_{i,s'}\le 1-u_{i,t},\qquad \forall i,t
\]

---

# 4.4 FCAS technical feasibility constraints

---

## (C19) FCAS enablement price monotonicity  
**Unchanged**

\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},\qquad \forall i,\ q=1,\dots,9,\ f
\]

---

## (C21) FCAS response capability upper bound  
### Scenario-indexed only  
**[Rec 1]**

\[
Q^{AS}_{i,t,f,s}\le \overline R_{i,f}u_{i,t},\qquad \forall i,t,f,s
\]

The logic is unchanged.

---

## (C22) FCAS enablement feasibility  
### Replace binary gating by soft enablement envelope  
**[Rec 5]**

### Before
The original model used binary \(z_{i,t,f}\) and Big-\(M\) gating:

\[
Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f})
\]
\[
Q^E_{i,t}\le Q^{en,max}_{i,f}+M(1-z_{i,t,f})
\]
\[
Q^{AS}_{i,t,f}\le Mz_{i,t,f}
\]

### After
Remove \(z_{i,t,f}\) entirely and replace with continuous derating \(r_{i,t,f,s}\in[0,1]\).

#### (C22a-new) FCAS quantity linked to derating factor

\[
Q^{AS}_{i,t,f,s}\le \overline R_{i,f}\, r_{i,t,f,s},
\qquad \forall i,t,f,s
\]

#### (C22b-new) Lower-side soft enablement envelope

\[
r_{i,t,f,s}
\le
\frac{Q^E_{i,t,s}-Q^{en,min}_{i,f}}
{Q^{en,max}_{i,f}-Q^{en,min}_{i,f}+\epsilon}
+s^-_{i,t,f,s},
\qquad \forall i,t,f,s
\]

#### (C22c-new) Upper-side soft enablement envelope

\[
r_{i,t,f,s}
\le
\frac{Q^{en,max}_{i,f}-Q^E_{i,t,s}}
{Q^{en,max}_{i,f}-Q^{en,min}_{i,f}+\epsilon}
+s^+_{i,t,f,s},
\qquad \forall i,t,f,s
\]

#### (C22d-new) Derating factor bounds

\[
0\le r_{i,t,f,s}\le 1,\qquad \forall i,t,f,s
\]

#### (C22e-new) Soft-envelope slack bounds

\[
s^-_{i,t,f,s}\ge 0,\qquad s^+_{i,t,f,s}\ge 0,\qquad \forall i,t,f,s
\]

### Causal explanation
- **Why modified:** small dispatch changes caused binary flips in FCAS feasibility.
- **What changed:** FCAS capability now degrades continuously as energy output approaches enablement boundaries.
- **Expected effect:** eliminate binary cliff behavior and stabilize energy-FCAS co-optimisation.

---

## (C23) Response-time-implied ramp capability constraints  
### Scenario-indexed only; logic unchanged  
**[Rec 1]**

For raise services:

\[
Q^{AS}_{i,t,f,s}\le R^{up}_i \tau_{i,f},
\qquad \forall i,t,s,\ f\in\mathcal F^{raise}
\]

For lower services:

\[
Q^{AS}_{i,t,f,s}\le R^{dn}_i \tau_{i,f},
\qquad \forall i,t,s,\ f\in\mathcal F^{lower}
\]

---

# 4.5 Co-optimisation capacity sharing constraints

These remain **unchanged in logic**, but become scenario-indexed because dispatch and FCAS quantities are now scenario-specific.  
This scenario indexing follows **[Rec 1]** and supports the new soft FCAS feasibility under **[Rec 5]**.

## (C24) Raise FCAS headroom constraint

\[
Q^E_{i,t,s} + \sum_{f\in\mathcal F^{raise}} Q^{AS}_{i,t,f,s}
\le
\overline Q^E_i\,u_{i,t},
\qquad \forall i,t,s
\]

## (C25) Lower FCAS footroom constraint

\[
Q^E_{i,t,s} - \sum_{f\in\mathcal F^{lower}} Q^{AS}_{i,t,f,s}
\ge
\underline Q^E_i\,u_{i,t},
\qquad \forall i,t,s
\]

---

# 4.6 PWL variable cost constraints

### Same structure, now scenario-indexed  
**[Rec 1]**

Breakpoints remain unchanged:

\[
x^k_i = \frac{k}{K}\overline Q^E_i,\qquad k=0,\dots,K
\]

\[
y^k_i = \Delta t\left[
\frac{c^{fuel}_i}{LF_i}\left(a_ix^k_i+b_i(x^k_i)^2+c_i(x^k_i)^3\right)
+c^{VOC}_i x^k_i
\right]
\]

But the PWL approximation is applied per scenario:

\[
C^{var,PWL}_{i,t,s}
=
\mathrm{PWL}\!\left(Q^E_{i,t,s};\{x^k_i,y^k_i\}_{k=0}^K\right),
\qquad \forall i,t,s
\]

---

# 5. Forecast preprocessing and scenario construction logic

This is part of the refined decision logic because **[Rec 3]** and **[Rec 1]** explicitly require it.

---

## 5.1 Step 1: bias-correct the raw energy-price forecast  
**[Rec 3]**

For each interval \(t\):

\[
\tilde P^E_t = P^{E,raw}_t - b_t - m_t
\]

where:

- \(P^{E,raw}_t\): raw input forecast
- \(b_t\): rolling bias estimate
- \(m_t\): conservative risk margin

### Why
The report identifies systematic forecast bias and high error dispersion.  
This is the fastest low-risk improvement before optimization.

---

## 5.2 Step 2: generate scenario prices from the corrected baseline  
**[Rec 1]**, dependent on **[Rec 3]**

Construct \(S\) scenarios:

\[
P^E_{t,s} \text{ around } \tilde P^E_t,\qquad s\in\mathcal S
\]

with probabilities \(\pi_s\), preserving representative tail outcomes.

### Why
The report explicitly states the strategy should no longer depend on a single invalid forecast path.

---

## 5.3 Non-anticipativity logic  
**[Rec 1]**

The following variables remain **common across all scenarios**:

- bid prices \(p^{load}_{i,p}, p^{off}_{i,p}, p^{AS}_{i,q,f}\)
- bid-band activation binaries \(\delta^{load}_{i,p}, \delta^{off}_{i,p}\)
- unit commitment variables \(u_{i,t}, v_{i,t}, w_{i,t}\)

The following may vary by scenario:

- accepted energy and FCAS quantities
- self-dispatch
- realized dispatch \(Q^E\)
- FCAS enablement \(Q^{AS}\)
- variable cost and scenario profit

This preserves a realistic “one submitted bid / many possible clearing outcomes” structure.

---

# 6. Complete refined decision flow

---

## Step A: Inputs
Use:

- raw energy price forecast \(P^{E,raw}_t\)
- FCAS point forecasts \(\hat P^{AS}_{f,t}\)
- physical unit parameters
- market rule parameters
- recommendation-calibrated parameters:
  \[
  b_t,\ m_t,\ \pi_s,\ P^E_{t,s},\ \lambda_{risk},\beta,\Delta p^{min},\lambda_{mono},\lambda_{band},\rho^{up},\rho^{dn},\lambda_{en},\gamma_p,m_p^{band}
  \]

## Step B: Preprocess energy prices
Apply **[Rec 3]**:

\[
\tilde P^E_t = P^{E,raw}_t - b_t - m_t
\]

## Step C: Build energy-price scenarios
Apply **[Rec 1]**:

\[
\{P^E_{t,s},\pi_s\}_{s\in\mathcal S}
\]

from the corrected baseline \(\tilde P^E_t\).

## Step D: Choose non-anticipative bids and commitment
Optimize common submitted bid prices, band activations, and unit commitment.

## Step E: For every scenario \(s\), determine feasible cleared quantities
Using scenario-specific clearing constraints, determine:

\[
q^{load}_{i,t,p,s},\ q^{off}_{i,t,p,s},\ q^{AS}_{i,t,q,f,s},\ Q^{self}_{i,t,s},\ Q^E_{i,t,s},\ Q^{AS}_{i,t,f,s}
\]

subject to:

- scenario price-clearing constraints
- physical bounds
- derated ramps
- FCAS soft enablement envelope
- FCAS headroom/footroom sharing constraints

## Step F: Evaluate expected risk-adjusted profit
Maximize expected scenario profit minus:

- CVaR risk penalty
- monotonicity slack penalty
- band-use penalty
- FCAS enablement slack penalty

---

# 7. Comparative explanation: before vs after

---

## 7.1 Energy-price treatment
### Before
One point forecast \(\hat P^E_t\) determined:

- energy-band clearing thresholds
- energy revenue
- dispatch incentives

### After
**[Rec 1] + [Rec 3]**

- Raw forecast is first bias-corrected and conservatively adjusted.
- A scenario set \(\{P^E_{t,s}\}\) replaces the single path.
- Acceptance and revenue are evaluated across scenarios.
- Risk is explicitly penalized through CVaR.

### Expected effect
Less sensitivity to invalid forecast errors, fewer acceptance flips, more robust dispatch.

---

## 7.2 Load-band monotonicity
### Before
\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}
\]

### After
**[Rec 2]**

\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}+\Delta p^{min}-s^{mono}_{i,p}
\]

with objective penalties on \(s^{mono}_{i,p}\) and active load bands.

### Expected effect
Reduced adjacent-band degeneracy and more stable bid ladders.

---

## 7.3 Ramp constraints
### Before
Full physical ramp was used commercially.

### After
**[Rec 4]**

\[
Q^E_{i,t,s}-Q^E_{i,t-1,s}\le (1-\rho^{up})R^{up}_i\cdot 30
\]

\[
Q^E_{i,t-1,s}-Q^E_{i,t,s}\le (1-\rho^{dn})R^{dn}_i\cdot 30
\]

### Expected effect
Buffer against mistimed energy movements and reduced ramp-driven instability.

---

## 7.4 FCAS enablement
### Before
Binary \(z_{i,t,f}\) created an on/off enablement cliff.

### After
**[Rec 5]**

- remove \(z_{i,t,f}\)
- use continuous \(r_{i,t,f,s}\in[0,1]\)
- use soft lower/upper enablement envelopes with slacks

### Expected effect
Small energy changes cause small FCAS capability changes rather than binary discontinuities.

---

## 7.5 High-band aggressiveness
### Before
All load-up bands used the same marginal-cost floor logic.

### After
**[Rec 6]**

\[
p^{load}_{i,p}\ge (c^{MC}_{i,\min}+\gamma_p)LF_i\delta^{load}_{i,p}
\]

and optionally:

\[
p^{load}_{i,p}\le (P^E_{t,s}-m^{band}_p)LF_i + M(1-\alpha^{load}_{i,t,p,s})
\]

for upper bands.

### Expected effect
Upper bands participate only with clearer economic signals.

---

# 8. Final refined model statement

The refined strategy is therefore:

\[
\boxed{
\text{Choose one common bid ladder and commitment plan for the day,}
}
\]

\[
\boxed{
\text{but evaluate energy clearing, dispatch, and FCAS feasibility across a bias-corrected scenario set of energy prices,}
}
\]

\[
\boxed{
\text{with risk aversion, ramp safety margins, smoother load-band spacing, and continuous FCAS enablement derating.}
}
\]

This directly implements:

- **[Rec 1]** scenario-based robust energy-price treatment and removal of direct single-forecast arbitrage dependence,
- **[Rec 3]** forecast bias correction and conservative input margin,
- **[Rec 2]** minimum-spread monotonicity plus bid-shape regularization,
- **[Rec 4]** ramp derating,
- **[Rec 5]** soft FCAS enablement envelope,
- **[Rec 6]** conservative upper-band/high-band margins.

If you want, I can next rewrite this into a **clean “final model specification” format** with:
1. only the final equations, no commentary, or  
2. a **table mapping each original constraint C1–C28 to its refined version**.
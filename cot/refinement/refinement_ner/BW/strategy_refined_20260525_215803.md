# Refined Strategy Logic for Bayswater Joint Energy–FCAS Bidding Model

Below is the **refined optimization-based strategy** obtained by applying the recommendation report **exactly and minimally**. I distinguish clearly between:

- **unchanged logic**
- **modified logic**
- **new diagnostic / attribution layer**

I also mark each change with its source recommendation ID.

---

# 1. Overall refinement summary

## 1.1 What changes

### Change A — Add a formal predicted-vs-actual attribution layer  
**Source:** **[Rec 1]**

The original strategy solved the optimization model once using forecast prices and returned only dispatch/profit outputs.  
The refined strategy keeps the bidding optimizer, but adds a **paired-run attribution process**:

1. solve once under predicted inputs,
2. solve once under actual realized inputs,
3. compare constraint slacks, binding status, objective components, and decisions.

This does **not replace** the bidding model; it adds a **diagnostic governance layer** on top of it.

---

### Change B — Tighten Big-M values by constraint family  
**Source:** **[Rec 2]**

The original model used a single generic constant \(M=10^6\) in price-clearing and FCAS enablement constraints.  
The refined strategy keeps the same logical structure but replaces that loose constant with **family-specific tight bounds** implied by market caps and plant limits.

---

### Change C — Upgrade the bidding optimizer from deterministic single-forecast to scenario-based optimization  
**Source:** **[Rec 3]**

The original model used **point forecasts** \(\hat P^E_t\) and \(\hat P^{AS}_{f,t}\).  
The refined strategy replaces this with a **scenario set of price trajectories** and solves a **common-first-stage / scenario-dependent-second-stage** model:

- **first-stage decisions:** bid prices
- **scenario-dependent decisions:** band acceptance, dispatch, FCAS enablement, and unit commitment

The recommendation explicitly says to start with **expected-value stochastic optimization**, with downside risk weight initially set to zero. Therefore the refined executable model uses:

\[
\max \sum_{s\in\mathcal S}\pi_s \Pi^s
\]

and does **not** add CVaR yet.

---

## 1.2 What remains unchanged

The following parts are **unchanged** unless explicitly revised below:

- generator set \(\mathcal I\), intervals \(\mathcal T\), band structures \(\mathcal P,\mathcal Q\), FCAS service set \(\mathcal F\)
- load-up / load-down offer structure
- monotonic bid-band logic
- physical generation bounds
- ramp constraints
- minimum up/down time logic
- FCAS headroom/footroom structure
- PWL variable cost representation
- startup cost treatment
- common multi-unit co-optimization philosophy

---

# 2. Refined optimization model

## 2.1 Sets and indices

All original sets remain **unchanged**, and one new set is added.

### Unchanged sets
\[
\mathcal I=\{1,2,3,4\},\qquad
\mathcal T=\{1,\dots,48\},\qquad
\mathcal P=\{1,\dots,10\},\qquad
\mathcal Q=\{1,\dots,10\}
\]
\[
\mathcal F,\quad \mathcal F^{\text{raise}},\quad \mathcal F^{\text{lower}}
\]

### New set
**[Rec 3]**
\[
\mathcal S=\{1,\dots,S\}
\]
where \(\mathcal S\) is the set of price scenarios.

Recommended initial deployment:
\[
S=5
\]
with one low-price case, one base case, one high-price case, and two asymmetric FCAS stress cases.

---

## 2.2 Parameters

## 2.2.1 Scenario-based price inputs  
**Modified from deterministic point forecast to scenario inputs**  
**Source:** **[Rec 3]**

### Before
The original model used:
\[
\hat P^E_t,\qquad \hat P^{AS}_{f,t}
\]

### After
The refined strategy uses scenario prices:
\[
P^{E,s}_t \quad \text{for each } s\in\mathcal S,\, t\in\mathcal T
\]
\[
P^{AS,s}_{f,t} \quad \text{for each } s\in\mathcal S,\, f\in\mathcal F,\, t\in\mathcal T
\]
and scenario probabilities:
\[
\pi_s\ge 0,\qquad \sum_{s\in\mathcal S}\pi_s=1
\]

**Interpretation:**  
The strategy no longer assumes a single price path. It optimizes bids that remain effective across multiple possible realizations.

---

## 2.2.2 Tight Big-M parameters by family  
**Source:** **[Rec 2]**

The original global constant
\[
M=10^6
\]
is replaced by the following family-specific bounds.

### Energy load-up clearing Big-M
\[
M^{\text{load}}_{i,t,s}
=
\overline P^{\text{MPC}}LF_i - P^{E,s}_tLF_i
\]

### Energy load-down clearing Big-M
Because load-down bid prices are negative and bounded below by the market floor, the valid tight bound must reflect the load-down price domain. Following the recommendation to handle negative-price logic carefully, define:
\[
M^{\text{off}}_{i,t,s}
=
\max\Big\{0,\,-10^{-6} - P^{E,s}_tLF_i,\ \underline P^{\text{MFP}}LF_i - P^{E,s}_tLF_i\Big\}
\]
Operationally, the intent of **[Rec 2]** is to replace the generic \(10^6\) by the smallest valid bound implied by the admissible load-down price range and the scenario price. The exact implementation should use a valid upper envelope over the admissible load-down offer range.

### FCAS price clearing Big-M
\[
M^{AS}_{t,f,s}
=
\overline P^{\text{MPC}} - P^{AS,s}_{f,t}
\]

### FCAS enablement / output linkage Big-M
\[
M^{\text{en}}_i=\overline Q^E_i
\]

### FCAS on/off quantity bound
Replace generic \(M\) in FCAS quantity activation with the physical response capability:
\[
M^{\text{resp}}_{i,f}=\overline R_{i,f}
\]

---

## 2.2.3 Attribution and reporting parameters  
**Source:** **[Rec 1]**

These parameters belong to the diagnostic layer, not to the bidding objective itself.

- binding tolerance:
\[
\varepsilon^{\text{bind}} = 10^{-4}
\]

- attribution score weights:
\[
w_1,\; w_2,\; w_3 \ge 0
\]
used in the composite sensitivity score:
\[
Score_c
=
w_1\cdot \text{BindFlipRate}_c
+
w_2\cdot \text{NormSlackShift}_c
+
w_3\cdot \text{DecisionImpactShare}_c
\]

Recommended reporting:
- top 20 constraints by \(Score_c\)
- aggregate by family:
  - clearing family \(C3\)
  - ramp family \(C15/C16\)
  - FCAS enablement family \(C22\)
  - co-optimization family \(C24/C25\)
  - commitment family \(C27/C28\)

---

## 2.2.4 Unchanged parameters

All physical, startup, heat-rate, FCAS technical, and market-cap parameters remain **unchanged**, except that the generic scalar \(M\) is no longer used in the revised constraints listed later.

---

# 3. Decision variables

## 3.1 First-stage variables: shared bid decisions across scenarios  
**Modified structure under [Rec 3]**

The recommendation states that bid-price variables are shared across scenarios. Therefore:

### Shared energy bid prices
\[
p^{\text{load}}_{i,p},\qquad p^{\text{off}}_{i,p}
\]

### Shared FCAS bid prices
\[
p^{AS}_{i,q,f}
\]

### Shared bid activation binaries
\[
\delta^{\text{load}}_{i,p},\qquad \delta^{\text{off}}_{i,p}
\]

These are **first-stage** decisions, i.e. one set of bids submitted before uncertainty realizes.

---

## 3.2 Second-stage variables: scenario-dependent operational outcomes  
**Source:** **[Rec 3]**

The recommendation explicitly requires duplication by scenario of acceptance, dispatch, FCAS, and commitment variables.

### Scenario-dependent energy quantities
\[
q^{\text{load},s}_{i,t,p}\in\mathbb Z_+,\qquad
q^{\text{off},s}_{i,t,p}\in\mathbb Z_+
\]
\[
Q^{\text{self},s}_{i,t}\in\mathbb R_+
\]

### Scenario-dependent clearing binaries
\[
\alpha^{\text{load},s}_{i,t,p}\in\{0,1\},\qquad
\alpha^{\text{off},s}_{i,t,p}\in\{0,1\}
\]
\[
\alpha^{AS,s}_{i,t,q,f}\in\{0,1\}
\]

### Scenario-dependent unit commitment
\[
u^s_{i,t}\in\{0,1\},\qquad
v^s_{i,t}\in\{0,1\},\qquad
w^s_{i,t}\in\{0,1\}
\]

### Scenario-dependent FCAS quantities
\[
q^{AS,s}_{i,t,q,f}\in\mathbb Z_+
\]

### Scenario-dependent FCAS service activation indicator
\[
z^s_{i,t,f}\in\{0,1\}
\]

### Scenario-dependent PWL generation cost
\[
C^{\text{var,PWL},s}_{i,t}
\]

---

## 3.3 Scenario-dependent intermediate variables

For each scenario \(s\in\mathcal S\):

\[
Q^{\text{load},s}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load},s}_{i,t,p}
\]
\[
Q^{\text{off},s}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off},s}_{i,t,p}
\]
\[
Q^{E,s}_{i,t}=Q^{\text{load},s}_{i,t}+Q^{\text{off},s}_{i,t}
\]
\[
Q^{AS,s}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS,s}_{i,t,q,f}
\]

---

# 4. Refined objective function

## 4.1 Main bidding objective  
**Modified from deterministic to scenario-weighted expected profit**  
**Source:** **[Rec 3]**

### Before
\[
\max \Pi(\hat P^E,\hat P^{AS})
\]

### After
\[
\max \;\; \Pi^{\text{EV}}
=
\sum_{s\in\mathcal S}\pi_s \Pi^s
\]

where scenario profit \(\Pi^s\) is:

\[
\Pi^s
=
\sum_{i\in\mathcal I}
\left[
\Delta t\sum_{t\in\mathcal T} P^{E,s}_t\,LF_i\,Q^{E,s}_{i,t}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} P^{AS,s}_{f,t}\,Q^{AS,s}_{i,t,f}
-
\sum_{t\in\mathcal T} C^{\text{var,PWL},s}_{i,t}
-
\sum_{t\in\mathcal T} C^{SU}_i\,v^s_{i,t}
\right]
\]

Hence the full refined objective is:

\[
\max \;\;
\sum_{s\in\mathcal S}\pi_s
\sum_{i\in\mathcal I}
\left[
\Delta t\sum_{t\in\mathcal T} P^{E,s}_tLF_iQ^{E,s}_{i,t}
+
\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F} P^{AS,s}_{f,t}Q^{AS,s}_{i,t,f}
-
\sum_{t\in\mathcal T} C^{\text{var,PWL},s}_{i,t}
-
\sum_{t\in\mathcal T} C^{SU}_i v^s_{i,t}
\right]
\]

### Downside risk term
The recommendation says downside control is optional later, with initial deployment using:
\[
\lambda=0
\]
Therefore **no downside-risk term is added now**. This is an explicit minimal-modification choice consistent with **[Rec 3]**.

---

## 4.2 Unchanged cost structure

The following remain **unchanged**, except now indexed by scenario where operational outcomes are scenario-dependent:

- spot revenue formulation
- FCAS revenue formulation
- PWL variable cost formulation
- startup cost formulation

---

# 5. Refined constraints

All constraints below must hold for **all relevant indices and all scenarios** unless stated otherwise.

---

## 5.1 Energy bidding structure constraints

## (RC1) Price band mutual exclusivity  
**Unchanged logic; scenario-independent**  
\[
\delta^{\text{load}}_{i,p}+\delta^{\text{off}}_{i,p}\le 1,
\qquad \forall i,p
\]

---

## (RC2) Shared 10-band limit  
**Unchanged logic; scenario-independent**  
\[
\sum_{p\in\mathcal P}\delta^{\text{load}}_{i,p}
+
\sum_{p\in\mathcal P}\delta^{\text{off}}_{i,p}
\le 10,
\qquad \forall i
\]

---

## (RC3a) Inactive band quantity forced to zero  
**Unchanged logic, but now scenario-dependent quantities**  
\[
q^{\text{load},s}_{i,t,p}\le \overline Q^E_i\,\delta^{\text{load}}_{i,p},
\qquad \forall i,t,p,s
\]
\[
q^{\text{off},s}_{i,t,p}\le \overline Q^E_i\,\delta^{\text{off}}_{i,p},
\qquad \forall i,t,p,s
\]

---

## (RC3b) Uncleared band quantity forced to zero  
**Unchanged logic, but now scenario-dependent**  
\[
q^{\text{load},s}_{i,t,p}\le \overline Q^E_i\,\alpha^{\text{load},s}_{i,t,p},
\qquad \forall i,t,p,s
\]
\[
q^{\text{off},s}_{i,t,p}\le \overline Q^E_i\,\alpha^{\text{off},s}_{i,t,p},
\qquad \forall i,t,p,s
\]

---

## (RC3c) Load-up price clearing condition  
**Modified Big-M only**  
**Sources:** **[Rec 2]**, **[Rec 3]**

### Before
\[
p^{\text{load}}_{i,p}\le \hat P^E_tLF_i + M(1-\alpha^{\text{load}}_{i,t,p})
\]

### After
\[
p^{\text{load}}_{i,p}
\le
P^{E,s}_tLF_i + M^{\text{load}}_{i,t,s}\bigl(1-\alpha^{\text{load},s}_{i,t,p}\bigr),
\qquad \forall i,t,p,s
\]

with
\[
M^{\text{load}}_{i,t,s}=\overline P^{\text{MPC}}LF_i - P^{E,s}_tLF_i
\]

**Causal logic:**  
This preserves the clearing logic while replacing the excessively loose generic \(10^6\) by the smallest valid market-based bound, improving numerical sharpness and diagnostic interpretability.

---

## (RC3d) Load-down price clearing condition  
**Modified Big-M only**  
**Sources:** **[Rec 2]**, **[Rec 3]**

### Before
\[
p^{\text{off}}_{i,p}\le \hat P^E_tLF_i + M(1-\alpha^{\text{off}}_{i,t,p})
\]

### After
\[
p^{\text{off}}_{i,p}
\le
P^{E,s}_tLF_i + M^{\text{off}}_{i,t,s}\bigl(1-\alpha^{\text{off},s}_{i,t,p}\bigr),
\qquad \forall i,t,p,s
\]

where \(M^{\text{off}}_{i,t,s}\) is the tight valid bound derived from the admissible load-down bid-price interval and the scenario energy price, replacing the generic \(10^6\).

**Causal logic:**  
Same economic logic as before, but with a load-down-specific bound suited to negative-price offers.

---

## (RC4) Self-dispatch level and unit commitment  
**Unchanged logic, scenario-indexed**  
\[
\underline Q^E_i\,u^s_{i,t}
\le
Q^{\text{self},s}_{i,t}
\le
\overline Q^E_i\,u^s_{i,t},
\qquad \forall i,t,s
\]

---

## (RC5) Intermediate variable definitions  
**Unchanged logic, scenario-indexed**
\[
Q^{\text{load},s}_{i,t}=\sum_{p\in\mathcal P} q^{\text{load},s}_{i,t,p},
\qquad
Q^{\text{off},s}_{i,t}=\sum_{p\in\mathcal P} q^{\text{off},s}_{i,t,p},
\]
\[
Q^{E,s}_{i,t}=Q^{\text{load},s}_{i,t}+Q^{\text{off},s}_{i,t},
\qquad \forall i,t,s
\]
\[
Q^{AS,s}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS,s}_{i,t,q,f},
\qquad \forall i,t,f,s
\]

---

## (RC5e) Uncleared FCAS band quantity forced to zero  
**Unchanged logic, scenario-indexed**
\[
q^{AS,s}_{i,t,q,f}\le \overline Q^E_i\,\alpha^{AS,s}_{i,t,q,f},
\qquad \forall i,t,q,f,s
\]

---

## (RC5f) FCAS price clearing condition  
**Modified Big-M only**  
**Sources:** **[Rec 2]**, **[Rec 3]**

### Before
\[
p^{AS}_{i,q,f}\le \hat P^{AS}_{f,t}+M(1-\alpha^{AS}_{i,t,q,f})
\]

### After
\[
p^{AS}_{i,q,f}
\le
P^{AS,s}_{f,t}+M^{AS}_{t,f,s}\bigl(1-\alpha^{AS,s}_{i,t,q,f}\bigr),
\qquad \forall i,t,q,f,s
\]

with
\[
M^{AS}_{t,f,s}=\overline P^{\text{MPC}}-P^{AS,s}_{f,t}
\]

**Causal logic:**  
This keeps the FCAS clearing mechanism unchanged in form, but avoids the excessive relaxation caused by \(10^6\).

---

## (RC6) Dispatched output physical bounds  
**Unchanged logic, scenario-indexed**
\[
\underline Q^E_i\,u^s_{i,t}
\le
Q^{E,s}_{i,t}
\le
\overline Q^E_i\,u^s_{i,t},
\qquad \forall i,t,s
\]

---

## (RC7) Load-up quantity upper bound  
**Unchanged logic, scenario-indexed**
\[
Q^{\text{load},s}_{i,t}\le \overline Q^E_i-Q^{\text{self},s}_{i,t},
\qquad \forall i,t,s
\]

---

## (RC8) Load-down quantity equals SDL  
**Unchanged logic, scenario-indexed**
\[
Q^{\text{off},s}_{i,t}=Q^{\text{self},s}_{i,t},
\qquad \forall i,t,s
\]

---

## (RC11) Load-up price monotonicity  
**Unchanged**
\[
p^{\text{load}}_{i,p+1}\ge p^{\text{load}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
p^{\text{load}}_{i,p}\le \overline P^{\text{MPC}}LF_i\,\delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

---

## (RC12) Load-down price monotonicity and range  
**Unchanged**
\[
p^{\text{off}}_{i,p+1}\ge p^{\text{off}}_{i,p},
\qquad \forall i,\ p=1,\dots,9
\]
\[
\underline P^{\text{MFP}}LF_i \le p^{\text{off}}_{i,p}\le -10^{-6},
\qquad \forall i,p
\]

---

## (RC13) Load-up price floor  
**Unchanged**
\[
c^{MC}_{i,\min}
=
\frac{c^{\text{fuel}}_i}{LF_i}
\left[a_i+2b_i\underline Q^E_i+3c_i(\underline Q^E_i)^2\right]
+
c^{VOC}_i
\]
\[
p^{\text{load}}_{i,p}\ge c^{MC}_{i,\min}LF_i\,\delta^{\text{load}}_{i,p},
\qquad \forall i,p
\]

---

# 5.2 Unit physical operation constraints

## (RC15) Ramp-up constraint  
**Unchanged logic, scenario-indexed**
\[
Q^{E,s}_{i,t}-Q^{E,s}_{i,t-1}\le R^{up}_i\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]

## (RC16) Ramp-down constraint  
**Unchanged logic, scenario-indexed**
\[
Q^{E,s}_{i,t-1}-Q^{E,s}_{i,t}\le R^{dn}_i\cdot 30,
\qquad \forall i,\ t\ge 2,\ s
\]

---

# 5.3 Unit commitment constraints

## (RC26a) Startup/shutdown logic  
**Unchanged logic, scenario-indexed**
\[
v^s_{i,t}-w^s_{i,t}=u^s_{i,t}-u^s_{i,t-1},
\qquad \forall i,t,s
\]
with initial condition
\[
u^s_{i,0}=1,\qquad \forall i,s
\]

## (RC26b) Startup/shutdown mutual exclusivity  
**Unchanged logic, scenario-indexed**
\[
v^s_{i,t}+w^s_{i,t}\le 1,
\qquad \forall i,t,s
\]

## (RC27) Minimum up time  
**Unchanged logic, scenario-indexed**
\[
\sum_{r=\max(1,t-MUT_i+1)}^t v^s_{i,r}\le u^s_{i,t},
\qquad \forall i,t,s
\]

## (RC28) Minimum down time  
**Unchanged logic, scenario-indexed**
\[
\sum_{r=\max(1,t-MDT_i+1)}^t w^s_{i,r}\le 1-u^s_{i,t},
\qquad \forall i,t,s
\]

---

# 5.4 FCAS technical feasibility constraints

## (RC19) FCAS enablement price monotonicity  
**Unchanged**
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f
\]

---

## (RC21) FCAS response capability upper bound  
**Unchanged logic, scenario-indexed**
\[
Q^{AS,s}_{i,t,f}\le \overline R_{i,f}\,u^s_{i,t},
\qquad \forall i,t,f,s
\]

---

## (RC22) FCAS enablement limit constraints  
**Modified Big-M tightening only**  
**Source:** **[Rec 2]**

### Before
\[
Q^E_{i,t} \ge Q^{en,min}_{i,f} - M(1-z_{i,t,f})
\]
\[
Q^E_{i,t} \le Q^{en,max}_{i,f} + M(1-z_{i,t,f})
\]
\[
Q^{AS}_{i,t,f} \le M z_{i,t,f}
\]

### After
\[
Q^{E,s}_{i,t}
\ge
Q^{en,min}_{i,f}-\overline Q^E_i(1-z^s_{i,t,f}),
\qquad \forall i,t,f,s
\]
\[
Q^{E,s}_{i,t}
\le
Q^{en,max}_{i,f}+\overline Q^E_i(1-z^s_{i,t,f}),
\qquad \forall i,t,f,s
\]
\[
Q^{AS,s}_{i,t,f}
\le
\overline R_{i,f}\,z^s_{i,t,f},
\qquad \forall i,t,f,s
\]

**Causal logic:**  
This change preserves the original binary enablement logic but replaces an excessively loose generic Big-M with exact physical limits:
- output-relaxation bound uses \(\overline Q^E_i\),
- FCAS activation bound uses \(\overline R_{i,f}\).

Expected effect: better LP relaxation, cleaner binding diagnostics, and stronger numerical robustness.

---

## (RC23) Response-time-implied ramp capability constraints  
**Unchanged logic, scenario-indexed**
\[
Q^{AS,s}_{i,t,f}\le R^{up}_i\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{raise}},\ s
\]
\[
Q^{AS,s}_{i,t,f}\le R^{dn}_i\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{\text{lower}},\ s
\]

---

# 5.5 Co-optimisation capacity sharing constraints

## (RC24) Raise FCAS headroom constraint  
**Unchanged logic, scenario-indexed**
\[
Q^{E,s}_{i,t}
+
\sum_{f\in\mathcal F^{\text{raise}}} Q^{AS,s}_{i,t,f}
\le
\overline Q^E_i\,u^s_{i,t},
\qquad \forall i,t,s
\]

## (RC25) Lower FCAS footroom constraint  
**Unchanged logic, scenario-indexed**
\[
Q^{E,s}_{i,t}
-
\sum_{f\in\mathcal F^{\text{lower}}} Q^{AS,s}_{i,t,f}
\ge
\underline Q^E_i\,u^s_{i,t},
\qquad \forall i,t,s
\]

---

# 5.6 PWL variable cost approximation

**Unchanged formulation, scenario-indexed**

Breakpoints remain:
\[
x^k_i=\frac{k}{K}\overline Q^E_i,\qquad k=0,1,\dots,K
\]
\[
y^k_i
=
\Delta t\left[
\frac{c^{\text{fuel}}_i}{LF_i}
\left(a_i x^k_i+b_i(x^k_i)^2+c_i(x^k_i)^3\right)
+
c^{VOC}_i x^k_i
\right]
\]

For each scenario:
\[
C^{\text{var,PWL},s}_{i,t}
=
\text{PWL}\!\left(Q^{E,s}_{i,t};\{x^k_i,y^k_i\}_{k=0}^K\right),
\qquad \forall i,t,s
\]

---

# 6. New attribution layer outside the optimizer

This section is a **new process layer**, not a replacement of the optimization model.

## 6.1 Purpose  
**Source:** **[Rec 1]**

The original strategy had no successful attribution outputs.  
The refined strategy therefore adds a formal mechanism to compare:

- the strategy solved under predicted inputs
- the strategy solved under actual realized inputs

so that sensitivity can be diagnosed at the constraint and decision levels.

---

## 6.2 Paired-run solves

Define:

### Predicted-input solve
\[
x^{pred}=\arg\max \Pi(x;P^{pred})
\]

### Actual-input solve
\[
x^{act}=\arg\max \Pi(x;P^{act})
\]

Here \(x\) denotes the full decision vector of the scenario-based bidding model or, during initial governance rollout, of the production bidding model under the relevant input set.

---

## 6.3 Constraint-level attribution metrics  
**Source:** **[Rec 1]**

For each tracked constraint \(c\), compute slack in the predicted and actual solve states:
\[
slack_c^{pred},\qquad slack_c^{act}
\]

### Slack shift
\[
\Delta slack_c = slack_c^{act}-slack_c^{pred}
\]

### Binding-status change
With tolerance \(\varepsilon^{bind}=10^{-4}\):
\[
Bind_c^{pred}=\mathbf 1(slack_c^{pred}\le \varepsilon^{bind})
\]
\[
Bind_c^{act}=\mathbf 1(slack_c^{act}\le \varepsilon^{bind})
\]
\[
\Delta bind_c = Bind_c^{act}-Bind_c^{pred}
\]

### Composite sensitivity score
\[
Score_c
=
w_1\cdot \text{BindFlipRate}_c
+
w_2\cdot \text{NormSlackShift}_c
+
w_3\cdot \text{DecisionImpactShare}_c
\]

The refined governance process reports:
- top 20 constraints by \(Score_c\)
- rankings by family \(C3\), \(C15/C16\), \(C22\), \(C24/C25\), \(C27/C28\)

---

## 6.4 Decision-level attribution metrics  
**Source:** **[Rec 1]**

For all \(i,t,f\) as applicable, compute:
\[
\Delta Q^E_{i,t}=Q^{E,act}_{i,t}-Q^{E,pred}_{i,t}
\]
\[
\Delta Q^{AS}_{i,t,f}=Q^{AS,act}_{i,t,f}-Q^{AS,pred}_{i,t,f}
\]
\[
\Delta u_{i,t}=u^{act}_{i,t}-u^{pred}_{i,t}
\]
\[
\Delta v_{i,t}=v^{act}_{i,t}-v^{pred}_{i,t}
\]
\[
\Delta w_{i,t}=w^{act}_{i,t}-w^{pred}_{i,t}
\]

These metrics identify how forecast error propagates into:
- dispatch changes
- FCAS enablement changes
- commitment changes

---

## 6.5 Objective-component attribution  
**Source:** **[Rec 1]**

The refined process must also compare the objective by component:

- energy revenue delta
- FCAS revenue delta
- variable cost delta
- startup cost delta
- total profit delta

For any component \(g\):
\[
\Delta \Pi_g = \Pi_g^{act}-\Pi_g^{pred}
\]

This creates causal traceability from forecast/input error to profit impact.

---

## 6.6 What remains unchanged operationally

The attribution layer is **diagnostic and governance logic**.  
It does **not** alter the physical feasibility constraints or bidding economics directly. Its role is to make future tuning evidence-based.

---

# 7. Comparative explanation: before vs after

## 7.1 Forecast-input structure

### Before
Single-path deterministic optimization:
\[
\max \Pi(x;\hat P^E,\hat P^{AS})
\]

### After
Scenario-based expected-value optimization:
\[
\max \sum_{s\in\mathcal S}\pi_s \Pi^s
\]

**Source:** **[Rec 3]**

**Why changed:**  
The recommendation identifies the deterministic forecast-clearing structure as a likely source of forecast sensitivity because binary acceptance can flip abruptly when price forecasts are wrong.

**Expected effect:**  
Reduce dependence on one forecast path and make bids more robust across plausible price realizations.

---

## 7.2 Bid decisions vs operating decisions

### Before
All decisions effectively optimized under one forecast trajectory.

### After
- bid prices remain **common across scenarios**
- acceptance, dispatch, FCAS, and commitment become **scenario-dependent**

**Source:** **[Rec 3]**

**Why changed:**  
This creates a proper two-stage stochastic structure: bids are submitted before uncertainty resolves; operations vary with scenario outcomes.

**Expected effect:**  
Improve realism and robustness of bidding decisions.

---

## 7.3 Big-M coefficients

### Before
A single loose constant:
\[
M=10^6
\]

### After
Family-specific bounds:
\[
M^{\text{load}}_{i,t,s},\quad
M^{\text{off}}_{i,t,s},\quad
M^{AS}_{t,f,s},\quad
M^{\text{en}}_i=\overline Q^E_i,\quad
M^{\text{resp}}_{i,f}=\overline R_{i,f}
\]

**Source:** **[Rec 2]**

**Why changed:**  
The report states that \(10^6\) is far larger than any actual market or physical bound, weakening numerical robustness and future attribution quality.

**Expected effect:**  
- tighter LP relaxation
- fewer spurious near-binding states
- cleaner diagnostic interpretation
- improved solve stability

---

## 7.4 Attribution capability

### Before
No formal attribution equations, no paired-run analysis, no slack/binding/deviation reporting.

### After
A predicted-vs-actual attribution architecture with:
- paired solves
- slack comparison
- binding-flip tracking
- decision deltas
- objective-component deltas
- ranked sensitivity scores

**Source:** **[Rec 1]**

**Why changed:**  
The recommendation report explicitly states: “No successful attribution results are available.” Without this layer, sensitivity cannot be diagnosed or prioritized.

**Expected effect:**  
Turn the optimizer into a traceable decision system and enable evidence-based future refinement.

---

# 8. Complete refined decision flow

## Step 1: Scenario construction  
**[Rec 3]**
Build scenario set \(\mathcal S\) with probabilities \(\pi_s\), including:
- low-price energy case
- base case
- high-price energy case
- two FCAS stress cases

---

## Step 2: Solve the scenario-based bidding optimization  
Choose common bid prices:
\[
p^{\text{load}}_{i,p},\quad p^{\text{off}}_{i,p},\quad p^{AS}_{i,q,f}
\]
and scenario-dependent acceptance/dispatch/FCAS/commitment variables to maximize:
\[
\sum_{s\in\mathcal S}\pi_s\Pi^s
\]
subject to all refined constraints above.

---

## Step 3: Submit first-stage bid decisions  
The executable market-facing strategy is the common first-stage bid stack:
- energy load-up bands
- energy load-down bands
- FCAS enablement bands

---

## Step 4: Run predicted-vs-actual attribution after outcomes are observed  
**[Rec 1]**
Solve paired instances under predicted and actual inputs, then compute:
- \(\Delta slack_c\)
- \(\Delta bind_c\)
- \(\Delta Q^E\), \(\Delta Q^{AS}\), \(\Delta u,\Delta v,\Delta w\)
- component profit deltas
- top-ranked sensitive constraints and families

---

## Step 5: Monitor model-governance outputs  
**[Rec 1], [Rec 2]**
Track:
- attribution run success rate
- valid slack/binding coverage
- family sensitivity rankings
- forecast vs realized profit gap
- dispatch and FCAS deviations
- runtime, node count, and MIP gap

---

# 9. Final concise statement of the refined strategy

The refined Bayswater strategy is a **multi-unit joint energy-and-FCAS bidding model** in which:

1. **Bid prices are chosen once for the day and shared across all scenarios**  
   (**[Rec 3]**)

2. **Dispatch, FCAS enablement, and commitment are optimized separately for each price scenario** under the same submitted bids  
   (**[Rec 3]**)

3. **Expected profit across scenarios** is maximized:
\[
\max \sum_{s\in\mathcal S}\pi_s\Pi^s
\]
with initial downside-risk weight set to zero  
   (**[Rec 3]**)

4. **All original physical, commitment, FCAS, and co-optimization logic remains unchanged in substance**, but is enforced scenario by scenario

5. **All generic Big-M constants are replaced by tight market- and plant-based bounds** by constraint family  
   (**[Rec 2]**)

6. **A formal predicted-vs-actual attribution layer is added** to compare solve states, identify binding flips, quantify decision changes, and rank sensitive constraints  
   (**[Rec 1]**)

This is the complete refined strategy consistent with the recommendation report, with no extra structural changes beyond those explicitly recommended.

If you want, I can next rewrite this into a **clean “final model specification” format** with only equations and definitions, or into a **“before/after delta table”** by constraint family.
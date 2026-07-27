Below is the refined strategy logic that incorporates **only** the changes explicitly supported by the recommendation report. I separate the strategy into:

1. **Production decision model (unchanged core optimization unless explicitly modified)**  
2. **New attribution-analysis layer** added by **Rec 1** and **Rec 2**  
3. **Rolling empirical calibration layer** added by **Rec 3**  

This keeps the original **point-forecast-based optimization form** unchanged in the dispatch core, as required.

---

# Refined Strategy Logic

## A. What changes and what remains unchanged

## A.1 Unchanged core trading form
**Unchanged:** The core dispatch model remains a **rolling-horizon deterministic optimization using point forecasts**:
- energy price point forecast \(\hat P_t^E\),
- FCAS price point forecasts \(\hat P^{AS}_{f,t}\),
- rolling solve over \(t=\tau,\dots,48\),
- implementation of only the first-interval decision.

**Unchanged:** The production decisions remain:
- commitment \(u_{i,t},v_{i,t},w_{i,t}\),
- energy dispatch \(Q^E_{i,t}\),
- self-dispatch \(Q^{self}_{i,t}\),
- FCAS band quantities \(q^{AS}_{i,t,q,f}\),
- FCAS totals \(Q^{AS}_{i,t,f}\),
- FCAS enablement binaries \(z_{i,t,f}\).

**Unchanged:** Core physical constraints (C1)–(C20) remain in force unless noted below.

---

## A.2 Supported modifications
The report supports three modifications:

- **[Rec 1]** Add a formal **predicted-vs-actual attribution instrumentation layer** with solve-state export and scenario comparison.
- **[Rec 2]** Add a **fixed-LP re-solve** after the MILP solve for economically interpretable dual extraction.
- **[Rec 3]** Keep the existing robustness formulas but replace static defaults with **rolling empirical calibration** once attribution data is available.

No other structural changes are introduced.

---

# B. Updated symbol definitions

## B.1 Sets and indices

All original sets and indices are **unchanged**, and the following are added.

### New scenario set for attribution analysis  **[Rec 1]**
- \(\mathcal S=\{\mathrm{pred},\mathrm{act}\}\): paired attribution scenarios.
  - \(\mathrm{pred}\): solve under predicted inputs \(\hat \xi\),
  - \(\mathrm{act}\): solve under realized/actual inputs \(\xi^{real}\).

### New tracked-row index set  **[Rec 1]**
- \(\mathcal J\): set of tracked rows/constraint instances used in attribution reporting.  
  This is a reporting index spanning the constraint families C1–C20 at row level.

---

## B.2 Production optimization variables

All production decision variables are **unchanged**:

- \(Q^E_{i,t}\ge 0\)
- \(Q^{self}_{i,t}\ge 0\)
- \(u_{i,t}\in\{0,1\}\)
- \(v_{i,t}\in\{0,1\}\)
- \(w_{i,t}\in\{0,1\}\)
- \(q^{AS}_{i,t,q,f}\in\mathbb Z_+\)
- \(Q^{AS}_{i,t,f}\ge 0\)
- \(z_{i,t,f}\in\{0,1\}\)
- \(C^{var,PWL}_{i,t}\)

---

## B.3 New attribution-analysis variables and diagnostic quantities

These are not new production decisions; they are analysis outputs or analysis-stage variables.

### Paired scenario optimal solutions  **[Rec 1]**
For each scenario \(s\in\mathcal S\):
- \(x^s\): shorthand for the full primal solution vector of the core optimization under scenario \(s\).

Defined by:
\[
x^{\mathrm{pred}}=\arg\max \Pi(x;\hat \xi),
\qquad
x^{\mathrm{act}}=\arg\max \Pi(x;\xi^{real}).
\]

Here:
- \(\hat \xi\): predicted input data snapshot,
- \(\xi^{real}\): actual/realized input data snapshot aligned to the same decision state.

### Row diagnostics by scenario  **[Rec 1]**
For each tracked row \(j\in\mathcal J\), interval \(t\), and scenario \(s\in\mathcal S\):
- \(slack^s_{j,t}\): row slack,
- \(bind^s_{j,t}\in\{0,1\}\): row binding flag,
- \(\pi^s_{j,t}\): row dual multiplier, taken from the fixed-LP analysis solve defined later in Section E.

Binding flag definition:
\[
bind^s_{j,t}=\mathbf 1\{slack^s_{j,t}\le \epsilon^{bind}\}.
\]

### Scenario-difference diagnostics  **[Rec 1]**
For each tracked row \(j,t\):
\[
\Delta slack_{j,t}=slack^{\mathrm{act}}_{j,t}-slack^{\mathrm{pred}}_{j,t},
\]
\[
\Delta bind_{j,t}=bind^{\mathrm{act}}_{j,t}-bind^{\mathrm{pred}}_{j,t},
\]
\[
\Delta \pi_{j,t}=\pi^{\mathrm{act}}_{j,t}-\pi^{\mathrm{pred}}_{j,t}.
\]

### Decision-change diagnostics  **[Rec 1]**
Let \(x_{j,t}^{comp,s}\) denote a tracked decision component associated with row family \(j\) in interval \(t\). Then define a generic decision-shift measure:
\[
\Delta dec_{j,t}=D\!\left(x_{j,t}^{comp,\mathrm{act}},x_{j,t}^{comp,\mathrm{pred}}\right),
\]
where \(D(\cdot,\cdot)\) is the chosen absolute or norm-based deviation metric used consistently in attribution reporting.

### Sensitivity score  **[Rec 1]**
For each tracked row \(j\), define an aggregate attribution score:
\[
Score_j
=
\omega^{dual} S_j^{dual}
+\omega^{bind} S_j^{bind}
+\omega^{dec} S_j^{dec},
\]
where:
- \(S_j^{dual}\): normalized summary of \(|\Delta \pi_{j,t}|\) across \(t\),
- \(S_j^{bind}\): normalized summary of \(|\Delta bind_{j,t}|\) across \(t\),
- \(S_j^{dec}\): normalized summary of \(\Delta dec_{j,t}\) across \(t\),
- \((\omega^{dual},\omega^{bind},\omega^{dec})\) are attribution score weights.

Recommended values from **[Rec 1]**:
\[
(\omega^{dual},\omega^{bind},\omega^{dec})=(0.4,0.3,0.3).
\]

---

## B.4 New fixed-LP analysis quantities

### Fixed-LP scenario solution  **[Rec 2]**
For each scenario \(s\in\mathcal S\), after solving the MILP and obtaining incumbent integer values
\[
(u^{s*},v^{s*},w^{s*},z^{s*},q^{AS,s*}),
\]
solve a continuous fixed-LP model with:
\[
u=u^{s*},\quad v=v^{s*},\quad w=w^{s*},\quad z=z^{s*},\quad q^{AS}=q^{AS,s*}.
\]

Let the resulting LP duals and slacks be denoted by:
- \(\pi^{s,fix}_{j,t}\),
- \(slack^{s,fix}_{j,t}\),
- \(bind^{s,fix}_{j,t}\).

**Updated interpretation:** the row duals used in attribution are:
\[
\pi^s_{j,t}\equiv \pi^{s,fix}_{j,t},
\qquad
slack^s_{j,t}\equiv slack^{s,fix}_{j,t},
\qquad
bind^s_{j,t}\equiv bind^{s,fix}_{j,t}.
\]

This is the key diagnostic modification from **[Rec 2]**.

---

## B.5 Parameters

All original production parameters are **unchanged**, except that some robustness parameters are no longer treated as fixed defaults and are instead calibrated from rolling data once the attribution pipeline is operational.

### New attribution parameters  **[Rec 1]**
- \(\epsilon^{bind}>0\): binding tolerance for row classification.  
  Recommended value:
  \[
  \epsilon^{bind}=10^{-6}.
  \]

- \(\omega^{dual},\omega^{bind},\omega^{dec}\): sensitivity-score weights.  
  Recommended values:
  \[
  \omega^{dual}=0.4,\qquad \omega^{bind}=0.3,\qquad \omega^{dec}=0.3.
  \]

- \(A^{on}\in\{0,1\}\): indicator that attribution mode is enabled.  
  Recommended operational setting:
  \[
  A^{on}=1.
  \]

- \(D^{save}\in\{0,1\}\): indicator that diagnostics are saved/exported.  
  Recommended operational setting:
  \[
  D^{save}=1.
  \]

### New fixed-LP analysis parameters  **[Rec 2]**
- \(\epsilon^{dual}>0\): numerical tolerance for valid dual extraction.  
  Recommended value:
  \[
  \epsilon^{dual}=10^{-7}.
  \]

- \(L^{fix}\in\{0,1\}\): indicator that fixed-LP re-solve is performed.  
  Recommended setting:
  \[
  L^{fix}=1.
  \]

- \(R^{AS}\in\{0,1\}\): indicator that FCAS band quantities may be relaxed to continuous values in analysis mode only.  
  Recommended setting:
  \[
  R^{AS}=1.
  \]

### Updated robustness-control parameters  **[Rec 3]**
The structural roles of the following parameters are **unchanged**, but their values are now calibrated from rolling data rather than held at static defaults once attribution data quality is validated:
- \(\beta^E\),
- \(\sigma^E\),
- \(\lambda^E\),
- \(m^E\),
- \(\rho_i^{up}\),
- \(\rho_i^{dn}\),
- \(m^{en}_{i,f}\).

---

# C. Updated objective function

## C.1 Production objective
The production objective remains **unchanged in structure**:

\[
\max \Pi^{rob}_\tau=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\tilde P_t^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg].
\]

**Unchanged:** FCAS revenue term, variable cost term, and startup cost term.

## C.2 Updated robust energy valuation parameterization  **[Rec 3]**
The formula remains **unchanged in form**:
\[
\tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E.
\]

**Changed only in parameter sourcing:**  
Previously, \(\beta^E,\lambda^E,\sigma^E,m^E\) were static defaults.  
Now, after calibration is activated, they are rolling empirical estimates.

Recommended calibration formulas from **[Rec 3]**:
\[
\beta^E \leftarrow \operatorname{median}(P^{real}-\hat P),
\]
\[
\sigma^E \leftarrow \sqrt{\operatorname{mean}\!\left((P^{real}-\hat P)^2\right)},
\]
\[
\lambda^E \leftarrow \arg\max_{\lambda\in\Lambda}
\left(
\text{BacktestProfit}(\lambda)-\eta\cdot \text{BreachCount}(\lambda)
\right),
\]
where
\[
\Lambda=\{0.25,0.50,0.75,1.00\}.
\]

Also, per **[Rec 3]**:
\[
m^E \leftarrow \text{quantile}_{\alpha_m}\big(|P^{real}-\hat P|\big),
\qquad \alpha_m \in [0.50,0.70].
\]

**Causal logic:**  
- Why modified: static conservatism defaults were not empirically aligned with realized forecast error.  
- What changed: only the coefficient estimation method changed, not the objective form.  
- Expected effect: reduce unnecessary conservatism when defaults are too tight, or strengthen protection where defaults are too loose.

---

# D. Updated constraint set

## D.1 Core production constraints
Constraints **(C1)–(C20)** remain **unchanged in mathematical structure** for the production solve.

That is:

- Energy dispatch bounds (C1)–(C2): **unchanged**
- Ramp constraints (C3)–(C4): **unchanged in form**
- Unit commitment constraints (C5)–(C9): **unchanged**
- FCAS aggregation and ordering (C10)–(C11): **unchanged**
- FCAS technical feasibility (C12)–(C15): **unchanged in form**
- FCAS response-time constraints (C16)–(C17): **unchanged**
- Energy–FCAS sharing constraints (C18)–(C19): **unchanged**
- PWL variable cost (C20): **unchanged**

## D.2 Updated parameterization inside existing constraints  **[Rec 3]**

### Ramp constraints
The formulas remain:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho_i^{up})R_i^{up}\cdot 30,
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho_i^{dn})R_i^{dn}\cdot 30.
\]

**Changed only in parameter sourcing:** \(\rho_i^{up},\rho_i^{dn}\) become rolling calibrated unit-specific margins rather than fixed defaults.

Recommended calibration rule from **[Rec 3]**:
\[
\rho_i^{up},\rho_i^{dn}\leftarrow \text{unit-specific quantile margins},
\]
with search range
\[
\rho_i^{up},\rho_i^{dn}\in [0.05,0.15].
\]

### FCAS enablement upper-limit derating
The formula remains:
\[
Q^E_{i,t}\le Q^{en,max}_{i,f}-m^{en}_{i,f}+M(1-z_{i,t,f}).
\]

**Changed only in parameter sourcing:** \(m^{en}_{i,f}\) becomes a rolling calibrated service/unit-specific breach-quantile margin rather than a static \(10/15\) MW default.

Recommended range from **[Rec 3]**:
\[
m^{en}_{i,f}\in [5,20]\ \text{MW}.
\]

**Causal logic for both updates:**  
- Why modified: the robustness levers already exist, but static values can be misaligned with true forecast-error and feasibility-breach patterns.  
- What changed: coefficient calibration, not model structure.  
- Expected effect: lower frequency of unnecessary binding when margins are too large, while preserving robustness where breaches are empirically likely.

---

# E. New attribution-analysis layer

This is a **new complete layer outside the production objective/constraints**, introduced by **[Rec 1]** and **[Rec 2]**. It does not replace the dispatch optimization; it instruments and diagnoses it.

## E.1 Paired predicted-vs-actual solve design  **[Rec 1]**

At each decision epoch \(\tau\), in addition to the production solve used for execution, construct a paired attribution comparison on the same inherited state and same model structure.

### Predicted-input solve
\[
x^{\mathrm{pred}}=\arg\max \Pi(x;\hat \xi).
\]

### Actual-input solve
\[
x^{\mathrm{act}}=\arg\max \Pi(x;\xi^{real}).
\]

Here:
- both solves use the same starting commitment/state carried into epoch \(\tau\),
- only the input snapshot differs,
- \(\hat \xi\) contains predicted prices and associated predicted inputs,
- \(\xi^{real}\) contains realized prices and aligned actual inputs for attribution comparison.

**Changed from before:**  
Previously there was no paired-scenario layer.  
Now every attribution-enabled epoch compares predicted and actual solves on the same decision state.

---

## E.2 Row-level diagnostic extraction  **[Rec 1]**

For every tracked row \(j,t\), compute:
\[
\Delta slack_{j,t}=slack^{\mathrm{act}}_{j,t}-slack^{\mathrm{pred}}_{j,t},
\]
\[
\Delta bind_{j,t}=\mathbf 1\{slack^{\mathrm{act}}_{j,t}\le \epsilon^{bind}\}
-\mathbf 1\{slack^{\mathrm{pred}}_{j,t}\le \epsilon^{bind}\},
\]
\[
\Delta \pi_{j,t}=\pi^{\mathrm{act}}_{j,t}-\pi^{\mathrm{pred}}_{j,t}.
\]

These diagnostics must be available for the tracked constraint families, covering the model rows associated with:
- C1–C20, and
- objective-component decomposition.

**Changed from before:**  
Previously only primal solution outputs were retained.  
Now the strategy explicitly requires export of:
- row slack,
- row binding status,
- row duals,
- objective-component decomposition,
- scenario metadata linking predicted and actual solves.

---

## E.3 Sensitivity scoring and ranking  **[Rec 1]**

For each tracked row family or row \(j\), compute:
\[
Score_j
=
0.4\, S_j^{dual}
+0.3\, S_j^{bind}
+0.3\, S_j^{dec}.
\]

This score is used only for diagnosis, ranking, and subsequent parameter calibration; it is **not** added to the production objective.

**Unchanged in dispatch logic:** execution still follows the production optimization.  
**Changed in governance logic:** robustness changes must now be supported by measured attribution evidence rather than heuristics.

---

# F. New fixed-LP dual extraction layer

This is the structural addition required by **[Rec 2]**.

## F.1 MILP solve remains the production solve
**Unchanged:** The dispatch decision is still obtained from the original MILP.

## F.2 Fixed-LP re-solve after each scenario MILP  **[Rec 2]**
After obtaining a scenario-optimal incumbent \(x^{s*}\) from the MILP, fix all integer variables:
\[
u=u^{s*},\qquad
v=v^{s*},\qquad
w=w^{s*},\qquad
z=z^{s*},\qquad
q^{AS}=q^{AS,s*}.
\]

Then re-solve the resulting LP to obtain:
\[
\pi^{s,fix}_{j,t},\quad slack^{s,fix}_{j,t},\quad bind^{s,fix}_{j,t}.
\]

These LP diagnostics are the economically interpretable dual inputs used in the attribution layer.

**Changed from before:**  
Previously there was no post-optimal LP analysis pass.  
Now dual-based attribution is computed from the fixed-LP model, not from the MILP directly.

## F.3 Optional analysis-only FCAS relaxation  **[Rec 2]**
In attribution mode only, if integer MW granularity in FCAS bands is not needed for diagnostics, the analysis model may use:
\[
q^{AS}_{i,t,q,f}\in \mathbb R_+
\]
instead of
\[
q^{AS}_{i,t,q,f}\in \mathbb Z_+.
\]

**Important minimal-change note:**  
This relaxation is **analysis-only** and optional.  
The production optimization remains unchanged unless analysis mode is explicitly invoked.

**Causal logic:**  
- Why modified: MILP-only workflow does not provide reliable row duals for attribution.  
- What changed: add a local continuous sensitivity pass after the MILP incumbent is fixed.  
- Expected effect: non-null dual diagnostics become available for most continuous rows, enabling sensitivity ranking.

---

# G. Rolling empirical calibration layer

This is the Type A tuning change from **[Rec 3]**. The model structure remains intact.

## G.1 Calibration timing dependency  **[Rec 3]**
Calibration is activated **after** attribution data from **[Rec 1]–[Rec 2]** is validated.  
This dependency is explicit in the recommendation report.

So the production strategy becomes:

1. Run the rolling optimization and attribution instrumentation.
2. Collect paired predicted-vs-actual diagnostics.
3. Extract valid fixed-LP duals and binding changes.
4. Use that evidence to recalibrate robustness coefficients.
5. Feed calibrated coefficients into subsequent production solves.

## G.2 Calibrated robustness parameters  **[Rec 3]**

### Energy valuation controls
Retain:
\[
\tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E.
\]

Update coefficients from rolling data:
\[
\beta^E \leftarrow \operatorname{median}(P^{real}-\hat P),
\]
\[
\sigma^E \leftarrow \sqrt{\operatorname{mean}((P^{real}-\hat P)^2)},
\]
\[
\lambda^E \leftarrow \arg\max_{\lambda\in\{0.25,0.50,0.75,1.00\}}
\left(
\text{BacktestProfit}(\lambda)-\eta\cdot\text{RobustnessBreaches}(\lambda)
\right),
\]
\[
m^E \leftarrow \text{quantile}_{\alpha_m}\big(|P^{real}-\hat P|\big),\qquad \alpha_m\in[0.50,0.70].
\]

### Ramp safety margins
\[
\rho_i^{up},\rho_i^{dn}\leftarrow \text{unit-specific quantile margins},\qquad
\rho_i^{up},\rho_i^{dn}\in[0.05,0.15].
\]

### FCAS enablement derating
\[
m^{en}_{i,f}\leftarrow \text{service-specific breach-quantile margin},\qquad
m^{en}_{i,f}\in[5,20]\text{ MW}.
\]

**Unchanged:** the optimization still consumes point forecasts and the same formulas.  
**Changed:** the parameter values are now empirically refreshed rather than hard-coded.

---

# H. Complete executable decision flow

This section integrates the unchanged production logic with the new analysis and calibration layers.

## H.1 At each rolling epoch \(\tau\)

### Step 1: carry forward system state
Observe inherited unit state and all required inputs.

**Unchanged:** this was already part of the rolling-horizon strategy.

### Step 2: production solve for executable decision
Solve the original rolling-horizon point-forecast MILP over \(t=\tau,\dots,48\):
- variables: unchanged,
- constraints (C1)–(C20): unchanged in form,
- objective: unchanged in form, using current robustness parameters.

Implement only the first-interval decision.

**Unchanged:** this remains the execution mechanism.

### Step 3: predicted-vs-actual attribution run  **[Rec 1]**
If attribution is enabled, solve:
\[
x^{\mathrm{pred}}=\arg\max \Pi(x;\hat \xi),\qquad
x^{\mathrm{act}}=\arg\max \Pi(x;\xi^{real}),
\]
with aligned initial state.

### Step 4: fixed-LP re-solve for each scenario  **[Rec 2]**
For each \(s\in\{\mathrm{pred},\mathrm{act}\}\):
1. solve the scenario MILP,
2. fix integer variables at the incumbent,
3. re-solve the fixed LP,
4. extract \(\pi^s_{j,t},slack^s_{j,t},bind^s_{j,t}\).

### Step 5: compute attribution diagnostics  **[Rec 1]**
For every tracked row \(j,t\), compute:
\[
\Delta slack_{j,t},\quad \Delta bind_{j,t},\quad \Delta \pi_{j,t},
\]
and aggregate to:
\[
Score_j=0.4S_j^{dual}+0.3S_j^{bind}+0.3S_j^{dec}.
\]

### Step 6: export solve-state diagnostics  **[Rec 1]**
Store:
- scenario metadata,
- objective-component decomposition,
- row-level slacks,
- binding flags,
- fixed-LP duals,
- decision-change diagnostics,
- sensitivity scores.

### Step 7: periodic recalibration of robustness coefficients  **[Rec 3]**
On the defined rolling calibration schedule, update:
\[
(\beta^E,\lambda^E,\sigma^E,m^E,\rho_i^{up},\rho_i^{dn},m^{en}_{i,f})
\]
using historical forecast errors and attribution evidence.

Then use the calibrated values in future production solves.

---

# I. Comparative explanation: before vs after

## I.1 Recommendation [Rec 1]: Attribution instrumentation and solve-state export

### Before
- The strategy solved the rolling optimization and returned only primal production outputs.
- There was no formal paired predicted-vs-actual comparison.
- There was no row-level export of slack, binding flags, duals, or objective decomposition.

### After
- A new attribution layer compares:
  \[
  x^{\mathrm{pred}}=\arg\max \Pi(x;\hat\xi),\qquad
  x^{\mathrm{act}}=\arg\max \Pi(x;\xi^{real}).
  \]
- For each tracked row:
  \[
  \Delta slack_{j,t},\ \Delta bind_{j,t},\ \Delta \pi_{j,t}
  \]
  are computed.
- Sensitivity scores are formed and exported.

### Why
Because the report identified a complete lack of usable attribution evidence.

### Expected effect
- successful attribution runs increase from zero to nonzero,
- sensitivity ranking becomes possible,
- robustness tuning becomes evidence-based.

---

## I.2 Recommendation [Rec 2]: Fixed-LP re-solve for dual extraction

### Before
- The workflow was MILP-only.
- Dual-based diagnostics required for attribution were not available in a usable form.

### After
- Each scenario MILP is followed by a fixed-LP re-solve:
  \[
  u=u^*,\ v=v^*,\ w=w^*,\ z=z^*,\ q^{AS}=q^{AS*}.
  \]
- Duals, slacks, and binding flags are extracted from that LP.

### Why
Because dual-based sensitivity analysis is structurally unavailable from the integer regime alone.

### Expected effect
- row duals become available for most continuous constraints,
- dual-change metrics become non-null,
- sensitivity attribution becomes economically interpretable.

---

## I.3 Recommendation [Rec 3]: Rolling empirical calibration of robustness controls

### Before
- The strategy used static defaults such as:
  \[
  \beta^E=34.90,\ \lambda^E=0.5,\ \sigma^E=44.27,\ m^E=10,
  \]
  \[
  \rho_i^{up}=\rho_i^{dn}=0.10,\qquad
  m^{en}_{i,f}=10/15.
  \]

### After
- The same formulas remain:
  \[
  \tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E,
  \]
  \[
  Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho_i^{up})R_i^{up}\cdot 30,
  \]
  \[
  Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho_i^{dn})R_i^{dn}\cdot 30,
  \]
  \[
  Q^E_{i,t}\le Q^{en,max}_{i,f}-m^{en}_{i,f}+M(1-z_{i,t,f}),
  \]
  but the parameter values are updated from rolling data and attribution evidence.

### Why
Because the structural robustness levers already exist; the weakness is that their values are static and not empirically calibrated.

### Expected effect
- lower risk of over-conservative profit sacrifice,
- lower risk of under-conservative fragility,
- more justified tradeoff between profit and robustness.

---

# J. Final refined strategy summary

The refined strategy is a **rolling-horizon point-forecast co-optimization for energy and FCAS whose production MILP remains structurally unchanged**, except that its robustness coefficients are eventually fed by a rolling empirical calibration process. The major enhancement is the addition of a **diagnostic attribution architecture**:

1. solve the production MILP as before,
2. run paired predicted-vs-actual solves,
3. perform a fixed-LP re-solve after each MILP,
4. extract row-level slacks, binding changes, and duals,
5. rank forecast-sensitive constraints/objective terms,
6. use that evidence to calibrate the existing robustness parameters \((\beta^E,\lambda^E,\sigma^E,m^E,\rho_i^{up},\rho_i^{dn},m^{en}_{i,f})\).

Thus:

- **Core optimization form:** unchanged  
- **Objective structure:** unchanged  
- **Constraint structure:** unchanged  
- **New additions:** attribution layer, fixed-LP diagnostic layer, rolling parameter calibration layer

All of these changes are directly traceable to:
- **[Rec 1]** predicted-vs-actual attribution instrumentation,
- **[Rec 2]** fixed-LP dual extraction,
- **[Rec 3]** empirical calibration of existing robustness controls.
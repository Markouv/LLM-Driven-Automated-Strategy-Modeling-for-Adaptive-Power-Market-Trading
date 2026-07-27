Below is the refined strategy logic, modified only where required by the recommendation report. I explicitly mark each change with its source recommendation ID and state all unchanged components as unchanged.

---

# Refined Rolling-Horizon Joint Energy–FCAS Strategy

## 1. Scope of refinement

The current strategy uses a **point forecast** for energy and FCAS prices. This forecast-input form is **kept unchanged at the top level** for the fallback and control logic, per the current strategy structure.  
Following the recommendations:

- **[Rec 1]** adds an explicit forecast-quality regime switch and a formal fallback mode.
- **[Rec 2]** recalibrates the existing affine energy-price correction.
- **[Rec 3]** replaces binary energy gating with a scenario/CVaR energy valuation **only in usable-forecast periods**.

Thus, the refined strategy remains a rolling-horizon co-optimization model, but now has **two explicit operating regimes**:

1. **Fallback regime** for invalid energy forecasts: FCAS-led operation with energy locked to self-dispatch.
2. **Energy-active regime** for usable energy forecasts: scenario-based robust energy valuation with downside-risk control.

This preserves traceability and implements the dependency order required in the report: **Rec 1 as control layer, Rec 2 as calibration layer, Rec 3 as optimization layer when usable**.

---

# 2. Updated symbol definitions

## 2.1 Sets and indices

All original sets and indices are **unchanged**, except for the addition of an energy-scenario set required by **[Rec 3]**:

- \(\mathcal I=\{1,2,3,4\}\): set of generating units. **Unchanged**
- \(\mathcal T=\{1,\dots,48\}\): set of trading intervals. **Unchanged**
- \(\mathcal Q=\{1,\dots,10\}\): set of FCAS quantity bands. **Unchanged**
- \(\mathcal F\): set of FCAS services. **Unchanged**
- \(\mathcal F^{raise}\subseteq\mathcal F\): raise FCAS services. **Unchanged**
- \(\mathcal F^{lower}\subseteq\mathcal F\): lower FCAS services. **Unchanged**
- \(\mathcal P\): set of energy bid bands. **Unchanged**
- \(\Omega=\{1,\dots,S\}\): set of energy-price scenarios. **[Rec 3]**

Indices:
- \(i\in\mathcal I\), \(t\in\mathcal T\), \(q\in\mathcal Q\), \(f\in\mathcal F\), \(p\in\mathcal P\), \(k\): **unchanged**
- \(\omega\in\Omega\): energy scenario index. **[Rec 3]**
- \(\tau\in\mathcal T\): current rolling-horizon decision epoch. **Unchanged**

---

## 2.2 Optimization variables

### Continuous variables

The following original variables are **unchanged**:
- \(Q^E_{i,t}\ge 0\): energy dispatch quantity.
- \(Q^{self}_{i,t}\ge 0\): self-dispatch quantity.
- \(Q^{AS}_{i,t,f}\ge 0\): enabled FCAS quantity.
- \(C^{var,PWL}_{i,t}\): piecewise-linear variable production cost.
- \(s^{en,lb}_{i,t,f}\ge 0\): lower FCAS enablement slack.
- \(s^{en,ub}_{i,t,f}\ge 0\): upper FCAS enablement slack.
- \(r^{up,slack}_{i,t}\ge 0\): upward ramp slack.
- \(r^{dn,slack}_{i,t}\ge 0\): downward ramp slack.

New continuous variables introduced by **[Rec 3]**:
- \(\Pi_\omega\): total portfolio profit under energy-price scenario \(\omega\).
- \(\zeta\in\mathbb R\): CVaR auxiliary threshold variable.
- \(\xi_\omega\ge 0\): CVaR excess-loss variable for scenario \(\omega\).

### Integer and binary variables

All original binary/integer variables are **unchanged**:
- \(u_{i,t}\in\{0,1\}\)
- \(v_{i,t}\in\{0,1\}\)
- \(w_{i,t}\in\{0,1\}\)
- \(q^{AS}_{i,t,q,f}\in\mathbb Z_+\)
- \(z_{i,t,f}\in\{0,1\}\)

No new binary variables are required by the recommendations.

---

## 2.3 Intermediate variables / auxiliary expressions

### Energy forecast regime and corrected energy valuation

The original internal energy valuation
\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]
is **modified** by **[Rec 2]** through parameter recalibration, and its role in the strategy is **reorganized** by **[Rec 1]** and **[Rec 3]**.

Define the exogenous energy forecast usability indicator:
\[
g^E=
\begin{cases}
1, & \text{if the energy forecast grade is usable} \\
0, & \text{if the energy forecast grade is INVALID}
\end{cases}
\qquad \text{[Rec 1]}
\]

Usable grades are externally defined as:
\[
\mathcal G^{E,\text{use}}=\{\text{NORMAL},\text{GOOD}\}
\qquad \text{[Rec 1]}
\]

and
\[
g^E = \mathbf 1\{\,\text{forecast grade } \in \mathcal G^{E,\text{use}}\,\}.
\]

The affine-corrected point energy value becomes
\[
P_{t,\text{corr}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\qquad \text{[Rec 2]}
\]

with recalibrated parameters defined in Section 2.4.

### Scenario-based energy prices

For usable-forecast periods, define scenario energy prices:
\[
P_{t,\omega}^E,\qquad \omega\in\Omega
\qquad \text{[Rec 3]}
\]

These scenarios are centered on the corrected energy valuation logic from **[Rec 2]**, not on the stale uncorrected point forecast. This is required by the dependency notes in the report.

### Unchanged auxiliary expressions

The following are **unchanged**:
\[
\overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E
\]
\[
\overline R_i^{up,eff}=(1-\rho_i^{up})R_i^{up}\cdot 30
\]
\[
\overline R_i^{dn,eff}=(1-\rho_i^{dn})R_i^{dn}\cdot 30
\]
\[
Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}
\]
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}
\]
\[
C^{var,PWL}_{i,t}=\text{PWL}(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K)
\]
and the original \(M^{AS}_{i,f}\) definition is **unchanged**.

---

## 2.4 Known parameters

### Original parameters kept unchanged

All original technical, FCAS, ramp, commitment, and penalty parameters are **unchanged**, except where explicitly modified below.

### Parameters modified or newly introduced

#### A. Forecast regime control parameters — **[Rec 1]**
- \(g^E\in\{0,1\}\): exogenous forecast-quality regime indicator.
- \(\mathcal G^{E,\text{use}}\): set of usable energy forecast grades, recommended as
  \[
  \mathcal G^{E,\text{use}}=\{\text{NORMAL},\text{GOOD}\}.
  \]
- \(b^{fb}\in\{0,1\}\): fallback rule selector, where \(b^{fb}=1\) means fallback locks energy to self-dispatch. Recommended value:
  \[
  b^{fb}=1.
  \]
  This implements the report’s recommended hard fallback rule.

#### B. Recalibrated affine correction parameters — **[Rec 2]**
The original parameters \(\beta^E,\lambda^E,\sigma^E,m^E\) remain structurally present but are **recalibrated**.

Define rolling empirical statistics:
- \(\widehat{\text{MBE}}_{roll}^E\): rolling energy forecast mean bias error.
- \(\widehat{\sigma}_{roll}^E\): rolling energy forecast scale statistic.
- \(\alpha^E\ge 0\): scale-aversion coefficient.
- \(m^{E,\text{floor}}\ge 0\): fixed floor margin.

Recommended mapping:
\[
\beta^E=-\widehat{\text{MBE}}_{roll}^E,\qquad
\lambda^E=\alpha^E,\qquad
\sigma^E=\widehat{\sigma}_{roll}^E,\qquad
m^E=m^{E,\text{floor}}
\qquad \text{[Rec 2]}
\]

Recommended near-term calibration from the report:
\[
\widehat{\text{MBE}}_{roll}^E=116.23,\qquad
\widehat{\sigma}_{roll}^E=44.27,\qquad
\alpha^E=1.0,\qquad
m^{E,\text{floor}}=0.0
\]
so that
\[
P_{t,\text{corr}}^E \approx \hat P_t^E-116.23-1.0\times 44.27
\]
or, in the example fixed implementation suggested in the report,
\[
\beta^E=0,\quad \lambda^E=1.0,\quad \sigma^E=44.27,\quad m^E=72,
\]
which yields a net correction of approximately \(-116.27\).

#### C. Scenario/CVaR parameters — **[Rec 3]**
- \(P_{t,\omega}^E\): energy-price scenario value in interval \(t\), scenario \(\omega\).
- \(\pi_\omega\): probability of scenario \(\omega\), with
  \[
  \pi_\omega\ge 0,\qquad \sum_{\omega\in\Omega}\pi_\omega=1.
  \]
- \(\alpha^{CVaR}\in(0,1)\): CVaR confidence level, recommended
  \[
  \alpha^{CVaR}=0.90.
  \]
- \(\eta^{CVaR}\ge 0\): weight on downside-risk penalty, recommended
  \[
  \eta^{CVaR}=0.30.
  \]

Recommended minimal scenario design:
- \(S=3\) scenarios: downside, base, upside.
- probabilities:
  \[
  \pi=(0.25,\,0.50,\,0.25).
  \]

---

# 3. Updated objective function

## 3.1 Regime structure

The objective is now **regime-dependent**.

- If \(g^E=0\) (INVALID energy forecast), the strategy enters explicit fallback mode.  
- If \(g^E=1\) (usable energy forecast), the strategy uses robust scenario-based energy valuation.

This directly implements the control-layer change in **[Rec 1]** and the robust optimization change in **[Rec 3]**.

---

## 3.2 Fallback regime objective: \(g^E=0\) — **[Rec 1]**

When the forecast is INVALID, the energy arbitrage term is explicitly removed from the objective:

\[
\max \Pi^{FB}_\tau
\]

with
\[
\Pi^{FB}_\tau=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}
\left(
\kappa^{lb}_{i,f}s^{en,lb}_{i,t,f}
+
\kappa^{ub}_{i,f}s^{en,ub}_{i,t,f}
\right)
-\sum_{i\in\mathcal I}\sum_{t=\tau+1}^{48}
\left(
\kappa_i^{up}r^{up,slack}_{i,t}
+
\kappa_i^{dn}r^{dn,slack}_{i,t}
\right)
\]

### Difference from original
Previously, the energy term became zero only because \(\gamma^E=0\).  
Now, under **[Rec 1]**, the strategy explicitly defines this as a separate fallback regime rather than silent coefficient deactivation.

---

## 3.3 Energy-active regime objective: \(g^E=1\) — **[Rec 2], [Rec 3]**

When the forecast grade is usable, the strategy no longer uses a single gated point forecast. Instead, it uses scenario-based expected profit minus CVaR downside penalty.

\[
\max \Pi^{ROB}_\tau
\]

with
\[
\Pi^{ROB}_\tau=
\sum_{\omega\in\Omega}\pi_\omega \Pi_\omega
-\eta^{CVaR}
\left(
\zeta+\frac{1}{1-\alpha^{CVaR}}\sum_{\omega\in\Omega}\pi_\omega \xi_\omega
\right)
\qquad \text{[Rec 3]}
\]

where scenario profit is
\[
\Pi_\omega=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48} P_{t,\omega}^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}
\left(
\kappa^{lb}_{i,f}s^{en,lb}_{i,t,f}
+
\kappa^{ub}_{i,f}s^{en,ub}_{i,t,f}
\right)
-\sum_{i\in\mathcal I}\sum_{t=\tau+1}^{48}
\left(
\kappa_i^{up}r^{up,slack}_{i,t}
+
\kappa_i^{dn}r^{dn,slack}_{i,t}
\right)
\]

and the CVaR auxiliary constraints are
\[
\xi_\omega \ge -\Pi_\omega - \zeta,\qquad \forall \omega\in\Omega
\]
\[
\xi_\omega \ge 0,\qquad \forall \omega\in\Omega
\]

### Causal logic of this change
- **Why modified:** The report states that a single corrected point forecast is structurally inadequate for heavy-tailed and unstable energy-price errors.
- **What changed:** The energy value term moves from deterministic point valuation to scenario-weighted valuation with explicit downside-risk penalization.
- **Expected effect:** Reduced sensitivity to forecast misses, especially in tail events, and less brittle commitment/headroom usage when energy participation is active.

---

## 3.4 Unified objective representation

The full strategy can be written compactly as:

\[
\max \left[(1-g^E)\Pi^{FB}_\tau + g^E \Pi^{ROB}_\tau\right]
\]

where \(g^E\) is exogenous.

This is an interpretive expression; operationally, one of the two modes is solved depending on the forecast regime.

---

# 4. Updated constraint set

All original constraints remain in force unless explicitly modified below.

---

## 4.1 Original constraints unchanged

The following constraints are **unchanged**:
- Energy dispatch bounds: (C1a), (C1b)
- Self-dispatch bounds: (C2)
- Ramp constraints with recourse: (C3), (C4)
- Unit commitment constraints: (C5)–(C9)
- FCAS quantity aggregation and ordering: (C10), (C11)
- FCAS technical feasibility: (C12)–(C15)
- FCAS response-time constraints: (C16), (C17)
- Energy–FCAS sharing constraints: (C18), (C19)
- Piecewise-linear variable-cost approximation: (C20)
- Nonnegativity and original domain constraints

These are unchanged because no recommendation asked to remove or alter them.

---

## 4.2 New fallback operating rule for invalid energy forecasts — **[Rec 1]**

### (C21) Explicit fallback lock: energy equals self-dispatch
For the INVALID regime with hard fallback lock enabled,
\[
Q^E_{i,t}=Q^{self}_{i,t},
\qquad \forall i\in\mathcal I,\ t=\tau,\dots,48,
\quad \text{if } g^E=0 \text{ and } b^{fb}=1
\]
This is the recommended primary implementation in the report.

### Interpretation
This converts the previous implicit “energy disabled” behavior into an explicit and auditable operating rule. The strategy now clearly states that in fallback mode, energy dispatch is not optimized against an untrusted arbitrage signal; instead it follows self-dispatch while still allowing FCAS co-optimization subject to all technical constraints.

### Difference from original
- **Before:** Energy participation was muted only by setting objective coefficients to zero.
- **After:** There is a formal regime-specific constraint that governs energy operation when the forecast is INVALID.

### Note on flexibility
The report mentions a possible later relaxation
\[
|Q^E_{i,t}-Q^{self}_{i,t}| \le \overline \Delta_i^{fb}
\]
but does not recommend it as the primary current implementation. Therefore the refined strategy adopts the hard equality rule only, to satisfy the exact correspondence and minimal modification principles.

---

## 4.3 Scenario-profit definition constraints for usable-forecast periods — **[Rec 3]**

For \(g^E=1\), define scenario profits via:

### (C22) Scenario profit accounting
\[
\Pi_\omega=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48} P_{t,\omega}^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}
\left(
\kappa^{lb}_{i,f}s^{en,lb}_{i,t,f}
+
\kappa^{ub}_{i,f}s^{en,ub}_{i,t,f}
\right)
-\sum_{i\in\mathcal I}\sum_{t=\tau+1}^{48}
\left(
\kappa_i^{up}r^{up,slack}_{i,t}
+
\kappa_i^{dn}r^{dn,slack}_{i,t}
\right),
\quad \forall \omega\in\Omega
\]

This is an accounting definition linking common dispatch decisions to each scenario’s realized profit.

---

## 4.4 CVaR downside-risk constraints for usable-forecast periods — **[Rec 3]**

### (C23) CVaR excess-loss constraints
\[
\xi_\omega \ge -\Pi_\omega - \zeta,
\qquad \forall \omega\in\Omega
\]

### (C24) CVaR nonnegativity
\[
\xi_\omega \ge 0,
\qquad \forall \omega\in\Omega
\]

These enforce the standard CVaR linearization.

### Difference from original
The original model had no risk aggregation across energy-price scenarios.  
Now, for usable forecasts, the model explicitly prices downside tail risk.

---

# 5. Complete refined decision logic

At each rolling decision epoch \(\tau\):

## Step 1: Determine energy forecast regime — **[Rec 1]**
Observe the external energy forecast-quality label and classify:

\[
g^E=
\begin{cases}
1, & \text{if forecast grade } \in \{\text{NORMAL},\text{GOOD}\}\\
0, & \text{if forecast grade is INVALID}
\end{cases}
\]

## Step 2: Build corrected energy valuation baseline — **[Rec 2]**
Use rolling empirical calibration:
\[
P_{t,\text{corr}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]
with
\[
\beta^E=-\widehat{\text{MBE}}_{roll}^E,\quad
\lambda^E=\alpha^E,\quad
\sigma^E=\widehat{\sigma}_{roll}^E,\quad
m^E=m^{E,\text{floor}}
\]
or the report’s near-term fixed calibration approximation giving net adjustment \(\approx -116.23\).

## Step 3A: If \(g^E=0\), solve fallback model — **[Rec 1]**
Choose
\[
\{Q^E,Q^{self},u,v,w,q^{AS},Q^{AS},z,C^{var,PWL},s^{en,lb},s^{en,ub},r^{up,slack},r^{dn,slack}\}
\]
to maximize \(\Pi^{FB}_\tau\), subject to:
- all unchanged original constraints,
- plus the fallback lock
  \[
  Q^E_{i,t}=Q^{self}_{i,t}.
  \]

This is an explicit FCAS-only / self-dispatch operating mode.

## Step 3B: If \(g^E=1\), solve robust energy-active model — **[Rec 3]**
Construct energy scenarios \(P_{t,\omega}^E\) and probabilities \(\pi_\omega\), using a scenario set centered on the bias-corrected energy valuation from Step 2.

Then choose
\[
\{Q^E,Q^{self},u,v,w,q^{AS},Q^{AS},z,C^{var,PWL},s^{en,lb},s^{en,ub},r^{up,slack},r^{dn,slack},\Pi_\omega,\zeta,\xi_\omega\}
\]
to maximize
\[
\sum_{\omega\in\Omega}\pi_\omega \Pi_\omega
-\eta^{CVaR}
\left(
\zeta+\frac{1}{1-\alpha^{CVaR}}\sum_{\omega\in\Omega}\pi_\omega \xi_\omega
\right)
\]
subject to:
- all unchanged original constraints,
- scenario profit definitions,
- CVaR constraints.

---

# 6. Comparative explanation: before vs after

## Change 1: Forecast-quality control becomes explicit — **[Rec 1]**

### Before
The model used
\[
\tilde P_{t,\text{gate}}^E=\gamma^E(\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E)
\]
and, in the reported regime, \(\gamma^E=0\).  
So energy arbitrage was disabled only numerically.

### After
The model now uses an explicit regime switch:
\[
g^E\in\{0,1\}
\]
with a formal fallback rule when \(g^E=0\):
\[
Q^E_{i,t}=Q^{self}_{i,t}.
\]

### Why
The recommendation report states that robustness was previously an artifact of decision inactivity rather than a controlled fallback strategy.

### Expected effect
The strategy becomes auditable and governance-safe: invalid forecasts trigger a defined fallback mode rather than silent coefficient suppression.

---

## Change 2: Affine energy-price correction is recalibrated — **[Rec 2]**

### Before
The correction was
\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]
with stale defaults producing only about \(+2.765\) net adjustment.

### After
The same affine structure is retained, but the parameters are recalibrated using rolling forecast error statistics:
\[
\beta^E=-\widehat{\text{MBE}}_{roll}^E,\qquad
\lambda^E=\alpha^E,\qquad
\sigma^E=\widehat{\sigma}_{roll}^E,\qquad
m^E=m^{E,\text{floor}}.
\]

### Why
The report identifies a strong positive energy forecast bias (\(+116.23\)) that the old parameters did not offset.

### Expected effect
When energy mode is active in future usable periods, internal energy valuation should be much less overstated.

---

## Change 3: Energy-active mode becomes robust/scenario-based — **[Rec 3]**

### Before
Usable periods would still have relied on one corrected point forecast in the objective.

### After
Usable periods now solve a robust scenario/CVaR objective:
\[
\max \sum_{\omega}\pi_\omega\Pi_\omega
-\eta^{CVaR}\left(\zeta+\frac{1}{1-\alpha^{CVaR}}\sum_{\omega}\pi_\omega\xi_\omega\right).
\]

### Why
The report shows heavy-tailed, non-normal forecast error; a deterministic point forecast is structurally inadequate.

### Expected effect
Lower downside exposure, fewer forecast-driven aggressive commitment or headroom-consumption decisions, and more interpretable robustness when energy participation is active.

---

# 7. Final complete refined model summary

For each rolling epoch \(\tau\), the strategy solves one of two optimization models depending on exogenous forecast quality:

## Regime A: INVALID energy forecast (\(g^E=0\)) — **[Rec 1]**
Maximize FCAS revenue minus costs and penalties, with:
\[
Q^E_{i,t}=Q^{self}_{i,t}.
\]

## Regime B: Usable energy forecast (\(g^E=1\)) — **[Rec 2], [Rec 3]**
Use recalibrated energy forecast correction and robust scenario/CVaR energy valuation:
\[
\max \sum_{\omega}\pi_\omega\Pi_\omega
-\eta^{CVaR}\left(\zeta+\frac{1}{1-\alpha^{CVaR}}\sum_{\omega}\pi_\omega\xi_\omega\right)
\]
subject to original operational constraints plus scenario-profit and CVaR constraints.

All FCAS, unit commitment, ramping, headroom/footroom sharing, and production-cost logic remain **unchanged** unless explicitly stated above.

If you want, I can also present this refined model in a more compact “formal specification” format, with the full final objective and constraints grouped by regime and numbered cleanly as a final documentation version.
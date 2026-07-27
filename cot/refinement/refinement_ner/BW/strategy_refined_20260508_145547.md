Below is the refined optimization strategy, described as a complete rolling-horizon decision logic that modifies the current model only where required by the recommendations. Every change is explicitly traced to its recommendation ID. All logic not mentioned in the recommendations is marked **unchanged**.

---

# Refined Strategy Logic

## 1. Overall structure and scope of change

The original model is retained as the base rolling-horizon mixed-integer co-optimization of energy and FCAS across units \(i\in\mathcal I\) and intervals \(t\in\mathcal T\). The refined strategy introduces:

- an **explicit energy-strategy regime switch** based on forecast usability \(g^E\), replacing the previous implicit hard shutoff of the energy objective when forecasts are INVALID (**R1**);
- an **exposure-control term** in the fallback regime to prevent unintended energy risk while still keeping the optimization economically well-defined (**R1**);
- **recalibrated affine energy-valuation parameters** \((\beta^E,\lambda^E,m^E)\) so that the internal energy value better reflects observed positive forecast bias when energy participation is active again (**R3**).

Recommendation **R2** concerns the attribution/diagnostic framework rather than the optimization model itself. Therefore, it does **not** change the executable optimization constraints or objective. For traceability, it is described separately in Section 7 as an unchanged optimization model with an expanded post-solve analysis layer.

---

# 2. Updated symbol definitions

## 2.1 Sets and indices

All original sets and indices are **unchanged**:

- \(\mathcal I=\{1,2,3,4\}\): generating units.
- \(\mathcal T=\{1,\dots,48\}\): trading intervals.
- \(\mathcal Q=\{1,\dots,10\}\): FCAS quantity bands.
- \(\mathcal F\): FCAS services.
- \(\mathcal F^{raise}\subseteq\mathcal F\): raise FCAS services.
- \(\mathcal F^{lower}\subseteq\mathcal F\): lower FCAS services.
- \(\mathcal P\): energy bid bands.
- \(i,t,q,f,p,k,\tau\): **unchanged**.

---

## 2.2 Optimization variables

### Existing variables
All original decision variables are **unchanged**:

- \(Q^E_{i,t}\ge 0\)
- \(Q^{self}_{i,t}\ge 0\)
- \(Q^{AS}_{i,t,f}\ge 0\)
- \(C^{var,PWL}_{i,t}\)
- \(s^{en,lb}_{i,t,f}\ge 0\)
- \(s^{en,ub}_{i,t,f}\ge 0\)
- \(r^{up,slack}_{i,t}\ge 0\)
- \(r^{dn,slack}_{i,t}\ge 0\)
- \(u_{i,t},v_{i,t},w_{i,t},q^{AS}_{i,t,q,f},z_{i,t,f}\)

### New variable introduced by Recommendation R1
- \(e^{exp}_{i,t}\ge 0\): fallback energy-exposure variable for unit \(i\) in interval \(t\). It measures dispatched energy above a baseline level \(Q^{base}_{i,t}\) and is penalized only through the refined objective design.

**Why added (R1):**  
Under INVALID forecasts, simply setting the energy objective to zero made the strategy degenerate and economically blind. The new variable creates an explicit fallback regime that discourages speculative energy exposure without deleting the rest of the dispatch logic.

---

## 2.3 Intermediate variables / auxiliary expressions

### Existing expressions retained
The following expressions remain, with one important refinement to the energy valuation logic:

- \(\overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E\) — **unchanged**
- \(\overline R_i^{up,eff}=(1-\rho_i^{up})R_i^{up}\cdot 30\) — **unchanged**
- \(\overline R_i^{dn,eff}=(1-\rho_i^{dn})R_i^{dn}\cdot 30\) — **unchanged**
- \(Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}\) — **unchanged**
- \(Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}\) — **unchanged**
- \(C^{var,PWL}_{i,t}=\text{PWL}(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K)\) — **unchanged**
- \(M^{AS}_{i,f}\) — **unchanged**

### Refined affine energy valuation (R3)
The affine form is kept **unchanged in structure**, but its coefficients are recalibrated:

\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]

with refined recommended settings

\[
\beta^E=-116.0,\qquad \lambda^E=0.85,\qquad m^E=60.0
\]

instead of the previous defaults \((34.90,\,0.5,\,10.0)\).

**Why modified (R3):**  
Observed forecast bias is strongly positive (\(\text{MBE}=+116.23\)), while the old net correction was only about \(+2.765\), so the internal energy valuation was materially overstated if energy participation were re-enabled.

### New regime-dependent effective energy valuation (R1)
The old scalar reliability gate \(\tilde P_{t,\text{gate}}^E=\gamma^E P_{t,\text{base}}^E\) is replaced by a regime-dependent definition:

\[
\tilde P_t^E=
\begin{cases}
0, & g^E=\text{INVALID}\\[1mm]
\gamma_t^E\cdot \operatorname{clip}\!\left(P_{t,\text{base}}^E,\underline P^{cap},\overline P^{cap}\right), & g^E\in\{\text{POOR},\text{FAIR}\}\\[1mm]
P_{t,\text{base}}^E, & g^E=\text{GOOD}
\end{cases}
\]

where

\[
\operatorname{clip}(x,\underline P^{cap},\overline P^{cap})=\min\{\max\{x,\underline P^{cap}\},\overline P^{cap}\}.
\]

This preserves the **point-forecast** structure of the original model; no probabilistic forecast machinery is introduced.

### New exposure baseline expression (R1)
Introduce a baseline energy level \(Q^{base}_{i,t}\). Following the recommendation, this may be implemented initially as a constant benchmark, but it is defined generally at unit-interval level for completeness.

The fallback exposure variable is linked to dispatch by:

\[
e^{exp}_{i,t}\ge Q^E_{i,t}-Q^{base}_{i,t}.
\]

Since \(e^{exp}_{i,t}\ge 0\), it represents only upward exposure above baseline.

---

## 2.4 Known parameters

### Existing parameters unchanged
All original physical, cost, FCAS, ramp, commitment, and penalty parameters are **unchanged** unless listed below.

### Modified energy valuation parameters (R3)
- \(\beta^E\): affine energy bias correction intercept; refined default
  \[
  \beta^E=-116.0
  \]
- \(\lambda^E\): dispersion loading coefficient; refined default
  \[
  \lambda^E=0.85
  \]
- \(m^E\): downside-protection margin; refined default
  \[
  m^E=60.0
  \]

### New regime parameters from Recommendation R1
- \(g^E\in\{\text{INVALID},\text{POOR},\text{FAIR},\text{GOOD}\}\): forecast usability regime for energy.
- \(\gamma_t^E\in[0,1]\): interval-specific partial reliability weight used only in POOR/FAIR regimes.
- \(\underline P^{cap}\): lower cap for clipped internal energy valuation.
- \(\overline P^{cap}\): upper cap for clipped internal energy valuation.

Consistent with the recommendation, a practical symmetric choice is
\[
\underline P^{cap}=-P^{cap},\qquad \overline P^{cap}=P^{cap},
\]
with \(P^{cap}\in[250,300]\).

- \(Q^{base}_{i,t}\ge 0\): baseline energy level used in fallback exposure control.
- \(\eta^{exp}\ge 0\): penalty coefficient on fallback energy exposure, recommended in the range
  \[
  \eta^{exp}\in[30,70].
  \]

### Status of original scalar gate \(\gamma^E\)
The original scalar \(\gamma^E\) is **replaced** by the pair \((g^E,\gamma_t^E)\) as required by **R1**. It is no longer the sole driver of energy participation.

---

# 3. Updated objective function

## 3.1 Regime-switching objective overview

At rolling decision epoch \(\tau\), the strategy now solves

\[
\max \Pi_\tau
\]

with objective selected by forecast usability regime:

\[
\Pi_\tau=
\begin{cases}
\Pi_\tau^{fallback}, & g^E=\text{INVALID}\\
\Pi_\tau^{hybrid}, & g^E\in\{\text{POOR},\text{FAIR}\}\\
\Pi_\tau^{full}, & g^E=\text{GOOD}
\end{cases}
\qquad\text{(R1)}
\]

This is the central structural refinement.

---

## 3.2 Fallback regime objective for INVALID forecasts (R1)

When \(g^E=\text{INVALID}\), the strategy explicitly removes energy arbitrage value from the objective, but adds a penalty for energy exposure above baseline:

\[
\Pi_\tau^{fallback}
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
\]
\[
\quad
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
-\eta^{exp}\sum_{i\in\mathcal I}\sum_{t=\tau}^{48} e^{exp}_{i,t}.
\]

**Difference from original:**  
Previously, the energy objective was zero only because \(\gamma^E=0\), with no explicit fallback design. Now, INVALID forecasts trigger a distinct policy regime: FCAS-led optimization plus explicit control of energy exposure.

**Expected effect (R1):**  
This preserves protection against unusable energy forecasts while avoiding a hidden degenerate objective structure.

---

## 3.3 Hybrid regime objective for POOR/FAIR forecasts (R1 + R3)

When \(g^E\in\{\text{POOR},\text{FAIR}\}\), energy value is restored in a controlled way using clipped and partially weighted internal prices:

\[
\Pi_\tau^{hybrid}
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\tilde P_t^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
\]
\[
\quad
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
\]
where
\[
\tilde P_t^E=\gamma_t^E\cdot \operatorname{clip}\!\left(\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E,\underline P^{cap},\overline P^{cap}\right),
\quad 0<\gamma_t^E<1.
\]

**Difference from original:**  
The old model used \(\tilde P_{t,\text{gate}}^E=\gamma^E(\cdots)\) with \(\gamma^E\) effectively forced to zero in the reported regime. The new hybrid regime restores nonzero but bounded energy incentives.

**Expected effect (R1, R3):**  
Energy-linked constraints and commitment/ramp trade-offs regain meaningful marginal value, but exposure to poor forecasts remains limited through clipping and down-weighting.

---

## 3.4 Full regime objective for GOOD forecasts (R1 + R3)

When \(g^E=\text{GOOD}\), the strategy uses the fully corrected energy value with no clipping or partial reliability weight:

\[
\Pi_\tau^{full}
=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48} P_{t,\text{base}}^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
\]
\[
\quad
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
\right).
\]

**Difference from original:**  
The original formulation had only a scalar gate on a single affine value. The refined formulation makes the “full participation” regime explicit and uses recalibrated coefficients from **R3**.

---

# 4. Updated constraint set

All original constraints remain **unchanged** unless explicitly modified below.

---

## 4.1 Unchanged constraints

The following constraints remain exactly as in the original model:

- **Energy dispatch bounds:** (C1a), (C1b)
- **Self-dispatch bounds:** (C2)
- **Ramp constraints with recourse:** (C3), (C4)
- **Unit commitment constraints:** (C5)–(C9)
- **FCAS quantity aggregation and ordering:** (C10), (C11)
- **FCAS technical feasibility:** (C12), (C13), (C14), (C15)
- **FCAS response-time constraints:** (C16), (C17)
- **Energy–FCAS sharing constraints:** (C18), (C19)
- **Variable-cost approximation:** (C20)
- **All original nonnegativity and domain constraints**

This satisfies the minimal-modification principle: no physical, commitment, FCAS, ramp, or PWL logic is altered without an explicit recommendation.

---

## 4.2 New fallback exposure constraint (R1)

Add the following constraint for all units and intervals:

\[
e^{exp}_{i,t}\ge Q^E_{i,t}-Q^{base}_{i,t},
\qquad \forall i\in\mathcal I,\ t=\tau,\dots,48
\tag{C21}
\]

with

\[
e^{exp}_{i,t}\ge 0,
\qquad \forall i\in\mathcal I,\ t=\tau,\dots,48.
\tag{C22}
\]

**Interpretation:**  
If dispatch exceeds baseline \(Q^{base}_{i,t}\), the excess is measured by \(e^{exp}_{i,t}\) and penalized in the fallback objective. If dispatch is below baseline, the constraint is slack and \(e^{exp}_{i,t}\) can stay at zero.

**Why added (R1):**  
This creates a controlled fallback design for INVALID energy forecasts rather than relying on an implicit dead energy term.

---

## 4.3 Regime applicability of the new exposure term (R1)

The physical feasible region does not depend on the regime; only the objective does. Therefore:

- Constraints (C21)–(C22) are present for all solves;
- the penalty \(\eta^{exp}\sum e^{exp}_{i,t}\) is economically relevant in the fallback regime;
- in hybrid and full regimes, it may be set inactive by objective design as specified above.

This keeps the model executable in every regime while preserving a single optimization structure.

---

# 5. Complete refined optimization model

For each rolling epoch \(\tau\), choose

\[
\{Q^E,Q^{self},u,v,w,q^{AS},Q^{AS},z,C^{var,PWL},
s^{en,lb},s^{en,ub},r^{up,slack},r^{dn,slack},e^{exp}\}
\]

to maximize the regime-specific objective \(\Pi_\tau\), where:

\[
\Pi_\tau=
\begin{cases}
\Pi_\tau^{fallback}, & g^E=\text{INVALID}\\
\Pi_\tau^{hybrid}, & g^E\in\{\text{POOR},\text{FAIR}\}\\
\Pi_\tau^{full}, & g^E=\text{GOOD}
\end{cases}
\]

subject to:

- original constraints (C1a)–(C20), **unchanged**;
- new fallback exposure constraints (C21)–(C22).

The refined internal energy value is:

\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]

with recalibrated parameter defaults

\[
\beta^E=-116.0,\qquad \lambda^E=0.85,\qquad m^E=60.0
\qquad\text{(R3)}
\]

and regime-dependent effective energy value

\[
\tilde P_t^E=
\begin{cases}
0, & g^E=\text{INVALID}\\[1mm]
\gamma_t^E\cdot \operatorname{clip}(P_{t,\text{base}}^E,\underline P^{cap},\overline P^{cap}), & g^E\in\{\text{POOR},\text{FAIR}\}\\[1mm]
P_{t,\text{base}}^E, & g^E=\text{GOOD}.
\end{cases}
\qquad\text{(R1)}
\]

---

# 6. Before-versus-after comparison

## 6.1 Energy objective logic

### Before
The model used
\[
\tilde P_{t,\text{gate}}^E=\gamma^E(\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E),
\]
and under the reported regime
\[
\gamma^E=0,
\]
so the entire energy value term was identically zero.

### After (R1)
The model now uses explicit regime switching:

- **INVALID:** no energy arbitrage value, but fallback exposure is explicitly penalized;
- **POOR/FAIR:** bounded, partially weighted energy value;
- **GOOD:** full corrected energy value.

### Expected effect
This removes structural degeneracy and makes the strategy economically interpretable in every forecast-quality regime.

---

## 6.2 Handling of INVALID forecasts

### Before
INVALID forecasts implicitly forced a dead energy objective, with no explicit fallback policy.

### After (R1)
INVALID forecasts trigger:
\[
\Pi_\tau^{fallback}
=
\text{FCAS revenue}
-\text{variable cost}
-\text{startup cost}
-\text{existing penalties}
-\eta^{exp}\sum e^{exp}_{i,t}.
\]

### Expected effect
The strategy remains defensive against unusable forecasts, but now does so transparently and with explicit energy exposure control.

---

## 6.3 Energy bias correction

### Before
The affine form was
\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]
with default coefficients approximately implying only
\[
34.90-0.5\times 44.27-10.0=+2.765.
\]

### After (R3)
The same affine form is retained, but coefficients are recalibrated to:
\[
\beta^E=-116.0,\qquad \lambda^E=0.85,\qquad m^E=60.0.
\]

### Expected effect
When energy participation is active, the internal price signal is less overstated and more robust to observed positive bias and tail risk.

---

## 6.4 Constraints

### Before
No direct constraint existed to discourage energy exposure in the INVALID regime beyond the indirect effect of zero energy value.

### After (R1)
Add
\[
e^{exp}_{i,t}\ge Q^E_{i,t}-Q^{base}_{i,t},\qquad e^{exp}_{i,t}\ge 0.
\]

### Expected effect
Fallback operation becomes explicit, monitorable, and tunable through \(\eta^{exp}\) and \(Q^{base}_{i,t}\).

---

## 6.5 Unchanged logic

The following remain **unchanged**:

- all unit commitment logic,
- all dispatch and FCAS feasibility logic,
- all ramp recourse logic,
- all FCAS enablement soft constraints,
- all headroom/footroom sharing constraints,
- all PWL production-cost logic,
- the point-forecast input structure.

This is consistent with the recommendations, which did not call for physical-model redesign.

---

# 7. Recommendation R2: attribution redesign outside the optimizer

Recommendation **R2** does not alter the optimization problem itself. Therefore, the optimization model above is complete without additional mathematical changes from R2.

However, for traceability:

## What stays unchanged in the optimizer
- Objective coefficients and constraints are not changed by R2.
- No new decision variables are required by R2.
- No feasible-region modification is required by R2.

## What changes in the surrounding decision process (R2)
The refined strategy should be evaluated using a broader attribution suite that perturbs the inputs that actually drive the optimization:

\[
\Delta \Pi^{(x)}=\Pi(\hat\theta)-\Pi(\theta^{actual,x},\theta^{-x}),
\qquad
x\in\{P_E^{hat},P_{AS}^{hat},u_0,Q_0,\kappa,m^{en},\rho\}.
\]

At minimum, the post-solve diagnostic workflow should include:
1. an energy-price actual-only counterfactual,
2. an FCAS-price actual-only counterfactual,
3. a joint actual price counterfactual,
4. an actual initial-state counterfactual,
5. optional penalty/margin stress tests.

**Why included (R2):**  
The previous attribution perturbed only \(P_E^{hat}\), which was inactive under \(\gamma^E=0\), so it could not reveal real sensitivity. This is a validation-layer refinement, not a change to optimization logic.

---

# 8. Final refined strategy in natural language

At each rolling decision epoch \(\tau\), the portfolio still solves a mixed-integer co-optimization of energy and FCAS subject to the same commitment, ramping, enablement, and co-optimization constraints as before. The key refinement is that energy participation is no longer controlled by a single scalar gate that can silently nullify the energy objective.

Instead, the strategy first reads the energy-forecast usability label \(g^E\):

- If the forecast is **INVALID**, the model enters a **fallback FCAS-led regime**. It does not value speculative energy arbitrage, but it explicitly penalizes energy dispatch above a baseline \(Q^{base}_{i,t}\) using \(e^{exp}_{i,t}\) and \(\eta^{exp}\). This makes the defensive mode explicit and tunable.
- If the forecast is **POOR** or **FAIR**, the model enters a **hybrid regime**. It values energy, but only through a clipped and partially weighted internal price \(\tilde P_t^E\), so forecast risk remains bounded.
- If the forecast is **GOOD**, the model enters a **full regime** and uses the fully corrected internal energy value.

Across all non-INVALID regimes, the affine energy correction is retained but recalibrated to observed bias and dispersion:
\[
P_{t,\text{base}}^E=\hat P_t^E-116.0-0.85\,\sigma^E-60.0.
\]
This reduces the risk of overstating energy opportunity when energy participation resumes.

Everything else in the optimization logic remains unchanged.

If you want, I can next reformat this into a cleaner “formal model specification” layout with:
1. full symbol table,  
2. compact mathematical model, and  
3. recommendation-by-recommendation traceability matrix.
Below is the refined strategy logic, written as a complete decision model with exact traceability to the recommendation IDs.

---

# Refined BESS Dual-Market Strategy

## 0. Refinement structure and deployment logic

The recommendations imply a **two-stage refined strategy** rather than a single unconditional reformulation:

1. **Immediate deployed strategy (default): FCAS-first / rule-based energy scheduling**  
   - This is the operational model to use now.  
   - Source: **[Rec 1]**
   - Core change: remove deterministic D-2 spot arbitrage from the objective and use energy dispatch only for SOC maintenance.

2. **Future controlled reintroduction of arbitrage: calibrated and scenario-based energy objective**  
   - This is the only permitted path to reintroduce arbitrage.  
   - Sources: **[Rec 2] + [Rec 3]**
   - Core change: do **not** revert to the original raw point-forecast arbitrage term; if arbitrage is re-enabled, it must first use coefficient calibration, then a robust/scenario-based formulation.

To satisfy the report exactly:
- The **physical battery and FCAS constraints remain unchanged unless explicitly modified**.
- The **original deterministic point-forecast energy objective is not retained as an active deployed strategy**.
- All changes below are mapped to recommendation IDs.

---

# 1. Updated notation

## 1.1 Sets and indices

Original sets remain **unchanged**:

- \(t \in \mathcal T = \{1,\dots,48\}\): 30-minute intervals  
- \(f \in \mathcal F = \{0,\dots,9\}\): FCAS services  
- \(\mathcal F^+\): raise FCAS services  
- \(\mathcal F^-\): lower FCAS services

### New set for future robust reintroduction only
- \(s \in \mathcal S = \{1,\dots,S\}\): energy-price scenarios  
  Source: **[Rec 3]**

---

## 1.2 Parameters

All original physical and market parameters remain **unchanged** unless listed below.

### New parameters for immediate FCAS-first mode
- \(g \in \{0,1\}\): arbitrage gate  
  - \(g=0\): deployed default, deterministic spot arbitrage disabled  
  - \(g=1\): arbitrage re-enabled only under the robust/scenario-based model below  
  Source: **[Rec 1]**, extended consistently with **[Rec 3]**

- \(E^{\min}_{\mathrm{tar}} = 15\) MWh: lower SOC target band  
- \(E^{\max}_{\mathrm{tar}} = 35\) MWh: upper SOC target band  
  Source: **[Rec 1]**

### New calibration parameters for arbitrage reintroduction
- \(b = 110.43\) \$/MWh: forecast bias correction  
- \(\theta = 237.56\) \$/MWh: no-trade deadband  
- \(h = 118.78\) \$/MWh: uncertainty haircut  
  Source: **[Rec 2]**

### New scenario/risk parameters for arbitrage reintroduction
- \(\rho_{t,s}\): scenario spot price for interval \(t\), scenario \(s\)
- \(p_s\): scenario probability, with \(p_s \ge 0\) and \(\sum_{s\in\mathcal S} p_s = 1\)
- \(\lambda_{\mathrm{risk}} \ge 0\): downside-risk aversion weight, recommended initial value \(0.2\)
- \(\beta \in (0,1)\): CVaR confidence level
- \(\epsilon_{t,s}\): calibrated residual/scenario deviation  
  Source: **[Rec 3]**, with calibration dependency from **[Rec 2]**

---

## 1.3 Decision variables

The original decision variables remain **unchanged**:

- \(P^d_t \in [0,\bar P^d]\): discharge power
- \(P^c_t \in [0,\bar P^c]\): charge power
- \(A_{t,f} \ge 0\): FCAS enabled quantity
- \(u_t \in \{0,1\}\): discharge/charge mode
- \(E_t \in [\underline E,\bar E]\): end-of-interval SOC

### Additional variables for robust arbitrage mode only
- \(\zeta\): VaR auxiliary variable
- \(\xi_s \ge 0\): CVaR excess-loss variable for scenario \(s\)  
  Source: **[Rec 3]**

---

# 2. Immediate deployed strategy: FCAS-first with SOC-maintenance energy policy

## 2.1 Objective function

### Refined deployed objective
\[
\max \ \Pi^{\mathrm{FCAS-first}}
=
\sum_{t=1}^{48}
\left[
\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P^d_t+P^c_t)\Delta t
\right]
\]
Source: **[Rec 1]**

### What changed vs. original
Original objective:
\[
\max \sum_t \left[
(P^d_t-P^c_t)\Delta t \, LF\, \hat\rho_t
+
\sum_f A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P^d_t+P^c_t)\Delta t
\right]
\]

Refined deployed objective:
- **Removed** deterministic spot arbitrage term  
  \[
  \sum_t (P^d_t-P^c_t)\Delta t \, LF\, \hat\rho_t
  \]
- **Retained unchanged**:
  - FCAS revenue term
  - degradation cost term

### Causal logic
- **Why modified**: the report classifies the spot forecast as **INVALID** and identifies the spot term as the dominant sensitivity driver.  
- **What is changed**: energy-price-driven arbitrage is hard-gated off at D-2.  
- **Expected effect**: lower energy-driven misallocation of headroom and SOC, higher FCAS availability, lower throughput, lower degradation.  
Source: **[Rec 1]**

---

## 2.2 Constraints

## C1-C6: Physical and market constraints
All original constraints **C1-C6 remain unchanged**.

### C1 — Charge/discharge mutual exclusivity
\[
P^d_t \le \bar P^d u_t,\qquad \forall t
\]
\[
P^c_t \le \bar P^c (1-u_t),\qquad \forall t
\]

### C2 — Power bounds
\[
0 \le P^d_t \le \bar P^d,\qquad \forall t
\]
\[
0 \le P^c_t \le \bar P^c,\qquad \forall t
\]

### C3 — Joint energy-FCAS power capacity
\[
P^d_t + \sum_{f\in\mathcal F^+} A_{t,f} \le \bar P^d,\qquad \forall t
\]
\[
P^c_t + \sum_{f\in\mathcal F^-} A_{t,f} \le \bar P^c,\qquad \forall t
\]

### C4 — FCAS enablement limits
\[
A_{t,f} \le UEL_f - P^d_t,\qquad \forall t,\ f\in\mathcal F^+
\]
\[
A_{t,f} \le P^c_t - LEL_f,\qquad \forall t,\ f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0,\qquad \forall t,\forall f
\]

### C5 — SOC dynamics
\[
E_t
=
E_{t-1}
+
\left(\eta^c P^c_t - \frac{P^d_t}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t
\]

### C6 — SOC bounds
\[
\underline E \le E_t \le \bar E,\qquad \forall t
\]

---

## C7 — SOC target-band policy for non-speculative energy scheduling
\[
E^{\min}_{\mathrm{tar}} \le E_t \le E^{\max}_{\mathrm{tar}},\qquad \forall t
\]
with recommended values
\[
E^{\min}_{\mathrm{tar}} = 15,\qquad E^{\max}_{\mathrm{tar}} = 35
\]
Source: **[Rec 1]**

### Interpretation
This is the optimization-compatible version of the recommendation
\[
P^d_t=P^c_t=0 \quad \text{unless needed for SOC target compliance.}
\]

Because the deployed objective contains:
- **no spot arbitrage reward**, and
- **a positive degradation penalty**,

the optimizer will use charge/discharge only when needed to:
1. keep SOC within the tighter operating band, or
2. support FCAS feasibility through SOC positioning.

This implements the recommended **FCAS-first / SOC-maintenance-only** energy policy without introducing any unsupported extra logic.  
Source: **[Rec 1]**

---

## 2.3 Complete deployed model

\[
\max_{P^d_t,P^c_t,A_{t,f},u_t,E_t}
\sum_{t=1}^{48}
\left[
\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P^d_t+P^c_t)\Delta t
\right]
\]

subject to:
- **C1-C6 unchanged**
- **C7 added**

This is the **immediate refined strategy to execute now**.  
Source: **[Rec 1]**

---

# 3. Future arbitrage reintroduction: calibrated and scenario-based only

This section is not a second simultaneous deployed model. It is the **only permitted future upgrade path** if energy arbitrage is reintroduced.

It combines:
- **coefficient calibration** from **[Rec 2]**
- **scenario-based robustification** from **[Rec 3]**

The original one-path raw point-forecast arbitrage objective is **not allowed to return**.

---

## 3.1 Step 1: calibrated spot-price coefficient

Define the bias-corrected central price:
\[
\rho^{\mathrm{cal}}_t = \hat\rho_t - b
\]
where
\[
b=110.43
\]
Source: **[Rec 2]**

### If a single calibrated point coefficient is ever needed for diagnostics only
\[
\rho^{\mathrm{eff}}_t=
\begin{cases}
0, & |\rho^{\mathrm{cal}}_t|<\theta \\
\rho^{\mathrm{cal}}_t - h\cdot \operatorname{sign}(\rho^{\mathrm{cal}}_t), & \text{otherwise}
\end{cases}
\]
with
\[
\theta=237.56,\qquad h=118.78
\]
Source: **[Rec 2]**

### Causal logic
- **Why modified**: raw \(\hat\rho_t\) has strong positive bias and large normal-error scale.
- **What is changed**: the price coefficient is bias-corrected, deadbanded, and haircut.
- **Expected effect**: fewer noise-triggered charge/discharge decisions, less pressure on C3/C5/C6.  
Source: **[Rec 2]**

---

## 3.2 Step 2: calibrated scenario construction

Before reintroducing arbitrage, replace the single price path with scenarios:
\[
\rho_{t,s} = \rho^{\mathrm{cal}}_t + \epsilon_{t,s},\qquad \forall t,\forall s
\]
Source: **[Rec 3]**, using the calibration dependency in **[Rec 2]**

To retain the deadband/haircut protection inside the scenario model, define:
\[
\rho^{\mathrm{eff}}_{t,s}=
\begin{cases}
0, & |\rho_{t,s}|<\theta \\
\rho_{t,s} - h\cdot \operatorname{sign}(\rho_{t,s}), & \text{otherwise}
\end{cases}
\qquad \forall t,\forall s
\]
This is the scenario-wise extension of **[Rec 2]** and is consistent with the roadmap note that **[Rec 3] depends on calibrated residuals rather than raw forecasts**.

Recommended initial scenario design:
- \(S=5\)
- residual quantiles \(P5/P25/P50/P75/P95\)  
Source: **[Rec 3]**

---

## 3.3 Scenario-wise energy profit

For each scenario \(s\), define scenario energy profit:
\[
\Pi^E_s
=
\sum_{t=1}^{48}
(P^d_t-P^c_t)\Delta t \, LF \, \rho^{\mathrm{eff}}_{t,s}
\]
Source: **[Rec 3]**, with calibrated coefficients from **[Rec 2]**

Expected energy profit:
\[
\mathbb E[\Pi^E]
=
\sum_{s\in\mathcal S} p_s \Pi^E_s
\]

---

## 3.4 Downside-risk control via CVaR

Define scenario energy loss:
\[
L_s = -\Pi^E_s
\]

Use the standard CVaR linearization:
\[
\xi_s \ge L_s - \zeta,\qquad \forall s
\]
\[
\xi_s \ge 0,\qquad \forall s
\]

Then
\[
\mathrm{CVaR}_{\beta}(L)
=
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal S} p_s \xi_s
\]
Source: **[Rec 3]**

---

## 3.5 Future robust objective for arbitrage reintroduction

If \(g=1\), the refined objective becomes:
\[
\max \ \Pi^{\mathrm{rob}}
=
\underbrace{\sum_{s\in\mathcal S} p_s \Pi^E_s}_{\text{expected calibrated energy value}}
+
\underbrace{\sum_{t=1}^{48}\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t}_{\text{FCAS revenue}}
-
\underbrace{c^{\mathrm{deg}}\sum_{t=1}^{48}(P^d_t+P^c_t)\Delta t}_{\text{degradation}}
-
\underbrace{\lambda_{\mathrm{risk}}\mathrm{CVaR}_{\beta}(L)}_{\text{downside-risk penalty}}
\]
Source: **[Rec 3]**, with price preprocessing from **[Rec 2]**

Recommended initial value:
\[
\lambda_{\mathrm{risk}}=0.2
\]
Source: **[Rec 3]**

### Causal logic
- **Why modified**: heavy tails, non-normality, and low \(R^2\) make one-path optimization brittle.
- **What is changed**: replace one-path spot arbitrage with a calibrated multi-scenario expected-value objective penalized for downside tail loss.
- **Expected effect**: lower tail-day loss, less brittle SOC/headroom choices, smoother interaction with C3/C5/C6.  
Source: **[Rec 3]**

---

## 3.6 Constraints in robust arbitrage mode

### Physical constraints
- **C1-C6 remain unchanged**

### Risk constraints
Add:
\[
\xi_s \ge -\Pi^E_s - \zeta,\qquad \forall s
\]
\[
\xi_s \ge 0,\qquad \forall s
\]
Source: **[Rec 3]**

### SOC target band
- The report states the SOC-band logic as an optional policy under **[Rec 1]**.
- Therefore, for strict traceability:
  - **mandatory in the immediate FCAS-first mode**
  - **optional in the future robust arbitrage mode**
  
So in the future arbitrage mode:
- **C7 is not mandatory unless the operator deliberately keeps the same interim SOC policy**.

---

# 4. Unified refined decision logic

The refined strategy can be stated as the following executable operating rule.

## Mode 1: Default deployed mode now
Set
\[
g=0
\]
and solve:
- objective = FCAS revenue \(-\) degradation
- constraints = C1-C6 unchanged + C7 SOC target band

This is the immediate recommendation-compliant model.  
Source: **[Rec 1]**

---

## Mode 2: Future reintroduction mode only after validation
Set
\[
g=1
\]
and replace the removed deterministic spot term by:
1. **bias correction + deadband + haircut** on price coefficients  
   Source: **[Rec 2]**
2. **scenario-based expected energy value with CVaR downside control**  
   Source: **[Rec 3]**

Then solve:
- robust objective \(\Pi^{\mathrm{rob}}\)
- constraints = C1-C6 unchanged, plus CVaR constraints

This is the only report-compliant way to reintroduce arbitrage.  
Source: **[Rec 2], [Rec 3]**

---

# 5. Comparative explanation: original vs. refined model

## 5.1 Objective function

### Original
\[
\max \left(\Pi^E + \Pi^A - C^{\mathrm{deg}}\right)
\]
with
\[
\Pi^E = \sum_t (P^d_t-P^c_t)\Delta t \, LF \, \hat\rho_t
\]

### Refined deployed model
\[
\max \left(\Pi^A - C^{\mathrm{deg}}\right)
\]
Difference:
- **Removed** raw deterministic energy arbitrage term  
  Source: **[Rec 1]**

### Refined future reintroduction model
\[
\max \left(
\sum_s p_s \Pi^E_s + \Pi^A - C^{\mathrm{deg}} - \lambda_{\mathrm{risk}}\mathrm{CVaR}_{\beta}(L)
\right)
\]
Difference:
- **Replaces**, rather than restores, the original raw point-forecast energy term
- adds calibration and downside-risk control  
  Source: **[Rec 2], [Rec 3]**

---

## 5.2 Constraint set

### Unchanged constraints
- **C1-C6 unchanged**
  - mutual exclusivity
  - power bounds
  - joint energy/FCAS power sharing
  - FCAS enablement limits
  - SOC dynamics
  - SOC hard bounds

Reason:
- the report diagnosed the main weakness in the **objective’s energy-price signal**, not in the physical battery formulation.  
Source: implied by **[Rec 1]-[Rec 3]**

### New deployed constraint
- **C7 SOC target band added**
\[
15 \le E_t \le 35,\qquad \forall t
\]
Reason:
- implements the recommended SOC-maintenance policy and suppresses speculative energy movement.  
Source: **[Rec 1]**

### New future robust-mode constraints
- CVaR auxiliary constraints added
\[
\xi_s \ge -\Pi^E_s - \zeta,\qquad \xi_s\ge 0
\]
Reason:
- implements downside-risk control under heavy-tailed forecast uncertainty.  
Source: **[Rec 3]**

---

## 5.3 Economic logic

### Before refinement
The model used a single invalid point forecast \(\hat\rho_t\) to determine:
- charge/discharge direction \(u_t\)
- dispatch \(P^d_t,P^c_t\)
- FCAS headroom use through C3-C4
- SOC path through C5-C6

### After refinement
#### Immediate mode
Energy-price forecasts no longer drive D-2 dispatch. The optimizer becomes:
- **FCAS-first**
- **throughput-averse**
- **SOC-band disciplined**

#### Future reintroduction mode
Energy arbitrage is only permitted if it is:
- **calibrated** for bias and uncertainty
- **scenario-based**, not one-path deterministic
- **downside-risk-controlled**

---

# 6. Final refined model summary

## Deployed model now
\[
\max \sum_{t=1}^{48}
\left[
\sum_{f\in\mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P^d_t+P^c_t)\Delta t
\right]
\]
subject to:
- C1-C6 unchanged
- \(15 \le E_t \le 35\) for all \(t\)

This is the immediate production strategy.  
Source: **[Rec 1]**

---

## Future arbitrage model
If arbitrage is later reintroduced, use:
\[
\rho^{\mathrm{cal}}_t = \hat\rho_t - 110.43
\]
\[
\rho_{t,s} = \rho^{\mathrm{cal}}_t + \epsilon_{t,s}
\]
\[
\rho^{\mathrm{eff}}_{t,s}=
\begin{cases}
0, & |\rho_{t,s}|<237.56 \\
\rho_{t,s} - 118.78\cdot \operatorname{sign}(\rho_{t,s}), & \text{otherwise}
\end{cases}
\]
\[
\Pi^E_s=\sum_t (P^d_t-P^c_t)\Delta t\,LF\,\rho^{\mathrm{eff}}_{t,s}
\]
\[
\max \left[
\sum_s p_s \Pi^E_s
+
\sum_t\sum_f A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}\sum_t(P^d_t+P^c_t)\Delta t
-
\lambda_{\mathrm{risk}}\mathrm{CVaR}_{\beta}(L)
\right]
\]
subject to:
- C1-C6 unchanged
- CVaR constraints

This is the only compliant reintroduction path.  
Source: **[Rec 2], [Rec 3]**

---

If you want, I can next rewrite this as a clean “Section 1-2-3-4” formal model specification in the exact style of the original document.
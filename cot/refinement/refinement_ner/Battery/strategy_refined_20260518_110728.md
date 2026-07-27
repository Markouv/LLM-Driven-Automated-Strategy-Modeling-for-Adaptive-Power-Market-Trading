# Refined BESS Dual-Market Bidding Optimisation Strategy

Below is the **refined complete optimisation model** obtained by applying the improvement recommendations.  
I keep the original **point-forecast input form** unchanged: the model still uses point forecasts \(\hat{\rho}_t\) and \(\hat{\alpha}_{t,f}\), and all improvements are applied on that same basis.  
Per the **Exact Correspondence Principle**, every modification is tied to a recommendation ID.

---

# 1. What changes and what stays unchanged

## Unchanged components
The following parts are **unchanged** from the current strategy:

- Time set \(\mathcal T\), FCAS service sets \(\mathcal F,\mathcal F^+,\mathcal F^-\)
- FCAS response times \(\tau_f\)
- Point forecast inputs \(\hat{\rho}_t\) and \(\hat{\alpha}_{t,f}\)
- Physical parameters \(\bar P^d,\bar P^c,\bar E,\underline E,\eta^d,\eta^c,E_0,c^{\mathrm{deg}}\)
- Core charge/discharge variables \(P_t^d,P_t^c\), FCAS variables \(A_{t,f}\), binary mode \(u_t\), and SoC variable \(E_t\)
- Charge/discharge mutual exclusivity logic
- SoC recursion structure
- FCAS participation structure
- Degradation-cost term form \(c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t\)

## Changed components
Only the following parts are modified:

1. **Spot arbitrage revenue term is bias-corrected and reliability-weighted, with emergency disablement possible**  
   Source: **[Rec 1]**

2. **A robustness penalty is added for net energy exposure and dispatch volatility**  
   Source: **[Rec 2]**

3. **Usable SoC and power limits are tightened by safety margins, including a stricter start-of-day SoC reserve**  
   Source: **[Rec 3]**

4. **Scheduling architecture changes from one-shot full-day deterministic optimisation to rolling scenario-based optimisation**  
   Source: **[Rec 4]**

---

# 2. Refined strategy logic overview

## Before
The original model solves **one deterministic 48-interval day-ahead schedule** using a single point forecast path, and maximises:
\[
\Pi^E+\Pi^A-C^{\mathrm{deg}}
\]
with full direct monetisation of \(\hat\rho_t\).

## After
The refined strategy becomes a **rolling scenario-based optimisation**. At each decision epoch, the model solves over a shorter forward horizon with multiple spot-price scenarios, commits only the current-interval action, then re-solves later with updated information. Within that optimisation:

- spot arbitrage value is **bias-corrected and down-weighted** or **fully disabled** if forecast quality remains invalid (**Rec 1**);
- the objective includes an explicit penalty on:
  - absolute net energy exposure,
  - interval-to-interval net dispatch swing (**Rec 2**);
- feasible SoC and power headroom are reduced by explicit safety margins (**Rec 3**).

This preserves the original market co-optimisation structure but makes it materially more robust to the diagnosed energy-price forecast error.

---

# 3. Updated notation and definitions

# 3.1 Sets and indices

## Rolling-horizon time set
Let the optimisation be run repeatedly at decision epoch \(k\).  
For each solve, define a forward horizon:
\[
\mathcal H_k=\{k,k+1,\dots,k+H-1\}
\]
where \(H\) is the number of intervals in the rolling horizon.

- Recommended example from **[Rec 4]**: \(H=12\) intervals (6 hours).

## Scenario set
Introduce a spot-price scenario set:
\[
\Omega = \{\omega_1,\dots,\omega_{|\Omega|}\}
\]
with scenario probabilities:
\[
p_\omega \ge 0,\qquad \sum_{\omega\in\Omega} p_\omega = 1
\]

Per **[Rec 4]**, this represents low/base/high spot-price paths or similar discrete scenarios.

---

# 3.2 Updated and new parameters

## Existing parameters unchanged
All original physical and FCAS parameters remain **unchanged**, except that some usable bounds are tightened through new safety-margin parameters.

## New parameters

### From [Rec 1]: robust spot-revenue parameters
- \(b_\rho\) : spot-price bias correction term (\$/MWh)  
- \(w_\rho \in [0,1]\) : reliability weight on spot arbitrage value  
- \(\delta^{\mathrm{arb}} \in \{0,1\}\) : arbitrage-enable flag  
  - \(\delta^{\mathrm{arb}}=1\): arbitrage term active
  - \(\delta^{\mathrm{arb}}=0\): arbitrage disabled

Recommended values from **[Rec 1]**:
\[
b_\rho = 15.0,\qquad w_\rho = 0.25
\]
Emergency setting under persistent invalid forecast regime:
\[
\delta^{\mathrm{arb}}=0
\]

For each interval \(t\) and scenario \(\omega\), define the adjusted spot coefficient:
\[
\tilde{\rho}_{t,\omega} = \delta^{\mathrm{arb}} \cdot w_\rho \cdot (\hat{\rho}_{t,\omega}-b_\rho)
\]
If the emergency disablement is triggered, then:
\[
\tilde{\rho}_{t,\omega}=0
\]

---

### From [Rec 2]: robustness-penalty parameters
- \(\lambda_{\mathrm{exp}} \ge 0\): penalty on absolute net energy exposure
- \(\lambda_{\mathrm{sw}} \ge 0\): penalty on dispatch swing

Recommended values:
\[
\lambda_{\mathrm{exp}} = 8.0,\qquad \lambda_{\mathrm{sw}} = 4.0
\]

---

### From [Rec 3]: safety-margin parameters
- \(m_E\) : SoC safety margin (MWh)
- \(m_{E0}\) : stricter start-of-day SoC reserve margin (MWh)
- \(m_P\) : power-headroom safety margin (MW)

Recommended values:
\[
m_E = 2.5,\qquad m_{E0}=5.0,\qquad m_P=5.0
\]

Define tightened usable SoC bounds:
\[
\underline E^{\mathrm{use}}=\underline E+m_E,\qquad \bar E^{\mathrm{use}}=\bar E-m_E
\]

---

### From [Rec 4]: risk parameter for scenario optimisation
- \(\Gamma \ge 0\): weight on downside-risk term
- \(\beta\in(0,1)\): CVaR confidence level

These are required because **[Rec 4]** explicitly recommends:
\[
\max \sum_{\omega\in\Omega} p_\omega \Pi^\omega - \Gamma \cdot \mathrm{CVaR}_\beta(\text{loss})
\]

---

# 3.3 Decision variables

## Variables unchanged in meaning
For each interval \(t\) and scenario \(\omega\):

- \(P_{t,\omega}^d\): discharge power (MW)
- \(P_{t,\omega}^c\): charge power (MW)
- \(A_{t,f,\omega}\): FCAS offered quantity for service \(f\) (MW)
- \(u_{t,\omega}\in\{0,1\}\): charge/discharge mode
- \(E_{t,\omega}\): state of charge at end of interval \(t\) (MWh)

These are now scenario-indexed because of **[Rec 4]**.

## New auxiliary variables from [Rec 2]
For each \(t,\omega\):

- \(G_{t,\omega}\): net energy dispatch power
\[
G_{t,\omega}=P_{t,\omega}^d-P_{t,\omega}^c
\]

- \(z_{t,\omega}\ge 0\): absolute net exposure proxy
\[
z_{t,\omega}\ge |G_{t,\omega}|
\]

- \(s_{t,\omega}\ge 0\): dispatch swing proxy
\[
s_{t,\omega}\ge |G_{t,\omega}-G_{t-1,\omega}|
\]

## New risk auxiliaries from [Rec 4]
To implement CVaR of loss, define:

- \(\zeta\): VaR-like threshold variable
- \(\xi_\omega \ge 0\): scenario excess-loss variable

Let scenario loss be:
\[
L_\omega=-\Pi_\omega
\]

Then:
\[
\xi_\omega \ge L_\omega-\zeta,\qquad \xi_\omega\ge 0
\]

and:
\[
\mathrm{CVaR}_\beta(L)=\zeta+\frac{1}{1-\beta}\sum_{\omega\in\Omega} p_\omega \xi_\omega
\]

## Non-anticipativity for first interval from [Rec 4]
Because only the current-interval decision is committed, the first interval decision must be identical across scenarios. Hence for the current interval \(k\):
\[
P_{k,\omega}^d=P_k^d,\quad P_{k,\omega}^c=P_k^c,\quad A_{k,f,\omega}=A_{k,f},\quad u_{k,\omega}=u_k
\]
for all \(\omega\in\Omega\).  
Equivalently, one may enforce equality across scenarios for the first interval. The purpose is the same: **first-interval non-anticipativity**.

---

# 4. Refined objective function

---

## 4.1 Scenario profit decomposition

For each scenario \(\omega\), define total profit:
\[
\Pi_\omega = \Pi_\omega^{E,\mathrm{rob}} + \Pi_\omega^A - C_{\omega}^{\mathrm{deg}} - C_{\omega}^{\mathrm{rob}}
\]

### (a) Robust spot-market revenue — changed by [Rec 1]
**Before**
\[
\Pi^{E}=\sum_t (P_t^d-P_t^c)\Delta t\cdot LF\cdot \hat\rho_t
\]

**After**
\[
\Pi_\omega^{E,\mathrm{rob}}
=
\sum_{t\in\mathcal H_k}
(P_{t,\omega}^d-P_{t,\omega}^c)\Delta t \cdot LF \cdot \tilde{\rho}_{t,\omega}
\]
where
\[
\tilde{\rho}_{t,\omega}
=
\delta^{\mathrm{arb}} \, w_\rho (\hat{\rho}_{t,\omega}-b_\rho)
\]

If emergency arbitrage disablement is active:
\[
\delta^{\mathrm{arb}}=0
\quad \Rightarrow \quad
\Pi_\omega^{E,\mathrm{rob}}=0
\]

### Why this change? — [Rec 1]
The report states that the spot forecast is **INVALID**, biased, heavy-tailed, and serially correlated. Therefore the original full-weight deterministic arbitrage term over-exposed the optimiser to unreliable price signals.  
The refined logic **does not remove spot participation structurally in all cases**, but it shrinks or nullifies the spot incentive according to forecast reliability.

---

### (b) FCAS revenue — unchanged
\[
\Pi_\omega^A
=
\sum_{t\in\mathcal H_k}\sum_{f\in\mathcal F}
A_{t,f,\omega}\hat{\alpha}_{t,f,\omega}\Delta t
\]

This is **unchanged** except for scenario indexing under **[Rec 4]**.

---

### (c) Degradation cost — unchanged
\[
C_{\omega}^{\mathrm{deg}}
=
c^{\mathrm{deg}}
\sum_{t\in\mathcal H_k}
(P_{t,\omega}^d+P_{t,\omega}^c)\Delta t
\]

This remains **unchanged** except for scenario indexing.

---

### (d) Robustness penalty — added by [Rec 2]
\[
C_{\omega}^{\mathrm{rob}}
=
\lambda_{\mathrm{exp}}\sum_{t\in\mathcal H_k} z_{t,\omega}\Delta t
+
\lambda_{\mathrm{sw}}\sum_{t\in\mathcal H_k} s_{t,\omega}
\]

### Why this change? — [Rec 2]
Before refinement, degradation cost penalised physical cycling only; it did **not** penalise forecast-risk exposure specifically.  
The new term directly prices:
- large uncertain net energy positions via \(z_{t,\omega}\),
- abrupt schedule reversals via \(s_{t,\omega}\).

This is exactly the missing robustness mechanism identified in the report.

---

## 4.2 Rolling scenario-based objective — changed by [Rec 4]

**Before**
\[
\max \Pi^E+\Pi^A-C^{\mathrm{deg}}
\]
over one deterministic 48-interval path fixed for the whole day.

**After**
At each rolling solve \(k\), maximise:
\[
\max
\left\{
\sum_{\omega\in\Omega} p_\omega \Pi_\omega
-
\Gamma \cdot \mathrm{CVaR}_\beta(L)
\right\}
\]
with scenario loss:
\[
L_\omega=-\Pi_\omega
\]
and:
\[
\mathrm{CVaR}_\beta(L)
=
\zeta+\frac{1}{1-\beta}\sum_{\omega\in\Omega}p_\omega \xi_\omega
\]

Equivalent expanded form:
\[
\max
\sum_{\omega\in\Omega} p_\omega
\left(
\Pi_\omega^{E,\mathrm{rob}}+\Pi_\omega^A-C_\omega^{\mathrm{deg}}-C_\omega^{\mathrm{rob}}
\right)
-
\Gamma
\left(
\zeta+\frac{1}{1-\beta}\sum_{\omega\in\Omega}p_\omega \xi_\omega
\right)
\]

### Why this change? — [Rec 4]
The report identifies a structural mismatch between:
- a **single fixed full-day solve**, and
- a forecast process with **serially correlated error**.

The rolling scenario-based structure addresses this by:
1. re-optimising after new information arrives,
2. considering multiple future spot paths instead of one single deterministic path,
3. explicitly controlling downside tail risk through CVaR.

---

# 5. Refined constraints

All constraints below apply for all \(t\in\mathcal H_k\) and \(\omega\in\Omega\), unless otherwise stated.

---

## C1 — Charge/discharge mutual exclusivity
**Unchanged in logic**; now scenario-indexed:
\[
P_{t,\omega}^{d} \le \bar P^{d} u_{t,\omega}
\]
\[
P_{t,\omega}^{c} \le \bar P^{c} (1-u_{t,\omega})
\]

Source: **unchanged**

---

## C2 — Power bounds
**Unchanged in logic**; now scenario-indexed:
\[
0 \le P_{t,\omega}^{d} \le \bar P^{d}
\]
\[
0 \le P_{t,\omega}^{c} \le \bar P^{c}
\]

Source: **unchanged**

---

## C3 — Joint energy–FCAS power capacity with safety margin
**Changed by [Rec 3]**

### Before
\[
P^d_t+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d
\]
\[
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After
\[
P_{t,\omega}^{d}+\sum_{f\in\mathcal F^+}A_{t,f,\omega}\le \bar P^{d}-m_P
\]
\[
P_{t,\omega}^{c}+\sum_{f\in\mathcal F^-}A_{t,f,\omega}\le \bar P^{c}-m_P
\]

### Why this change? — [Rec 3]
This reserves explicit discharge and charge headroom so that small early forecast misses do not immediately force binding physical-edge operation.

---

## C4 — FCAS enablement limits
The report does **not** recommend deleting or redesigning this logic, so the enablement structure remains **unchanged in form**, only scenario-indexed.

For raise services:
\[
A_{t,f,\omega}\le UEL_f-P_{t,\omega}^{d},\qquad f\in\mathcal F^+
\]

For lower services:
\[
A_{t,f,\omega}\le P_{t,\omega}^{c}-LEL_f,\qquad f\in\mathcal F^-
\]

Non-negativity:
\[
A_{t,f,\omega}\ge 0,\qquad f\in\mathcal F
\]

Source: **unchanged**

---

## C5 — State of charge dynamics
**Unchanged in physical structure**; now scenario-indexed:
\[
E_{t,\omega}
=
E_{t-1,\omega}
+
\left(
\eta^c P_{t,\omega}^c
-
\frac{P_{t,\omega}^d}{\eta^d}
\right)\Delta t
-
\sum_{f\in\mathcal F^+}\frac{A_{t,f,\omega}\tau_f}{\eta^d}
\]

For the first interval of each rolling solve, \(E_{k-1}\) is the realised SoC carried into the optimisation.

Source: **unchanged physically**, rolling implementation from **[Rec 4]**

---

## C6 — SoC bounds with usable margin
**Changed by [Rec 3]**

### Before
\[
\underline E \le E_t \le \bar E
\]

### After
\[
\underline E^{\mathrm{use}} \le E_{t,\omega}\le \bar E^{\mathrm{use}}
\]
i.e.
\[
\underline E+m_E \le E_{t,\omega}\le \bar E-m_E
\]

### Why this change? — [Rec 3]
The objective is to avoid planning directly on hard SoC boundaries, especially near interval 0 where the attribution report found repeated bind/unbind instability.

---

## C7 — Stricter start-of-day SoC reserve
**Added by [Rec 3]**

At the first optimisation of the day (start-of-day solve), require:
\[
E_{0,\omega}\ge \underline E+m_{E0}
\]
\[
E_{0,\omega}\le \bar E-m_{E0}
\]

If the rolling solve starts later in the day, this condition applies to the first interval of the day-start solve only; subsequent solves inherit realised SoC from prior execution.

### Why this change? — [Rec 3]
This specifically targets the diagnosed interval-0 instability by forcing a larger initial energy buffer than the ordinary intra-day SoC margin.

---

## C8 — Net dispatch definition
**Added by [Rec 2]**
\[
G_{t,\omega}=P_{t,\omega}^{d}-P_{t,\omega}^{c}
\]

This variable is used only to express the robustness penalties clearly.

---

## C9 — Absolute exposure linearisation
**Added by [Rec 2]**
\[
z_{t,\omega}\ge G_{t,\omega}
\]
\[
z_{t,\omega}\ge -G_{t,\omega}
\]
\[
z_{t,\omega}\ge 0
\]

Thus \(z_{t,\omega}\) becomes the absolute-value envelope for net energy exposure.

---

## C10 — Dispatch swing linearisation
**Added by [Rec 2]**

For the first interval of the rolling horizon \(t=k\):
\[
s_{k,\omega}\ge G_{k,\omega}
\]
\[
s_{k,\omega}\ge -G_{k,\omega}
\]

For later intervals \(t>k\):
\[
s_{t,\omega}\ge G_{t,\omega}-G_{t-1,\omega}
\]
\[
s_{t,\omega}\ge -(G_{t,\omega}-G_{t-1,\omega})
\]
\[
s_{t,\omega}\ge 0
\]

### Why this change? — [Rec 2]
This penalises abrupt schedule changes and reduces the model’s tendency to flip between extreme charge/discharge positions when spot forecasts shift.

---

## C11 — CVaR loss constraints
**Added by [Rec 4]**

Define scenario loss:
\[
L_\omega=-\Pi_\omega
\]

Then enforce:
\[
\xi_\omega \ge L_\omega-\zeta
\]
\[
\xi_\omega \ge 0
\]

These constraints produce:
\[
\mathrm{CVaR}_\beta(L)
=
\zeta+\frac{1}{1-\beta}\sum_{\omega\in\Omega} p_\omega \xi_\omega
\]

---

## C12 — First-interval non-anticipativity
**Added by [Rec 4]**

Because only the first interval action is executed before the next re-optimisation, current-interval decisions must be the same across scenarios. Therefore for all \(\omega,\omega'\in\Omega\):

\[
P_{k,\omega}^{d}=P_{k,\omega'}^{d}
\]
\[
P_{k,\omega}^{c}=P_{k,\omega'}^{c}
\]
\[
A_{k,f,\omega}=A_{k,f,\omega'}\qquad \forall f\in\mathcal F
\]
\[
u_{k,\omega}=u_{k,\omega'}
\]

The same can be imposed on \(G_{k,\omega}\) if desired, but it already follows from the equalities above.

### Why this change? — [Rec 4]
Without non-anticipativity, each scenario could choose a different current action, which is not operationally executable.

---

# 6. Complete refined optimisation model

At each decision epoch \(k\), solve:

\[
\max
\sum_{\omega\in\Omega} p_\omega
\left[
\sum_{t\in\mathcal H_k}
(P_{t,\omega}^d-P_{t,\omega}^c)\Delta t \, LF \, \tilde\rho_{t,\omega}
+
\sum_{t\in\mathcal H_k}\sum_{f\in\mathcal F}
A_{t,f,\omega}\hat\alpha_{t,f,\omega}\Delta t
-
c^{\mathrm{deg}}\sum_{t\in\mathcal H_k}(P_{t,\omega}^d+P_{t,\omega}^c)\Delta t
-
\lambda_{\mathrm{exp}}\sum_{t\in\mathcal H_k} z_{t,\omega}\Delta t
-
\lambda_{\mathrm{sw}}\sum_{t\in\mathcal H_k} s_{t,\omega}
\right]
-
\Gamma\left(
\zeta+\frac{1}{1-\beta}\sum_{\omega\in\Omega}p_\omega \xi_\omega
\right)
\]

subject to:

### Physical operation
\[
P_{t,\omega}^{d} \le \bar P^{d} u_{t,\omega}
\]
\[
P_{t,\omega}^{c} \le \bar P^{c}(1-u_{t,\omega})
\]
\[
0\le P_{t,\omega}^{d}\le \bar P^{d}
\]
\[
0\le P_{t,\omega}^{c}\le \bar P^{c}
\]

### Joint energy–FCAS power with safety margin
\[
P_{t,\omega}^{d}+\sum_{f\in\mathcal F^+}A_{t,f,\omega}\le \bar P^{d}-m_P
\]
\[
P_{t,\omega}^{c}+\sum_{f\in\mathcal F^-}A_{t,f,\omega}\le \bar P^{c}-m_P
\]

### FCAS enablement
\[
A_{t,f,\omega}\le UEL_f-P_{t,\omega}^{d},\qquad f\in\mathcal F^+
\]
\[
A_{t,f,\omega}\le P_{t,\omega}^{c}-LEL_f,\qquad f\in\mathcal F^-
\]
\[
A_{t,f,\omega}\ge 0,\qquad f\in\mathcal F
\]

### SoC dynamics
\[
E_{t,\omega}
=
E_{t-1,\omega}
+
\left(\eta^c P_{t,\omega}^c-\frac{P_{t,\omega}^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal F^+}\frac{A_{t,f,\omega}\tau_f}{\eta^d}
\]

### SoC usable bounds
\[
\underline E+m_E \le E_{t,\omega}\le \bar E-m_E
\]

### Start-of-day stricter reserve
\[
\underline E+m_{E0}\le E_{0,\omega}\le \bar E-m_{E0}
\]

### Net exposure and swing definitions
\[
G_{t,\omega}=P_{t,\omega}^d-P_{t,\omega}^c
\]
\[
z_{t,\omega}\ge G_{t,\omega},\qquad z_{t,\omega}\ge -G_{t,\omega}
\]
For \(t=k\):
\[
s_{k,\omega}\ge G_{k,\omega},\qquad s_{k,\omega}\ge -G_{k,\omega}
\]
For \(t>k\):
\[
s_{t,\omega}\ge G_{t,\omega}-G_{t-1,\omega}
\]
\[
s_{t,\omega}\ge -(G_{t,\omega}-G_{t-1,\omega})
\]

### CVaR constraints
\[
L_\omega=-\Pi_\omega
\]
\[
\xi_\omega\ge L_\omega-\zeta
\]
\[
\xi_\omega\ge 0
\]

### First-interval non-anticipativity
\[
P_{k,\omega}^{d}=P_{k,\omega'}^{d},\quad
P_{k,\omega}^{c}=P_{k,\omega'}^{c},\quad
A_{k,f,\omega}=A_{k,f,\omega'},\quad
u_{k,\omega}=u_{k,\omega'}
\]
for all \(\omega,\omega'\in\Omega\), \(f\in\mathcal F\).

Then **execute only the first-interval decision** and roll forward to the next interval with updated forecasts and realised SoC. This execution rule is the core operational change from **[Rec 4]**.

---

# 7. Comparative explanation: before vs after

## 7.1 Spot arbitrage treatment
### Before
The model fully trusted the point forecast:
\[
\Pi^E=\sum_t (P_t^d-P_t^c)\Delta t LF \hat\rho_t
\]

### After — [Rec 1]
The model uses:
\[
\Pi^{E,\mathrm{rob}}=\sum_t (P_t^d-P_t^c)\Delta t LF \, \delta^{\mathrm{arb}} w_\rho(\hat\rho_t-b_\rho)
\]

### Effect
- reduces exposure to forecast bias and unreliability,
- can completely switch off arbitrage when the forecast remains invalid,
- directly targets the objective-row instability diagnosed in R708–R714.

---

## 7.2 Robustness control in objective
### Before
Only degradation cost penalised dispatch aggressiveness.

### After — [Rec 2]
The objective additionally penalises:
\[
\lambda_{\mathrm{exp}}\sum_t z_t\Delta t
\quad\text{and}\quad
\lambda_{\mathrm{sw}}\sum_t s_t
\]

### Effect
- discourages large forecast-sensitive net energy positions,
- reduces abrupt mode reversals,
- improves realised profit stability when spot forecasts are wrong.

---

## 7.3 Physical safety margins
### Before
The full physical envelope was available immediately:
\[
\underline E\le E_t\le \bar E,\qquad
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d,\qquad
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After — [Rec 3]
Usable bounds are tightened:
\[
\underline E+m_E \le E_t\le \bar E-m_E
\]
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d-m_P
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-m_P
\]
and start-of-day SoC must satisfy:
\[
\underline E+m_{E0}\le E_0^{\mathrm{plan}}\le \bar E-m_{E0}
\]

### Effect
- creates slack at interval 0,
- reduces active-set flips on physical boundary constraints,
- prevents small early forecast errors from propagating into large SoC distortions.

---

## 7.4 Optimisation architecture
### Before
One deterministic 48-interval D-2 solve, fixed for the entire day.

### After — [Rec 4]
Rolling scenario-based optimisation:
\[
\max \sum_{\omega}p_\omega \Pi_\omega-\Gamma\,\mathrm{CVaR}_\beta(L)
\]
with only the current interval committed and later intervals re-optimised.

### Effect
- corrects early forecast misses rather than locking them into the whole day,
- handles serially correlated forecast error more appropriately,
- reduces the propagation of early SoC and dispatch errors.

---

# 8. Recommended parameter settings from the report

Using only report-supported values:

## From [Rec 1]
\[
b_\rho=15.0\ \$/\text{MWh},\qquad
w_\rho=0.25
\]
Emergency condition:
\[
\delta^{\mathrm{arb}}=0
\]
if rolling validation remains above MAE 25 or MAPE 40.

## From [Rec 2]
\[
\lambda_{\mathrm{exp}}=8.0,\qquad
\lambda_{\mathrm{sw}}=4.0
\]

## From [Rec 3]
\[
m_E=2.5\ \text{MWh},\qquad
m_{E0}=5.0\ \text{MWh},\qquad
m_P=5.0\ \text{MW}
\]

## From [Rec 4]
\[
H=12 \text{ intervals}
\]
as the recommended example horizon length.  
Scenario design is low/base/high spot-price paths with probabilities \(p_\omega\), as explicitly suggested by the recommendation.

---

# 9. Final refined strategy in natural language

At each trading interval, the BESS re-solves a short-horizon co-optimisation problem across multiple spot-price scenarios. It still co-optimises spot energy and all 10 FCAS services, but no longer trusts the spot forecast at full value. Instead, spot arbitrage revenue is bias-corrected and strongly down-weighted, and it is fully disabled if the forecast remains in the invalid regime. The model also penalises large net energy exposure and abrupt changes in net dispatch, so it does not chase uncertain spreads aggressively. In addition, it keeps explicit SoC and power headroom buffers, especially at the start of the day, to avoid operating too close to hard physical limits. After solving, it commits only the first interval’s decision, observes updated conditions, and then re-optimises again.

This refined strategy is a complete executable decision logic and reflects exactly the four recommendations:
- **[Rec 1]** robust/disabled arbitrage weighting,
- **[Rec 2]** robustness penalties,
- **[Rec 3]** SoC and headroom safety margins,
- **[Rec 4]** rolling scenario-based optimisation.

If you want, I can next present this as a **clean formal model specification** in compact paper-style notation, or as a **step-by-step operational decision flow** for traders.
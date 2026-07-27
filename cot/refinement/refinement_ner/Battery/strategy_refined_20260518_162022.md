# Refined BESS Dual-Market Bidding Optimisation Model

Below is the **refined complete decision logic** obtained by modifying the current model **only where explicitly supported by the recommendation report**.  
All changes are marked with their source recommendation IDs.  
Any logic not mentioned in the recommendations is stated as **unchanged**.

---

## 1. Refinement scope and guiding interpretation

The recommendation report requires five specific changes:

- **[Rec 1]** replace the fully trusted deterministic spot arbitrage objective term by a **forecast-reliability-gated** spot term, with **immediate deployment setting \(w_t^E=0\)**.
- **[Rec 2]** add an **explicit early-horizon SOC safety margin**.
- **[Rec 3]** introduce **explicit robust headroom reservation** in the energy–FCAS coupling constraints.
- **[Rec 4]** increase the **effective degradation coefficient** when spot forecast reliability is low.
- **[Rec 5]** upgrade from a **single deterministic scenario** to a **scenario-based robust optimisation** with common first-stage bids and downside control.

Because the output must be a **complete and executable decision logic**, the refined strategy below incorporates all five recommendations into one unified model. This is consistent with the report’s roadmap, where Rec 5 is the strategic endpoint and Recs 1–4 remain valid overlays within that framework.

---

# 2. Updated notation and definitions

## 2.1 Sets and indices

The following original sets remain **unchanged**:

- Trading intervals:
  \[
  \mathcal{T}=\{1,\dots,48\}
  \]
- FCAS services:
  \[
  \mathcal{F}=\{0,\dots,9\}
  \]
- Raise FCAS services:
  \[
  \mathcal{F}^+=\{0,2,4,6,8\}
  \]
- Lower FCAS services:
  \[
  \mathcal{F}^-=\{1,3,5,7,9\}
  \]

### New set introduced by [Rec 5]

- **Spot-price scenario set**:
  \[
  \mathcal{S}=\{1,\dots,S\}
  \]
  where each \(s\in\mathcal{S}\) is a plausible spot-price realization.

---

## 2.2 Known parameters

All original physical plant parameters, FCAS response times, market-rule parameters, and FCAS price forecast input remain **unchanged**, except where additions below are required by the recommendations.

### 2.2.1 Original inputs retained unchanged

- Spot-price forecast form is retained as a forecast input, but no longer fully trusted:
  \[
  \hat{\rho}_t
  \]
- FCAS price forecast:
  \[
  \hat{\alpha}_{t,f}
  \]
- Battery parameters:
  \[
  \bar P^d,\;\bar P^c,\;\bar E,\;\underline E,\;\eta^d,\;\eta^c,\;E_0,\;c^{\mathrm{deg}}
  \]
- Market parameters:
  \[
  \Delta t,\;LF,\;\bar\lambda,\;\underline\lambda,\;UEL_f,\;LEL_f,\;\tau_f
  \]

### 2.2.2 New parameters from the recommendations

#### [Rec 1] Spot objective reliability weight

Define a **spot objective weight**:
\[
w_t^E \in [0,1], \qquad \forall t\in\mathcal{T}
\]

Interpretation:
- \(w_t^E=1\): full trust in the spot forecast at interval \(t\)
- \(w_t^E=0\): no spot arbitrage contribution from the forecast at interval \(t\)

**Immediate deployment required by [Rec 1]:**
\[
w_t^E = 0,\qquad \forall t\in\mathcal{T}
\]

This preserves the forecast-input form while gating its use.

---

#### [Rec 5] Scenario-based spot-price inputs

For each scenario \(s\in\mathcal{S}\), define:
\[
\rho_{t,s}, \qquad \forall t\in\mathcal{T},\; s\in\mathcal{S}
\]
as the spot price in scenario \(s\).

Scenario probabilities:
\[
p_s \ge 0,\qquad \sum_{s\in\mathcal{S}} p_s = 1
\]

Robustness parameters:
- CVaR confidence level:
  \[
  \beta \in (0,1)
  \]
- downside-risk penalty weight:
  \[
  \lambda_{\mathrm{rob}} \ge 0
  \]

---

#### [Rec 2] Early-horizon SOC margin parameters

Define lower and upper SOC safety margins:
\[
m_t^{low}\ge 0,\qquad m_t^{up}\ge 0,\qquad \forall t\in\mathcal{T}
\]

Recommended front-loaded setting from the report:
\[
m_t^{low}=m_t^{up}=
\begin{cases}
5, & t=1,2,3,4\\
2.5, & t=5,6,7,8\\
0, & t=9,\dots,48
\end{cases}
\quad \text{MWh}
\]

---

#### [Rec 3] Robust headroom reservation parameters

Define required minimum headroom reserve:
\[
h_t \ge 0,\qquad \forall t\in\mathcal{T}
\]

Recommended front-loaded setting:
\[
h_t=
\begin{cases}
5, & t=1,2,3,4\\
2.5, & t=5,6,7,8\\
0, & t=9,\dots,48
\end{cases}
\quad \text{MW}
\]

---

#### [Rec 4] Effective degradation multiplier

Define a multiplicative adjustment:
\[
\kappa \ge 1
\]

When spot forecast reliability is low, [Rec 4] recommends:
\[
\kappa = 2.0
\]

Hence the effective degradation coefficient becomes
\[
c_{\mathrm{eff}}^{\mathrm{deg}} = \kappa\, c^{\mathrm{deg}}
\]

Immediate unreliable-forecast setting:
\[
c_{\mathrm{eff}}^{\mathrm{deg}} = 2.0 \times c^{\mathrm{deg}}
\]

---

## 2.3 Decision variables

### 2.3.1 Original first-stage bidding variables retained unchanged

These decisions remain the submitted day-ahead quantity decisions and are now interpreted as **common first-stage decisions across all scenarios** under [Rec 5]:

\[
P_t^d \in [0,\bar P^d],\qquad \forall t\in\mathcal{T}
\]
\[
P_t^c \in [0,\bar P^c],\qquad \forall t\in\mathcal{T}
\]
\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal{T},\; f\in\mathcal{F}
\]
\[
u_t\in\{0,1\},\qquad \forall t\in\mathcal{T}
\]
\[
E_t\in[\underline E,\bar E],\qquad \forall t\in\mathcal{T}
\]

These variable meanings are **unchanged**.

---

### 2.3.2 New decision variables from [Rec 3]

Introduce explicit headroom reservation variables:

\[
H_t^+ \ge 0,\qquad \forall t\in\mathcal{T}
\]
\[
H_t^- \ge 0,\qquad \forall t\in\mathcal{T}
\]

where:
- \(H_t^+\): reserved discharge-side headroom for robustness
- \(H_t^-\): reserved charge-side headroom for robustness

---

### 2.3.3 New auxiliary variables from [Rec 5] for CVaR

Define scenario profit:
\[
\Pi_s,\qquad \forall s\in\mathcal{S}
\]

Define CVaR auxiliary variables:
- VaR-like threshold:
  \[
  \zeta \in \mathbb{R}
  \]
- scenario shortfall variables:
  \[
  \xi_s \ge 0,\qquad \forall s\in\mathcal{S}
  \]

Loss in scenario \(s\) is defined as:
\[
L_s = -\Pi_s
\]

The CVaR of loss at level \(\beta\) is represented by:
\[
\mathrm{CVaR}_{\beta}(L)=\zeta+\frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s\,\xi_s
\]
with
\[
\xi_s \ge L_s-\zeta = -\Pi_s-\zeta
\]

---

# 3. Updated intermediate expressions

The original adjusted gross energy definition remains **unchanged**:

\[
AGE_t = (P_t^d - P_t^c)\Delta t
\]

For each scenario \(s\), define scenario-specific spot revenue:
\[
\Pi_s^E = \sum_{t\in\mathcal{T}} w_t^E (P_t^d - P_t^c)\Delta t\,LF\,\rho_{t,s}
\]

FCAS revenue remains deterministic under the current report assumptions and is therefore common across scenarios:
\[
\Pi^A = \sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
\]

Degradation cost becomes:
\[
C^{\mathrm{deg}} = c_{\mathrm{eff}}^{\mathrm{deg}} \sum_{t\in\mathcal{T}} (P_t^d + P_t^c)\Delta t
\]

Scenario profit:
\[
\Pi_s = \Pi_s^E + \Pi^A - C^{\mathrm{deg}},\qquad \forall s\in\mathcal{S}
\]

---

# 4. Updated constraint set

## C1 — Charge/discharge mutual exclusivity

**Unchanged** from the original model:

\[
P_t^d \le \bar P^d\, u_t,\qquad \forall t\in\mathcal{T}
\]
\[
P_t^c \le \bar P^c\, (1-u_t),\qquad \forall t\in\mathcal{T}
\]

---

## C2 — Power bounds

**Unchanged**:

\[
0 \le P_t^d \le \bar P^d,\qquad \forall t\in\mathcal{T}
\]
\[
0 \le P_t^c \le \bar P^c,\qquad \forall t\in\mathcal{T}
\]

---

## C3 — Joint energy–FCAS power capacity with explicit robust headroom reservation  
**Modified by [Rec 3]**

### Before
Original formulation:
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} \le \bar P^c
\]

### After
Add explicit reserve variables \(H_t^+\) and \(H_t^-\):

\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} + H_t^+ \le \bar P^d,\qquad \forall t\in\mathcal{T}
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} + H_t^- \le \bar P^c,\qquad \forall t\in\mathcal{T}
\]

and impose minimum reserve:
\[
H_t^+ \ge h_t,\qquad \forall t\in\mathcal{T}
\]
\[
H_t^- \ge h_t,\qquad \forall t\in\mathcal{T}
\]

### Why this changes
- **Source:** [Rec 3]
- **Causal logic:** The report found repeated sensitivity and active-set flips in the shared headroom constraints because the deterministic model used all available power headroom. By forcing explicit reserve \(H_t^+, H_t^-\), the optimiser can no longer sit exactly on the fragile power-sharing boundary in early intervals.
- **Expected effect:** lower sensitivity in R169/R171/R167/R173 and fewer early-interval binding flips.

---

## C4 — FCAS enablement limits

The original FCAS enablement logic is **retained unchanged**, because the recommendations do not ask to remove or reformulate it directly.

For raise services:
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall t\in\mathcal{T},\; f\in\mathcal{F}^+
\]

For lower services:
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall t\in\mathcal{T},\; f\in\mathcal{F}^-
\]

Non-negativity:
\[
A_{t,f}\ge 0,\qquad \forall t\in\mathcal{T},\; f\in\mathcal{F}
\]

### Note on interaction
[Rec 3] changes the effective feasible region indirectly through C3 by reserving headroom. C4 itself remains **unchanged**.

---

## C5 — State of charge dynamics

**Unchanged** structurally:

\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal{T}
\]

with given initial condition \(E_0\).

The report explicitly states that the SOC dynamics are mathematically appropriate; the issue is insufficient margin, not wrong dynamics. Hence only the operating bounds are modified, not the dynamic equation.

---

## C6 — Physical SOC bounds

The original physical bounds remain **unchanged**:

\[
\underline E \le E_t \le \bar E,\qquad \forall t\in\mathcal{T}
\]

These remain valid physical limits.

---

## C7 — Early-horizon buffered SOC operating bounds  
**Added by [Rec 2]**

### Before
Only physical SOC bounds:
\[
\underline E \le E_t \le \bar E
\]

### After
Add front-loaded buffered operating constraints:
\[
E_t \ge \underline E + m_t^{low},\qquad \forall t\in\mathcal{T}
\]
\[
E_t \le \bar E - m_t^{up},\qquad \forall t\in\mathcal{T}
\]

with the recommended values:
\[
m_t^{low}=m_t^{up}=
\begin{cases}
5, & t=1,\dots,4\\
2.5, & t=5,\dots,8\\
0, & t=9,\dots,48
\end{cases}
\]

### Why this changes
- **Source:** [Rec 2]
- **Causal logic:** The report shows the actual system repeatedly hits the SOC boundary earlier than the predicted case, especially at interval \([0]\). The physical bound is therefore too brittle as an operating bound. A front-loaded buffer prevents the model from planning too close to the true effective boundary.
- **Expected effect:** fewer hidden early-horizon SOC binding events and reduced sensitivity in R166.

---

## C8 — Scenario profit definition  
**Added by [Rec 5], with [Rec 1] and [Rec 4] embedded**

For each scenario \(s\in\mathcal{S}\):
\[
\Pi_s =
\sum_{t\in\mathcal{T}}
\left[
w_t^E (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
+ \sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c_{\mathrm{eff}}^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
\]

This is an accounting definition linking first-stage bids to each scenario’s realized spot-price value.

### Important immediate deployment setting from [Rec 1]
\[
w_t^E = 0,\qquad \forall t
\]

So in immediate operation, the scenario dependence in \(\Pi_s\) is suppressed on the spot term because spot arbitrage is intentionally disabled until forecast quality is revalidated.

---

## C9 — CVaR loss representation  
**Added by [Rec 5]**

Define scenario loss:
\[
L_s = -\Pi_s,\qquad \forall s\in\mathcal{S}
\]

Introduce CVaR constraints:
\[
\xi_s \ge -\Pi_s - \zeta,\qquad \forall s\in\mathcal{S}
\]
\[
\xi_s \ge 0,\qquad \forall s\in\mathcal{S}
\]

These constraints create the tail-risk measure used in the objective.

### Why this changes
- **Source:** [Rec 5]
- **Causal logic:** The report found that one deterministic path cannot absorb heavy-tailed forecast uncertainty. CVaR penalizes poor tail outcomes and makes the optimisation distribution-aware rather than path-specific.
- **Expected effect:** reduced large dual swings in the R707/R708/R709/R710 cluster and better worst-day performance.

---

# 5. Updated objective function

## 5.1 Before refinement

Original objective:
\[
\max \Pi = \Pi^E + \Pi^A - C^{\mathrm{deg}}
\]
with
\[
\Pi^E=\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

This fully trusted a single deterministic spot-price forecast.

---

## 5.2 After refinement

### Unified refined objective  
**Modified by [Rec 1], [Rec 4], and [Rec 5]**

\[
\max \quad
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{rob}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
\]

where, for each scenario \(s\),
\[
\Pi_s =
\sum_{t\in\mathcal{T}}
\left[
w_t^E (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
+ \sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c_{\mathrm{eff}}^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
\]

with
\[
c_{\mathrm{eff}}^{\mathrm{deg}}=\kappa c^{\mathrm{deg}}
\]
and under current unreliable-forecast conditions:
\[
w_t^E = 0,\qquad \forall t
\]
\[
\kappa = 2.0
\]

---

## 5.3 Immediate-deployment objective form

Because [Rec 1] explicitly requires immediate deployment with zero spot weight, the practical current objective simplifies to:

\[
\max \quad
\sum_{s\in\mathcal{S}} p_s
\sum_{t\in\mathcal{T}}
\left[
\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c_{\mathrm{eff}}^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
-
\lambda_{\mathrm{rob}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
\]

Since the term inside the first expectation is identical across scenarios when \(w_t^E=0\), this is equivalent to maximizing FCAS revenue net of the strengthened degradation penalty, while controlling downside risk through the scenario-based robust layer.

### Interpretation
- **[Rec 1]:** removes deterministic trust in spot arbitrage.
- **[Rec 4]:** increases the cost of speculative cycling through \(c_{\mathrm{eff}}^{\mathrm{deg}}=2c^{\mathrm{deg}}\).
- **[Rec 5]:** changes the paradigm from single-path optimisation to scenario-based robust optimisation.

---

# 6. Complete refined optimisation model

The complete refined model is:

\[
\max_{P_t^d,P_t^c,A_{t,f},u_t,E_t,H_t^+,H_t^-,\Pi_s,\zeta,\xi_s}
\quad
\sum_{s\in\mathcal{S}} p_s \Pi_s
-
\lambda_{\mathrm{rob}}
\left(
\zeta + \frac{1}{1-\beta}\sum_{s\in\mathcal{S}} p_s \xi_s
\right)
\]

subject to, for all \(t\in\mathcal{T}\), \(f\in\mathcal{F}\), \(s\in\mathcal{S}\):

### Mutual exclusivity
\[
P_t^d \le \bar P^d u_t
\]
\[
P_t^c \le \bar P^c (1-u_t)
\]

### Power bounds
\[
0 \le P_t^d \le \bar P^d
\]
\[
0 \le P_t^c \le \bar P^c
\]

### Joint energy–FCAS capacity with robust headroom
\[
P_t^d + \sum_{f\in\mathcal{F}^+} A_{t,f} + H_t^+ \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal{F}^-} A_{t,f} + H_t^- \le \bar P^c
\]
\[
H_t^+ \ge h_t
\]
\[
H_t^- \ge h_t
\]

### FCAS enablement limits
\[
A_{t,f} \le UEL_f - P_t^d,\qquad f\in\mathcal{F}^+
\]
\[
A_{t,f} \le P_t^c - LEL_f,\qquad f\in\mathcal{F}^-
\]
\[
A_{t,f}\ge 0
\]

### SOC dynamics
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### Physical SOC bounds
\[
\underline E \le E_t \le \bar E
\]

### Buffered early-horizon SOC bounds
\[
E_t \ge \underline E + m_t^{low}
\]
\[
E_t \le \bar E - m_t^{up}
\]

### Scenario profit definition
\[
\Pi_s =
\sum_{t\in\mathcal{T}}
\left[
w_t^E (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
+ \sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
- c_{\mathrm{eff}}^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
\]

### CVaR constraints
\[
\xi_s \ge -\Pi_s - \zeta
\]
\[
\xi_s \ge 0
\]

### Variable domains
\[
u_t\in\{0,1\},\qquad
H_t^+,H_t^- \ge 0
\]

with parameter settings for current immediate deployment:
\[
w_t^E=0,\quad \forall t
\]
\[
c_{\mathrm{eff}}^{\mathrm{deg}} = 2c^{\mathrm{deg}}
\]
\[
m_t^{low}=m_t^{up}=
\begin{cases}
5,& t=1,\dots,4\\
2.5,& t=5,\dots,8\\
0,& t=9,\dots,48
\end{cases}
\]
\[
h_t=
\begin{cases}
5,& t=1,\dots,4\\
2.5,& t=5,\dots,8\\
0,& t=9,\dots,48
\end{cases}
\]

---

# 7. Comparative explanation: what changed vs. what stayed unchanged

## 7.1 Objective logic

### Change 1 — Spot arbitrage term is no longer fully trusted  
**Source: [Rec 1]**

**Before:**  
\[
\Pi^E=\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]
always entered the objective at full weight.

**After:**  
\[
\Pi_s^E=\sum_t w_t^E (P_t^d-P_t^c)\Delta t\,LF\,\rho_{t,s}
\]
with immediate setting
\[
w_t^E=0
\]

**Why:** the report explicitly states the spot forecast is invalid for arbitrage and recommends removing the arbitrage term from the objective immediately.

**Expected effect:** lower overreaction to false spreads and reduced stress on SOC/headroom constraints.

---

### Change 2 — Degradation penalty becomes reliability-dependent  
**Source: [Rec 4]**

**Before:**  
\[
C^{\mathrm{deg}} = c^{\mathrm{deg}}\sum_t (P_t^d+P_t^c)\Delta t
\]

**After:**  
\[
C^{\mathrm{deg}} = c_{\mathrm{eff}}^{\mathrm{deg}}\sum_t (P_t^d+P_t^c)\Delta t,
\qquad
c_{\mathrm{eff}}^{\mathrm{deg}}=\kappa c^{\mathrm{deg}}
\]
with current recommended value
\[
\kappa=2.0
\]

**Why:** when the spot signal is unreliable, throughput should be penalized more heavily to discourage speculative cycling.

**Expected effect:** lower unnecessary throughput and less extreme power/SOC sensitivity.

---

### Change 3 — Objective becomes scenario-based with downside-risk control  
**Source: [Rec 5]**

**Before:** one deterministic forecast path.

**After:** multiple spot-price scenarios with expected-profit minus CVaR-loss penalty:
\[
\max \sum_s p_s\Pi_s - \lambda_{\mathrm{rob}}\mathrm{CVaR}_\beta(L)
\]

**Why:** the dominant uncertainty is heavy-tailed and cannot be handled well by a single-scenario objective.

**Expected effect:** improved tail robustness and less marginal-value instability.

---

## 7.2 Constraint logic

### Change 4 — Add early-horizon SOC operating buffers  
**Source: [Rec 2]**

**Before:** only physical bounds:
\[
\underline E \le E_t \le \bar E
\]

**After:** physical bounds remain, plus buffered early-interval limits:
\[
\underline E + m_t^{low} \le E_t \le \bar E - m_t^{up}
\]

**Why:** actual SOC needs reached the boundary earlier than forecast, especially at day start.

**Expected effect:** reduced early-horizon brittle behavior and lower R166 sensitivity.

---

### Change 5 — Add explicit headroom reservation variables  
**Source: [Rec 3]**

**Before:** all discharge/charge headroom could be consumed by energy plus FCAS.

**After:** a configurable reserve must be held:
\[
P_t^d+\sum_{f\in\mathcal{F}^+}A_{t,f}+H_t^+ \le \bar P^d,\qquad H_t^+\ge h_t
\]
\[
P_t^c+\sum_{f\in\mathcal{F}^-}A_{t,f}+H_t^- \le \bar P^c,\qquad H_t^-\ge h_t
\]

**Why:** shared headroom constraints were repeatedly too tight under forecast error.

**Expected effect:** lower active-set flips and smoother energy–FCAS trade-off.

---

## 7.3 Logic explicitly unchanged

The following components remain **unchanged** because the recommendations did not call for their deletion or reformulation:

- direct quantity bidding structure
- 48-interval daily horizon
- FCAS service set and response times
- binary charge/discharge mode \(u_t\)
- power bounds on \(P_t^d\) and \(P_t^c\)
- FCAS enablement constraints C4
- SOC dynamic equation C5
- physical SOC bounds C6
- loss factor treatment \(LF\)
- FCAS forecast input form \(\hat\alpha_{t,f}\)

This follows the **Minimal Modification Principle**.

---

# 8. Decision flow of the refined strategy

For each trading day:

1. **Input forecasts and parameters**
   - FCAS price forecast \(\hat{\alpha}_{t,f}\)
   - spot-price scenarios \(\rho_{t,s}\) and probabilities \(p_s\)
   - battery parameters and market-rule parameters
   - robustness settings \(w_t^E\), \(m_t^{low},m_t^{up}\), \(h_t\), \(\kappa\), \(\lambda_{\mathrm{rob}},\beta\)

2. **Immediate current operating policy**
   - set
     \[
     w_t^E=0
     \]
   - set
     \[
     \kappa=2.0
     \]
   - apply front-loaded SOC and headroom margins as recommended

3. **Optimise one common first-stage bid schedule**
   - choose \(P_t^d,P_t^c,A_{t,f},u_t,E_t,H_t^+,H_t^-\) for all \(t\)

4. **Evaluate those same bids across all scenarios**
   - compute \(\Pi_s\) for every \(s\in\mathcal S\)

5. **Select the bid schedule that maximizes**
   - expected scenario profit
   - minus downside-risk penalty
   - while satisfying all physical, FCAS, SOC, and robustness constraints

This gives a complete executable decision logic over **all time periods** and **all scenarios**.

---

# 9. Final practical interpretation of the refined strategy

In natural language, the refined strategy is:

- **Do not trust the current spot forecast enough to drive arbitrage decisions** ([Rec 1]).  
  For now, the spot arbitrage objective contribution is switched off.

- **Keep the battery away from the SOC boundaries at the start of the day** ([Rec 2]).  
  Reserve 5 MWh of SOC buffer in the first 4 intervals and 2.5 MWh in the next 4 intervals.

- **Do not fully consume energy/FCAS power headroom in early intervals** ([Rec 3]).  
  Hold back 5 MW of discharge-side and charge-side headroom in the first 4 intervals and 2.5 MW in the next 4 intervals.

- **Make cycling more expensive when spot reliability is poor** ([Rec 4]).  
  Double the effective degradation penalty from \(20\$/\text{MWh}\) to \(40\$/\text{MWh}\).

- **Evaluate bids against a distribution of spot-price outcomes, not a single path** ([Rec 5]).  
  Optimise common bids using expected profit with a CVaR downside penalty.

So the refined model becomes a **more FCAS-led, robustness-protected, scenario-based bidding strategy** that preserves the original physical and market structure while directly addressing the forecast-driven fragility identified in the attribution report.
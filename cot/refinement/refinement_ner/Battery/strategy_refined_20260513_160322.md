## Refined Strategy Logic for the BESS Dual-Market Bidding Model

Below is the **refined complete optimization strategy** obtained by applying the improvement recommendations.  
I follow the report’s recommendations exactly, with every change explicitly linked to its source recommendation ID.

---

# 1. Refinement Scope and Implementation Status

To keep the model **complete and executable** while respecting the report’s roadmap and dependency logic, the refined model includes:

- **Implemented now**
  - **[Rec 1]** Disable deterministic spot arbitrage and use a forecast-quality-gated energy bidding layer
  - **[Rec 2]** Add SOC safety margins, with stricter protection at interval 0
  - **[Rec 3]** Introduce explicit reserve-headroom protection in spot-vs-FCAS capacity allocation
  - **[Rec 4]** Increase the effective throughput penalty during invalid forecast conditions

- **Not implemented yet; left unchanged for now**
  - **[Rec 5]** Robust/stochastic multi-scenario optimization  
    This is a later-stage replacement of the single-scenario paradigm. Since the current task is to provide a complete executable model while preserving the current forecast-input form unless changed, the base daily model remains **single-scenario deterministic**, but with the structural protections from Recs 1–4.  
    Thus, the current deterministic one-scenario structure is **unchanged for now except where modified by Recs 1–4**.

---

# 2. Updated Notation and Definitions

## 2.1 Sets and Indices

These are **unchanged**.

- \(\mathcal{T} = \{1,\dots,48\}\): 30-minute intervals in the trading day
- \(\mathcal{F} = \{0,\dots,9\}\): FCAS services
- \(\mathcal{F}^+ = \{0,2,4,6,8\}\): Raise FCAS services
- \(\mathcal{F}^- = \{1,3,5,7,9\}\): Lower FCAS services

FCAS response times \(\tau_f\) are **unchanged**.

---

## 2.2 Updated Parameters

The original physical and market parameters remain unless explicitly modified below.

## 2.2.1 Original parameters kept unchanged

The following inputs are **unchanged**:

- \(\hat{\alpha}_{t,f}\): FCAS price forecast
- \(\bar{P}^{d}, \bar{P}^{c}\): max discharge / charge power
- \(\bar{E}, \underline{E}\): physical energy bounds
- \(\eta^d, \eta^c\): efficiencies
- \(E_0\): initial SOC
- \(c^{\mathrm{deg}}\): base degradation coefficient
- \(\Delta t\), \(LF\), \(\bar{\lambda}\), \(\underline{\lambda}\), \(UEL_f\), \(LEL_f\), \(\tau_f\)

The spot price forecast input \(\hat{\rho}_t\) also remains available as an input, but its role in the objective is changed by **[Rec 1]**.

---

## 2.2.2 New parameters introduced

### A. Energy bidding gate parameters — **[Rec 1]**

To disable invalid deterministic spot arbitrage while preserving a gated framework for later re-activation:

- \(w_t^E \in [0,1]\): energy-arbitrage activation weight in interval \(t\)

Under the current invalid forecast regime, set:
\[
w_t^E = 0, \qquad \forall t \in \mathcal{T}
\]

Optionally for later re-enablement, the report suggests conservative thresholds:

- \(\rho^{\mathrm{sell}}_{\mathrm{thr}} = 150\) \$/MWh
- \(\rho^{\mathrm{buy}}_{\mathrm{thr}} = -50\) \$/MWh

and a filtered price signal \(\tilde{\rho}_t\), where energy bidding would only be activated in high-confidence intervals.  
**For the current regime, this filtering mechanism is defined but inactive because \(w_t^E=0\) for all \(t\).**

---

### B. SOC robustness buffer parameters — **[Rec 2]**

Introduce tightened operational SOC bounds:

- \(\delta^{low} = 5\) MWh: lower SOC safety buffer
- \(\delta^{high} = 5\) MWh: upper SOC safety buffer
- \(\delta^{0} = 7.5\) MWh: stricter interval-1 end SOC buffer

These create an operational SOC band strictly inside the physical band.

---

### C. Headroom protection parameters — **[Rec 3]**

Introduce minimum reserve-headroom requirements:

- \(h^+ = 5\) MW: minimum preserved discharge-side headroom
- \(h^- = 5\) MW: minimum preserved charge-side headroom

The report also mentions an optional headroom penalty coefficient:

- \(\gamma^{H} = 10\)

However, the recommendation says to use **either** a minimum-headroom constraint **or** a penalty on low headroom.  
To keep the change minimal and executable, I implement the **minimum-headroom constraints** only.  
So \(\gamma^H\) is **not used** in the refined model.

---

### D. Effective throughput penalty parameter — **[Rec 4]**

Introduce a robustness adder on throughput cost:

- \(c^{\mathrm{rob}} = 20\) \$/MWh

Define the effective throughput penalty:
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}} + c^{\mathrm{rob}}
\]

With the recommended values:
\[
c^{\mathrm{deg,eff}} = 20 + 20 = 40 \ \$/\text{MWh}
\]

---

## 2.3 Updated Decision Variables

## 2.3.1 Original decision variables retained

The following variables are **unchanged**:

- \(P_t^d \in [0,\bar P^d]\): discharge power
- \(P_t^c \in [0,\bar P^c]\): charge power
- \(A_{t,f} \ge 0\): FCAS enabled quantity
- \(u_t \in \{0,1\}\): discharge / charge-idle mode
- \(E_t\): end-of-interval SOC

---

## 2.3.2 New decision variables

### Explicit reserve-headroom variables — **[Rec 3]**

For every \(t \in \mathcal{T}\), introduce:

- \(H_t^+ \ge 0\): preserved discharge-side headroom (MW)
- \(H_t^- \ge 0\): preserved charge-side headroom (MW)

Interpretation:

- \(H_t^+\) is capacity intentionally withheld from the combined discharge-plus-raise-FCAS stack
- \(H_t^-\) is capacity intentionally withheld from the combined charge-plus-lower-FCAS stack

This is the new structural robustness mechanism required by **[Rec 3]**.

---

# 3. Updated Objective Function

## 3.1 Refined objective

By **[Rec 1]**, the spot arbitrage term is gated by \(w_t^E\), and under the current invalid forecast regime:
\[
w_t^E = 0 \quad \forall t
\]

By **[Rec 4]**, degradation cost is replaced by the stronger effective coefficient \(c^{\mathrm{deg,eff}}\).

Therefore the refined optimization problem is:

\[
\max \ \Pi
=
\sum_{t \in \mathcal{T}}
\left[
w_t^E (P_t^d - P_t^c)\Delta t \, LF \, \tilde{\rho}_t
+
\sum_{f \in \mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{\mathrm{deg,eff}}(P_t^d + P_t^c)\Delta t
\right]
\]

with
\[
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}} + c^{\mathrm{rob}}
\]

and, under the current invalid forecast regime,
\[
w_t^E = 0 \qquad \forall t
\]

So the objective currently reduces to:

\[
\max \ \Pi
=
\sum_{t \in \mathcal{T}}
\left[
\sum_{f \in \mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{\mathrm{deg,eff}}(P_t^d + P_t^c)\Delta t
\right]
\]

or equivalently,

\[
\max \ \Pi
=
\sum_{t \in \mathcal{T}}
\left[
\sum_{f \in \mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
40\,(P_t^d + P_t^c)\Delta t
\right]
\]

using the recommended parameter values.

---

## 3.2 Comparison against the original objective

### Original
\[
\max \sum_t \left[(P^d_t-P^c_t)\Delta t LF \hat{\rho}_t + \sum_f A_{t,f}\hat{\alpha}_{t,f}\Delta t - c^{deg}(P^d_t+P^c_t)\Delta t\right]
\]

### Refined
\[
\max \sum_t \left[w_t^E(P^d_t-P^c_t)\Delta t LF \tilde{\rho}_t + \sum_f A_{t,f}\hat{\alpha}_{t,f}\Delta t - c^{deg,eff}(P^d_t+P^c_t)\Delta t\right]
\]

### What changed and why

- **Spot arbitrage term gated to zero** — **[Rec 1]**  
  Because the report classifies \(P_E^{hat}\) as invalid, deterministic spot arbitrage is disabled:
  \[
  w_t^E = 0
  \]
  This removes the main causal channel:
  bad spot forecast \(\to\) wrong energy schedule \(\to\) binding flips and dual spikes.

- **Degradation penalty strengthened** — **[Rec 4]**  
  Replace \(c^{deg}\) by
  \[
  c^{deg,eff} = c^{deg}+c^{rob}=40
  \]
  to reduce excessive throughput and dampen forecast-driven cycling incentives.

- **Unchanged portion**  
  FCAS revenue remains **unchanged** in form.

---

# 4. Updated Constraint Set

## C1 — Charge/Discharge Mutual Exclusivity

**Unchanged**

\[
P^{d}_{t} \leq \bar{P}^{d} u_{t}, \qquad \forall t \in \mathcal{T}
\]

\[
P^{c}_{t} \leq \bar{P}^{c} (1-u_{t}), \qquad \forall t \in \mathcal{T}
\]

Reason: no recommendation requested modification of the mode logic.

---

## C2 — Power Bounds

**Unchanged**

\[
0 \leq P^{d}_{t} \leq \bar{P}^{d}, \qquad \forall t \in \mathcal{T}
\]

\[
0 \leq P^{c}_{t} \leq \bar{P}^{c}, \qquad \forall t \in \mathcal{T}
\]

Reason: no recommendation requested changing the physical power bounds directly.

---

## C3 — Joint Energy–FCAS Power Capacity Constraint

### Original
\[
P^{d}_{t} + \sum_{f \in \mathcal{F}^+} A_{t,f} \leq \bar{P}^{d}
\]
\[
P^{c}_{t} + \sum_{f \in \mathcal{F}^-} A_{t,f} \leq \bar{P}^{c}
\]

### Refined — **[Rec 3]**
Introduce explicit reserve headroom:

\[
P^{d}_{t} + \sum_{f \in \mathcal{F}^+} A_{t,f} + H_t^+ \leq \bar{P}^{d},
\qquad \forall t \in \mathcal{T}
\]

\[
P^{c}_{t} + \sum_{f \in \mathcal{F}^-} A_{t,f} + H_t^- \leq \bar{P}^{c},
\qquad \forall t \in \mathcal{T}
\]

with
\[
H_t^+ \ge 0,\qquad H_t^- \ge 0,\qquad \forall t \in \mathcal{T}
\]

### Additional minimum-headroom protection — **[Rec 3]**
\[
H_t^+ \ge h^+,\qquad \forall t \in \mathcal{T}
\]

\[
H_t^- \ge h^-,\qquad \forall t \in \mathcal{T}
\]

using recommended values
\[
h^+ = 5 \text{ MW}, \qquad h^- = 5 \text{ MW}
\]

### Why this change was made
Source: **[Rec 3]**

The original model treated headroom as a residual leftover.  
The refined model makes headroom an explicit robustness resource. This preserves some flexible capacity even if energy or FCAS incentives would otherwise exhaust it.

### Expected effect
This should reduce the probability that shared-capacity constraints become abruptly binding, especially in early intervals.

---

## C4 — FCAS Enablement Limits

**Unchanged**

For raise FCAS:
\[
A_{t,f} \le UEL_f - P_t^d,
\qquad \forall t \in \mathcal{T},\ \forall f \in \mathcal{F}^+
\]

For lower FCAS:
\[
A_{t,f} \le P_t^c - LEL_f,
\qquad \forall t \in \mathcal{T},\ \forall f \in \mathcal{F}^-
\]

and
\[
A_{t,f} \ge 0,
\qquad \forall t \in \mathcal{T},\ \forall f \in \mathcal{F}
\]

### Note on interpretation
These constraints remain structurally unchanged because the recommendation only required adding explicit headroom protection in the shared-capacity layer, not rewriting FCAS enablement logic.

---

## C5 — State of Charge Dynamics

**Unchanged**

\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f \in \mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t \in \mathcal{T}
\]

with given initial condition \(E_0\).

### Why unchanged
Source: **[Rec 2]** explicitly states the SOC formulation itself is appropriate; the problem is insufficient safety margin near the bounds, not the balance equation.

---

## C6 — SOC Bounds

### Original
\[
\underline{E} \le E_t \le \bar{E}, \qquad \forall t
\]

### Refined operational SOC bounds — **[Rec 2]**
For all intervals:
\[
\underline{E} + \delta^{low} \le E_t \le \bar{E} - \delta^{high},
\qquad \forall t \in \mathcal{T}
\]

with recommended values:
\[
\delta^{low}=5\text{ MWh}, \qquad \delta^{high}=5\text{ MWh}
\]

Thus operationally:
\[
10 \le E_t \le 45 \qquad \forall t \in \mathcal{T}
\]
given \(\underline E=5\), \(\bar E=50\).

---

## C7 — Stricter interval-1 end SOC protection

### New constraint — **[Rec 2]**
For the first interval end SOC:
\[
\underline{E} + \delta^0 \le E_1 \le \bar{E} - \delta^0
\]

with recommended value:
\[
\delta^0 = 7.5 \text{ MWh}
\]

Hence:
\[
12.5 \le E_1 \le 42.5
\]

### Why this change was made
Source: **[Rec 2]**

The report identifies repeated forecast-only binding flips at interval 0 / first end-of-interval SOC.  
This stricter first-interval protection reduces immediate inventory stress caused by wrong early energy positioning.

---

## C8 — Headroom variable non-negativity

### New constraint — **[Rec 3]**
\[
H_t^+ \ge 0,\qquad H_t^- \ge 0,\qquad \forall t \in \mathcal{T}
\]

This is already implied above, but listed explicitly for completeness.

---

# 5. Complete Refined Optimization Model

The refined single-day optimization model is:

\[
\max_{P_t^d,P_t^c,A_{t,f},u_t,E_t,H_t^+,H_t^-}
\quad
\sum_{t \in \mathcal{T}}
\left[
w_t^E(P_t^d-P_t^c)\Delta t LF \tilde{\rho}_t
+
\sum_{f \in \mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{\mathrm{deg,eff}}(P_t^d+P_t^c)\Delta t
\right]
\]

subject to, for all \(t \in \mathcal{T}\):

### Mode exclusivity
\[
P^{d}_{t} \leq \bar{P}^{d} u_{t}
\]
\[
P^{c}_{t} \leq \bar{P}^{c} (1-u_{t})
\]

### Power bounds
\[
0 \le P_t^d \le \bar P^d
\]
\[
0 \le P_t^c \le \bar P^c
\]

### Shared energy-FCAS-headroom capacity
\[
P^{d}_{t} + \sum_{f \in \mathcal{F}^+} A_{t,f} + H_t^+ \le \bar P^d
\]
\[
P^{c}_{t} + \sum_{f \in \mathcal{F}^-} A_{t,f} + H_t^- \le \bar P^c
\]

### Minimum preserved headroom
\[
H_t^+ \ge h^+
\]
\[
H_t^- \ge h^-
\]

### FCAS enablement limits
\[
A_{t,f} \le UEL_f - P_t^d, \qquad \forall f \in \mathcal{F}^+
\]
\[
A_{t,f} \le P_t^c - LEL_f, \qquad \forall f \in \mathcal{F}^-
\]
\[
A_{t,f} \ge 0, \qquad \forall f \in \mathcal{F}
\]

### SOC dynamics
\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f \in \mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### Tightened SOC bounds
\[
\underline E + \delta^{low} \le E_t \le \bar E - \delta^{high}
\]

### Extra first-interval SOC protection
\[
\underline E + \delta^{0} \le E_1 \le \bar E - \delta^{0}
\]

### Variable domains
\[
u_t \in \{0,1\}, \qquad
H_t^+ \ge 0,\qquad H_t^- \ge 0
\]

with
\[
w_t^E = 0 \quad \forall t,
\qquad
c^{\mathrm{deg,eff}} = c^{\mathrm{deg}} + c^{\mathrm{rob}} = 40,
\qquad
h^+=5,\ h^-=5,
\qquad
\delta^{low}=5,\ \delta^{high}=5,\ \delta^0=7.5
\]

---

# 6. Period-by-Period Decision Logic in Natural Language

For each interval \(t=1,\dots,48\), the optimizer now works as follows:

1. **Energy arbitrage is not allowed to drive the solution** — **[Rec 1]**  
   Since the current spot forecast is classified as invalid, the energy revenue term is switched off by setting \(w_t^E=0\).  
   Therefore, charging/discharging is no longer chosen to chase forecast spot spreads.

2. **FCAS remains monetized normally** — **unchanged except for interactions with new safeguards**  
   The optimizer still values FCAS enablement using \(\hat{\alpha}_{t,f}\).

3. **Battery throughput is penalized more strongly** — **[Rec 4]**  
   Any charging or discharging incurs the stronger effective cost \(c^{\mathrm{deg,eff}}=40\) \$/MWh, making unnecessary cycling less attractive.

4. **SOC must remain inside a tighter operating band** — **[Rec 2]**  
   The battery cannot use the full physical SOC range. Instead it must stay within the buffered band:
   \[
   \underline E + 5 \le E_t \le \bar E - 5
   \]
   and after the first interval it must satisfy the stricter bound:
   \[
   \underline E + 7.5 \le E_1 \le \bar E - 7.5
   \]

5. **Some power headroom must always be preserved** — **[Rec 3]**  
   On both the discharge/raise side and the charge/lower side, at least 5 MW is intentionally left unused:
   \[
   H_t^+ \ge 5,\qquad H_t^- \ge 5
   \]
   so the asset does not operate right at the capacity edge.

6. **Physical feasibility remains fully enforced** — **unchanged core logic**  
   Mutual exclusivity, SOC dynamics, FCAS enablement feasibility, and total power sharing all remain active.

---

# 7. Comparative Summary: Before vs After

## 7.1 Objective driver

### Before
Spot arbitrage and FCAS were jointly optimized using the point spot forecast \(\hat{\rho}_t\).

### After — **[Rec 1], [Rec 4]**
- Spot arbitrage is gated off:
  \[
  w_t^E=0
  \]
- FCAS remains active
- Throughput penalty is increased:
  \[
  c^{deg} \to c^{deg,eff}=40
  \]

**Expected effect:** much less incentive to take fragile energy positions based on invalid forecasts.

---

## 7.2 SOC treatment

### Before
Full physical range was usable:
\[
\underline E \le E_t \le \bar E
\]

### After — **[Rec 2]**
Operational buffered range:
\[
\underline E + 5 \le E_t \le \bar E - 5
\]
plus stricter first-interval bound:
\[
\underline E + 7.5 \le E_1 \le \bar E - 7.5
\]

**Expected effect:** lower chance of interval-0 / early-interval binding flips and extreme inventory shadow prices.

---

## 7.3 Spot-FCAS capacity sharing

### Before
Headroom was residual:
\[
P^d_t+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d,\qquad
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After — **[Rec 3]**
Headroom becomes explicit:
\[
P^d_t+\sum_{f\in\mathcal F^+}A_{t,f}+H_t^+\le \bar P^d
\]
\[
P^c_t+\sum_{f\in\mathcal F^-}A_{t,f}+H_t^-\le \bar P^c
\]
with
\[
H_t^+\ge 5,\qquad H_t^-\ge 5
\]

**Expected effect:** more robust preservation of flexibility and less shared-capacity instability.

---

## 7.4 What remains unchanged

The following logic is **unchanged** because the recommendations did not require alteration:

- binary charge/discharge mode structure
- basic power bounds
- FCAS service definitions and response-time parameters
- FCAS enablement limit structure in C4
- SOC balance equation
- D-2 fixed-for-day bidding structure
- single deterministic solve structure for now, pending later implementation of **[Rec 5]**

---

# 8. Recommendation Traceability Table

| Change | Recommendation ID | What changed | Why |
|---|---|---|---|
| Gate spot arbitrage term by \(w_t^E\), set \(w_t^E=0\) | **Rec 1** | Removes deterministic spot-arbitrage incentive under invalid forecast regime | Breaks the main failure channel from bad spot forecasts to wrong energy schedules |
| Introduce conservative future re-enable thresholds \(\rho_{\text{sell}}^{thr}, \rho_{\text{buy}}^{thr}\) | **Rec 1** | Defines forecast-quality-gated energy layer for later use | Allows future reactivation only in high-confidence intervals |
| Tighten SOC bounds with \(\delta^{low}, \delta^{high}\) | **Rec 2** | Replaces full SOC operating range with buffered range | Reduces SOC-bound sensitivity and active-set flips |
| Add stricter first-interval SOC protection \(\delta^0\) | **Rec 2** | Extra protection on first end-of-interval SOC | Targets repeated interval-0 binding instability |
| Add explicit headroom variables \(H_t^+, H_t^-\) | **Rec 3** | Makes reserve headroom an endogenous decision variable | Prevents energy/FCAS allocation from exhausting all flexibility |
| Add minimum headroom constraints \(H_t^+\ge h^+, H_t^-\ge h^-\) | **Rec 3** | Forces preserved slack on both sides | Direct robustness mechanism for shared-capacity constraints |
| Increase throughput penalty to \(c^{deg,eff}=c^{deg}+c^{rob}\) | **Rec 4** | Strengthens cycling deterrent | Reduces over-cycling and weak-spread chasing |
| Multi-scenario robust/stochastic formulation | **Rec 5** | **Not yet implemented; unchanged for now** | Report places it in later phase; current executable model remains deterministic baseline with safeguards |

---

# 9. Final Refined Strategy Statement

Under the current invalid spot-price forecast regime, the refined strategy is:

- **Do not optimize deterministic spot arbitrage**; set the energy-arbitrage weight to zero in every interval (**Rec 1**).
- **Optimize FCAS enablement subject to physical battery limits**, but with:
  - **tighter SOC operating buffers** throughout the day and stronger protection at the first interval (**Rec 2**),
  - **explicit preserved headroom** on both discharge and charge sides (**Rec 3**),
  - **a stronger effective throughput penalty** to suppress unnecessary cycling (**Rec 4**).
- Keep the remaining physical and market-feasibility logic **unchanged**.
- Leave the migration to a **multi-scenario downside-aware formulation** as a subsequent structural enhancement (**Rec 5**, not yet active).

If you want, I can next present this same refined strategy in a cleaner **“paper-style formulation”** with only the final equations and no commentary.
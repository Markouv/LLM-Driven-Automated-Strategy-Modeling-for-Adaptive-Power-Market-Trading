# Refined BESS Dual-Market Bidding Strategy Logic

Below is the refined optimisation strategy obtained by applying the recommendation report **exactly and traceably**. I keep the original **forecast-input form** as a **point-forecast optimisation model**, and only modify the parts explicitly requested by the recommendations.

---

# 1. Scope of Changes and Traceability

## Implemented changes

- **[R1]** Replace the deterministic spot-arbitrage term with a **robust spot objective** under price uncertainty.
- **[R2]** Add explicit **SOC reserve-capacity constraints**, including extra reserve at interval 1.
- **[R3]** Apply **bias correction and confidence haircut** to the spot-price point forecast before optimisation.
- **[R4]** Tighten **FCAS headroom** and, because [R2] is being deployed, keep SOC tightening through the explicit reserve mechanism rather than adding a second standalone SOC-margin layer.
- **[R5]** Change from one single full-day fixed solve to a **rolling-horizon point-forecast re-optimisation framework**.

## Unchanged logic

The following parts are **unchanged** unless modified below:

- Sets of trading intervals and FCAS services
- Battery physical parameters \((\bar P^d,\bar P^c,\bar E,\underline E,\eta^d,\eta^c,E_0,c^{\mathrm{deg}})\)
- FCAS forecast inputs \(\hat\alpha_{t,f}\)
- Energy/FCAS co-optimisation structure
- Mutual exclusivity logic using binary mode variable \(u_t\)
- Basic SOC transition physics
- FCAS revenue formulation
- Degradation cost formulation
- Point-forecast optimisation basis

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices

### Original sets: unchanged
- \(\mathcal T = \{1,\dots,48\}\): 30-minute intervals in a day
- \(\mathcal F = \{0,\dots,9\}\): FCAS services
- \(\mathcal F^+\): raise services
- \(\mathcal F^-\): lower services

## 2.2 New rolling-horizon indices and control parameters

### Added for [R5]
To convert the model from one fixed daily solve to rolling re-optimisation:

- \(k\): rolling decision time, i.e. the interval at which the model is re-solved
- \(H\): rolling-horizon length in intervals
- \(\mathcal T(k) = \{k, k+1, \dots, \min(k+H-1,48)\}\): optimisation horizon when solving at interval \(k\)
- \(s\): re-optimisation step size in intervals
- \(L\): number of near-term intervals whose decisions are treated as committed/frozen

Recommended values from [R5]:
- \(H \in [12,24]\)
- \(s = 1\)
- \(L \in [1,2]\)

---

# 3. Updated Input Parameters

## 3.1 Original market forecast inputs

### FCAS forecasts: unchanged
- \(\hat\alpha_{t,f}\): point forecast FCAS prices

### Spot-price forecast: modified by [R3] and then used by [R1]

The raw spot-price forecast \(\hat\rho_t\) is **no longer used directly**.

Instead, define a **bias-corrected and confidence-scaled spot forecast**:

\[
\rho_t^{corr} = \gamma_\rho \left(\hat\rho_t - MBE_\rho\right)
\qquad \forall t
\]

where:

- \(MBE_\rho\): estimated spot-price forecast bias  
- \(\gamma_\rho \in [0.7,0.9]\): confidence haircut factor

Recommended initial values from [R3]:
- \(MBE_\rho = -15.07\ \$/\text{MWh}\)

Since \(MBE_\rho<0\), this is equivalently:

\[
\rho_t^{corr} = \gamma_\rho (\hat\rho_t + 15.07)
\]

Recommended initial value:
- \(\gamma_\rho = 0.85\)

### Causal logic for [R3]
The report identifies systematic negative bias and excessive dispersion in \(P_E^{\hat{}}\). Therefore, before optimisation, the point forecast is shifted and shrunk so that the optimiser does not overreact to a distorted spot-price signal.

---

## 3.2 New robust-objective parameters

### Added for [R1]

Define:

- \(b_\rho\): additional robustness bias adjustment applied inside the robust price coefficient
- \(\sigma_\rho\): spot-price uncertainty scale
- \(\kappa_\rho\): uncertainty-aversion multiplier
- \(\lambda^{rob}\): penalty on net directional energy exposure

Recommended initial values from [R1]:
- \(b_\rho = 15.07\ \$/\text{MWh}\)
- \(\sigma_\rho = 40.77\ \$/\text{MWh}\)
- \(\kappa_\rho = 0.5\)
- \(\lambda^{rob} \in [10,15]\ \$/\text{MWh}\)

Using the corrected forecast \(\rho_t^{corr}\) from [R3], define the **robust spot coefficient**:

\[
\rho_t^{rob} = \rho_t^{corr} - b_\rho - \kappa_\rho \sigma_\rho \cdot \operatorname{sign}(\rho_t^{corr})
\qquad \forall t
\]

### Causal logic for [R1]
The deterministic objective was too sensitive to invalid spot-price forecasts. The robust coefficient reduces the effective value of directional arbitrage, and the explicit net-position penalty discourages fragile exposure.

---

## 3.3 New SOC reserve parameters

### Added for [R2]

Define:

- \(r^{down}_{base}\): baseline lower SOC reserve
- \(r^{up}_{base}\): baseline upper SOC reserve
- \(r^{down}_{0}\): extra lower SOC reserve in the first interval of each solve
- \(r^{up}_{0}\): extra upper SOC reserve in the first interval of each solve

Recommended initial values from [R2]:
- \(r^{down}_{base} = 2.0\ \text{MWh}\)
- \(r^{up}_{base} = 2.0\ \text{MWh}\)
- \(r^{down}_{0} = 3.0\ \text{MWh}\)
- \(r^{up}_{0} = 3.0\ \text{MWh}\)

For each interval \(t\) in a solve starting at \(k\), define:

\[
R_{k,t}^{down} = r^{down}_{base} + r^{down}_{0}\,\mathbf 1_{t=k}
\]

\[
R_{k,t}^{up} = r^{up}_{base} + r^{up}_{0}\,\mathbf 1_{t=k}
\]

### Causal logic for [R2]
The report shows repeated interval-0 fragility. Therefore, the refined strategy keeps explicit flexibility reserves in SOC, with extra protection at the start of each rolling solve.

---

## 3.4 New FCAS safety-margin parameters

### Added for [R4]

Define FCAS headroom margins:

- \(m^{raise}_{k,t}\): raise FCAS margin at interval \(t\) in solve \(k\)
- \(m^{lower}_{k,t}\): lower FCAS margin at interval \(t\) in solve \(k\)

Recommended from [R4]:
- base FCAS margin \(= 2\ \text{MW}\)
- extra interval-0 FCAS margin \(= 2\ \text{MW}\)

Hence:

\[
m^{raise}_{k,t} = m^{raise}_{base} + m^{raise}_{0}\,\mathbf 1_{t=k}
\]

\[
m^{lower}_{k,t} = m^{lower}_{base} + m^{lower}_{0}\,\mathbf 1_{t=k}
\]

with recommended initial values:
- \(m^{raise}_{base}=2\ \text{MW}\)
- \(m^{lower}_{base}=2\ \text{MW}\)
- \(m^{raise}_{0}=2\ \text{MW}\)
- \(m^{lower}_{0}=2\ \text{MW}\)

### Important traceability note
[R4] also mentions an optional small SOC-margin \(\delta_E\) **if [R2] is not yet deployed**. Since [R2] **is deployed here**, I do **not** add a second SOC-tightening layer, to avoid double-counting conservatism exactly as warned in the report.

---

# 4. Updated Decision Variables

## 4.1 Original decision variables

These remain **unchanged** within each optimisation solve:

- \(P^d_t \in [0,\bar P^d]\): discharge power
- \(P^c_t \in [0,\bar P^c]\): charge power
- \(A_{t,f} \ge 0\): FCAS offered quantity
- \(u_t \in \{0,1\}\): discharge/charge mode
- \(E_t \in [\underline E,\bar E]\): state of charge

## 4.2 Auxiliary variable for robust penalty

### Added for [R1]

To represent absolute net energy exposure, define:

- \(N_t \ge 0\): absolute net power exposure in interval \(t\)

with intended meaning:

\[
N_t = |P^d_t - P^c_t|
\]

This is needed because [R1] explicitly adds a penalty proportional to \(|P_t^d-P_t^c|\).

---

# 5. Refined Optimisation Structure

---

## 5.1 High-level change in decision flow

### Before
A **single D-2 full-day deterministic solve** produced all 48 interval decisions at once and kept them fixed.

### After [R5]
The strategy becomes a **rolling-horizon point-forecast re-optimisation**:

At each decision time \(k\):
1. Observe current realised SOC \(E_{k-1}^{real}\)
2. Update spot-price point forecast and FCAS forecasts over \(\mathcal T(k)\)
3. Apply [R3] spot bias correction and confidence haircut
4. Solve the refined robust optimisation over \(\mathcal T(k)\)
5. Implement only the committed near-term interval(s), typically the first \(L\) intervals
6. Move forward by \(s\) interval(s), update realised state, and repeat

### Causal logic for [R5]
This limits the propagation of early forecast errors into the entire day and reduces binary mode brittleness.

---

# 6. Refined Objective Function

## 6.1 Original FCAS and degradation terms: unchanged

### FCAS revenue term: unchanged
\[
\Pi^A = \sum_{t \in \mathcal T(k)} \sum_{f \in \mathcal F} A_{t,f}\,\hat\alpha_{t,f}\,\Delta t
\]

### Degradation cost term: unchanged
\[
C^{deg} = c^{deg}\sum_{t \in \mathcal T(k)} (P_t^d + P_t^c)\Delta t
\]

---

## 6.2 Spot revenue term: modified by [R1] and [R3]

### Before
\[
\Pi^E = \sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

### After
The spot-price coefficient is replaced by the corrected and robustified value:

\[
\Pi^{E,rob} = \sum_{t \in \mathcal T(k)} (P_t^d-P_t^c)\Delta t\,LF\,\rho_t^{rob}
\]

where

\[
\rho_t^{corr} = \gamma_\rho (\hat\rho_t - MBE_\rho)
\]

\[
\rho_t^{rob} = \rho_t^{corr} - b_\rho - \kappa_\rho \sigma_\rho \operatorname{sign}(\rho_t^{corr})
\]

---

## 6.3 New net-position robustness penalty

### Added for [R1]

\[
C^{rob} = \lambda^{rob}\sum_{t \in \mathcal T(k)} N_t \Delta t
\]

where \(N_t = |P_t^d-P_t^c|\).

This penalises directional net exposure regardless of sign.

---

## 6.4 Complete refined objective

For each rolling solve at time \(k\), the optimiser solves:

\[
\max \ \Pi_k
=
\Pi^{E,rob} + \Pi^A - C^{deg} - C^{rob}
\]

Expanded:

\[
\max \sum_{t \in \mathcal T(k)}
\left[
(P_t^d-P_t^c)\Delta t\,LF\,\rho_t^{rob}
+
\sum_{f \in \mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{deg}(P_t^d+P_t^c)\Delta t
-
\lambda^{rob}N_t\Delta t
\right]
\]

subject to the refined constraints below.

### Comparative explanation
- **Changed by [R1]:** the deterministic spot coefficient \(\hat\rho_t\) is replaced by \(\rho_t^{rob}\), and the penalty \(\lambda^{rob}N_t\Delta t\) is added.
- **Changed by [R3]:** the robust coefficient is built on the bias-corrected, confidence-scaled point forecast \(\rho_t^{corr}\), not on raw \(\hat\rho_t\).
- **Unchanged:** FCAS revenue and degradation cost remain structurally the same.

---

# 7. Refined Constraint Set

Below, constraints are written for a generic rolling solve at time \(k\), over \(t \in \mathcal T(k)\).

---

## C1 — Charge/discharge mutual exclusivity

### Unchanged
\[
P_t^d \le \bar P^d u_t, \qquad \forall t \in \mathcal T(k)
\]

\[
P_t^c \le \bar P^c (1-u_t), \qquad \forall t \in \mathcal T(k)
\]

### Comparative explanation
No change. [R5] changes the optimisation timing structure, not the binary exclusivity logic itself.

---

## C2 — Power bounds

### Unchanged
\[
0 \le P_t^d \le \bar P^d, \qquad \forall t \in \mathcal T(k)
\]

\[
0 \le P_t^c \le \bar P^c, \qquad \forall t \in \mathcal T(k)
\]

---

## C3 — Joint energy–FCAS power capacity constraint

### Unchanged
\[
P_t^d + \sum_{f\in\mathcal F^+} A_{t,f} \le \bar P^d, \qquad \forall t \in \mathcal T(k)
\]

\[
P_t^c + \sum_{f\in\mathcal F^-} A_{t,f} \le \bar P^c, \qquad \forall t \in \mathcal T(k)
\]

### Comparative explanation
No change. The original trapezoid-style sharing of energy and FCAS power capacity remains valid.

---

## C4 — FCAS enablement limits

### Before
\[
A_{t,f} \le UEL_f - P_t^d, \qquad f\in\mathcal F^+
\]

\[
A_{t,f} \le P_t^c - LEL_f, \qquad f\in\mathcal F^-
\]

### After [R4]
Add deterministic safety margins:

For raise FCAS:
\[
A_{t,f} \le UEL_f - P_t^d - m^{raise}_{k,t},
\qquad \forall t \in \mathcal T(k),\ \forall f\in\mathcal F^+
\]

For lower FCAS:
\[
A_{t,f} \le P_t^c - LEL_f - m^{lower}_{k,t},
\qquad \forall t \in \mathcal T(k),\ \forall f\in\mathcal F^-
\]

Non-negativity remains unchanged:
\[
A_{t,f} \ge 0,\qquad \forall t\in\mathcal T(k),\ \forall f\in\mathcal F
\]

with
\[
m^{raise}_{k,t} = m^{raise}_{base} + m^{raise}_{0}\mathbf 1_{t=k}
\]
\[
m^{lower}_{k,t} = m^{lower}_{base} + m^{lower}_{0}\mathbf 1_{t=k}
\]

### Comparative explanation
- **Changed by [R4]:** FCAS enablement is no longer scheduled to the full mechanical frontier.
- **Why:** the attribution report showed actual outcomes repeatedly needed extra headroom/footroom.
- **Expected effect:** fewer boundary-related active-set flips and less dual volatility.

---

## C5 — State of charge dynamics

### Unchanged in physical form
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t \in \mathcal T(k)
\]

### Rolling-horizon initial condition changed by [R5]
At each solve start \(k\), use the realised current SOC:

\[
E_{k-1} = E_{k-1}^{real}
\]

rather than relying on a single day-start initial condition for the full day.

### Comparative explanation
- **Unchanged:** SOC transition physics.
- **Changed by [R5]:** the initial state for each solve is refreshed from realised SOC.

---

## C6 — Physical SOC bounds

### Unchanged
\[
\underline E \le E_t \le \bar E, \qquad \forall t \in \mathcal T(k)
\]

### Comparative explanation
The physical battery bounds remain in place.

---

## C7 — Explicit SOC reserve-capacity constraints

### Added by [R2]

Lower reserve protection:
\[
E_t \ge \underline E + R_{k,t}^{down},
\qquad \forall t \in \mathcal T(k)
\]

Upper reserve protection:
\[
E_t \le \bar E - R_{k,t}^{up},
\qquad \forall t \in \mathcal T(k)
\]

where
\[
R_{k,t}^{down} = r^{down}_{base} + r^{down}_{0}\mathbf 1_{t=k}
\]
\[
R_{k,t}^{up} = r^{up}_{base} + r^{up}_{0}\mathbf 1_{t=k}
\]

### Comparative explanation
- **Before:** the optimiser could use the entire physical SOC range.
- **After [R2]:** a protected operational buffer is reserved inside the physical range.
- **Why:** the report diagnosed interval-0 fragility due to overconsumption of startup flexibility.
- **Effect:** the optimiser preserves both upward and downward flexibility, especially at the start of each rolling re-solve.

---

## C8 — Absolute net-position definition for robust penalty

### Added by [R1]

To model \(N_t = |P_t^d-P_t^c|\), impose:

\[
N_t \ge P_t^d - P_t^c, \qquad \forall t \in \mathcal T(k)
\]

\[
N_t \ge P_t^c - P_t^d, \qquad \forall t \in \mathcal T(k)
\]

\[
N_t \ge 0, \qquad \forall t \in \mathcal T(k)
\]

### Comparative explanation
These constraints are new and are required only because [R1] introduces a penalty on absolute net energy exposure.

---

## C9 — Rolling-horizon commitment/freeze logic

### Added by [R5]

At each rolling solve starting at \(k\), only decisions beyond the committed window may change. For intervals already committed from the prior solve, the near-term decisions are fixed.

For all committed intervals \(t \in \{k,\dots,k+L-1\}\) that must remain fixed from previous commitment, enforce:

\[
P_t^d = \bar P_{t}^{d,comm}
\]

\[
P_t^c = \bar P_{t}^{c,comm}
\]

\[
A_{t,f} = \bar A_{t,f}^{comm}, \qquad \forall f \in \mathcal F
\]

\[
u_t = \bar u_t^{comm}
\]

where \((\bar P_{t}^{d,comm},\bar P_{t}^{c,comm},\bar A_{t,f}^{comm},\bar u_t^{comm})\) are previously committed decisions.

### Comparative explanation
- **Before:** all 48 intervals were fixed from one initial solve.
- **After [R5]:** only the immediate committed window is fixed; the rest is re-optimised.
- This is the formal mechanism by which rolling-horizon re-optimisation is made executable.

---

# 8. Complete Refined Model at Each Rolling Solve

For each decision time \(k\), given:
- realised SOC \(E_{k-1}^{real}\),
- updated point forecasts \(\hat\rho_t,\hat\alpha_{t,f}\) for \(t \in \mathcal T(k)\),
- previously committed near-term decisions where applicable,

the strategy solves:

\[
\max_{\substack{P_t^d,P_t^c,A_{t,f},u_t,E_t,N_t}}
\sum_{t \in \mathcal T(k)}
\left[
(P_t^d-P_t^c)\Delta t\,LF\,\rho_t^{rob}
+
\sum_{f \in \mathcal F} A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{deg}(P_t^d+P_t^c)\Delta t
-
\lambda^{rob}N_t\Delta t
\right]
\]

subject to:

1. **Charge/discharge exclusivity**  
\[
P_t^d \le \bar P^d u_t,\quad
P_t^c \le \bar P^c(1-u_t)
\]

2. **Power bounds**  
\[
0 \le P_t^d \le \bar P^d,\quad
0 \le P_t^c \le \bar P^c
\]

3. **Joint energy–FCAS power sharing**  
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f} \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f} \le \bar P^c
\]

4. **Tightened FCAS enablement limits**  
\[
A_{t,f} \le UEL_f - P_t^d - m^{raise}_{k,t},
\quad f\in\mathcal F^+
\]
\[
A_{t,f} \le P_t^c - LEL_f - m^{lower}_{k,t},
\quad f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0
\]

5. **SOC dynamics**  
\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
- \sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

6. **Physical SOC bounds**  
\[
\underline E \le E_t \le \bar E
\]

7. **Operational SOC reserve constraints**  
\[
E_t \ge \underline E + R_{k,t}^{down}
\]
\[
E_t \le \bar E - R_{k,t}^{up}
\]

8. **Absolute net-position constraints**  
\[
N_t \ge P_t^d - P_t^c
\]
\[
N_t \ge P_t^c - P_t^d
\]
\[
N_t \ge 0
\]

9. **Rolling commitment/freeze constraints where applicable**  
\[
P_t^d = \bar P_{t}^{d,comm},\ 
P_t^c = \bar P_{t}^{c,comm},\ 
A_{t,f} = \bar A_{t,f}^{comm},\ 
u_t = \bar u_t^{comm}
\quad \text{for committed intervals}
\]

with
\[
\rho_t^{corr} = \gamma_\rho(\hat\rho_t - MBE_\rho)
\]
\[
\rho_t^{rob} = \rho_t^{corr} - b_\rho - \kappa_\rho \sigma_\rho \operatorname{sign}(\rho_t^{corr})
\]
\[
R_{k,t}^{down} = r^{down}_{base} + r^{down}_{0}\mathbf 1_{t=k}
\]
\[
R_{k,t}^{up} = r^{up}_{base} + r^{up}_{0}\mathbf 1_{t=k}
\]
\[
m^{raise}_{k,t} = m^{raise}_{base} + m^{raise}_{0}\mathbf 1_{t=k}
\]
\[
m^{lower}_{k,t} = m^{lower}_{base} + m^{lower}_{0}\mathbf 1_{t=k}
\]

---

# 9. End-to-End Refined Decision Logic

## Step 1: Forecast preprocessing [R3]
For each interval forecast entering a solve, transform raw spot-price point forecasts \(\hat\rho_t\) into:

\[
\rho_t^{corr} = \gamma_\rho(\hat\rho_t - MBE_\rho)
\]

This corrects systematic bias and shrinks forecast amplitude.

## Step 2: Robust coefficient construction [R1]
Convert corrected forecasts into robust spot coefficients:

\[
\rho_t^{rob} = \rho_t^{corr} - b_\rho - \kappa_\rho \sigma_\rho \operatorname{sign}(\rho_t^{corr})
\]

This reduces effective arbitrage valuation under uncertainty.

## Step 3: Rolling solve setup [R5]
At decision time \(k\), solve only over \(\mathcal T(k)\) using:
- current realised SOC,
- updated forecasts,
- frozen near-term committed decisions where relevant.

## Step 4: Optimisation with operational buffers [R2], [R4]
Within each solve:
- preserve SOC reserve buffers,
- apply FCAS headroom safety margins,
- optimise spot, FCAS, and degradation trade-offs under the robust objective.

## Step 5: Execution [R5]
Implement only the committed near-term decisions, then re-solve after \(s\) interval(s).

---

# 10. Before/After Summary of Changes

## Objective

### Before
\[
(P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

### After
\[
(P_t^d-P_t^c)\Delta t\,LF\,\rho_t^{rob}
-\lambda^{rob}N_t\Delta t
\]

**Source:** [R1], [R3]

---

## Spot forecast input treatment

### Before
Raw \(\hat\rho_t\) used directly.

### After
\[
\rho_t^{corr} = \gamma_\rho(\hat\rho_t - MBE_\rho)
\]

**Source:** [R3]

---

## SOC limits

### Before
Only physical bounds:
\[
\underline E \le E_t \le \bar E
\]

### After
Physical bounds remain, plus explicit operational reserves:
\[
E_t \ge \underline E + R_{k,t}^{down}
\]
\[
E_t \le \bar E - R_{k,t}^{up}
\]

**Source:** [R2]

---

## FCAS headroom

### Before
\[
A_{t,f} \le UEL_f - P_t^d,\quad
A_{t,f} \le P_t^c - LEL_f
\]

### After
\[
A_{t,f} \le UEL_f - P_t^d - m^{raise}_{k,t}
\]
\[
A_{t,f} \le P_t^c - LEL_f - m^{lower}_{k,t}
\]

**Source:** [R4]

---

## Time structure

### Before
One single full-day deterministic solve.

### After
Rolling-horizon re-optimisation with updated forecast and realised SOC:
\[
\mathcal T(k)=\{k,\dots,\min(k+H-1,48)\}
\]

**Source:** [R5]

---

# 11. Final Remarks on Recommendation Consistency

To satisfy the **Exact Correspondence Principle**:

- I did **not** remove FCAS revenue, degradation cost, binary exclusivity, or SOC physics, because no recommendation required that.
- I did **not** change the model from point forecast to probabilistic forecast, because the original strategy is point-forecast based and the report recommends robustification on that basis.
- I did **not** add the optional standalone SOC margin \(\delta_E\) from [R4], because [R4] explicitly says that is for the case where [R2] is not yet deployed, and here [R2] is deployed.
- I did **not** introduce any new physical mechanisms such as ramp constraints or network limits, because these were not recommended.

If you want, I can next rewrite this into a **clean formal model document** with sections “Inputs / Variables / Objective / Constraints / Rolling procedure” in a publication-style format.
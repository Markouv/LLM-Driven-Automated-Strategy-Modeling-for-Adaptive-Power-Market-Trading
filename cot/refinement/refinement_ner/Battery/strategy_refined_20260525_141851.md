## Refined BESS Dual-Market Bidding Optimisation Strategy

Below is the **complete refined decision logic** obtained by applying the recommendation report exactly and minimally.  
I keep all original logic **unchanged unless a recommendation explicitly modifies it**.

---

# 1. Refinement overview and regime logic

The recommendation report introduces a **forecast-quality regime selector** for spot participation.

## 1.1 New external regime parameter

Define an external binary parameter:

\[
g^{spot}\in\{0,1\}
\]

where:

- \(g^{spot}=1\): spot participation is enabled
- \(g^{spot}=0\): spot participation is disabled and the strategy moves to the FCAS-led fallback regime

Following **Rec 1**, set:

\[
g^{spot}=
\begin{cases}
0, & \text{if spot usability is INVALID} \\
0, & \text{if } RMSE^{spot}>20 \\
0, & \text{if } |MBE^{spot}|>5 \\
0, & \text{if } HTR^{spot}>0.20 \\
1, & \text{otherwise}
\end{cases}
\]

where:

- \(RMSE^{spot}\): spot forecast RMSE
- \(MBE^{spot}\): spot forecast mean bias error
- \(HTR^{spot}\): spot forecast heavy-tail ratio

**Source:** Rec 1

### Causal logic
The report states that spot-price forecasts are the dominant error source and are classified as unusable when these quality conditions fail. Therefore, the spot arbitrage term must not remain always active. This change prevents invalid spot forecasts from driving charge/discharge and SOC decisions.

---

# 2. Updated notation and definitions

## 2.1 Sets and indices

All original sets and indices are **unchanged**:

- \(\mathcal{T}=\{1,\dots,48\}\)
- \(\mathcal{F}=\{0,\dots,9\}\)
- \(\mathcal{F}^+\): raise FCAS services
- \(\mathcal{F}^-\): lower FCAS services

---

## 2.2 Updated known parameters

All original physical and market parameters are **unchanged**, except that the refined strategy adds the following new parameters required by the recommendations.

### New forecast-quality and preprocessing parameters

#### For Rec 1
- \(g^{spot}\in\{0,1\}\): external spot-forecast usability gate
- \(RMSE^{spot}\): spot forecast RMSE
- \(MBE^{spot}\): spot forecast mean bias error
- \(HTR^{spot}\): spot forecast heavy-tail ratio

#### For Rec 3
- \(b^{spot}\): additive spot bias correction, initial value
  \[
  b^{spot}=7.39\ \$/\text{MWh}
  \]
- \(\kappa^{spot}\): spot shrinkage factor, initial value
  \[
  \kappa^{spot}=0.7
  \]

#### For Rec 2
- \(k_t^{spot}\): uncertainty buffer applied to spot price in interval \(t\), with initial recommendation
  \[
  k_t^{spot}=15\ \$/\text{MWh}, \qquad \forall t\in\mathcal{T}
  \]

#### For Rec 4
- \(E^{mid}\): fallback mid-SOC anchor
  \[
  E^{mid}=\frac{\bar E+\underline E}{2}
  \]
- \(\delta_E\): fallback SOC half-bandwidth, initial value
  \[
  \delta_E=4.5\ \text{MWh}
  \]
- \(\Theta^{thr}\): fallback daily throughput cap, initial value
  \[
  \Theta^{thr}=25\ \text{MWh/day}
  \]
- \(\lambda^{thr}\): fallback throughput-slack penalty, initial value
  \[
  \lambda^{thr}=100\ \$/\text{MWh}
  \]

**Source:** Rec 1, Rec 2, Rec 3, Rec 4

---

## 2.3 Updated spot-price input used by the optimizer

The original raw spot forecast \(\hat{\rho}_t\) is no longer used directly whenever spot remains enabled.  
Per **Rec 3**, first apply bias correction and shrinkage.

### Step 1: bias correction

\[
\rho^{bc}_t=\hat{\rho}_t+b^{spot}, \qquad \forall t\in\mathcal{T}
\]

with \(b^{spot}=7.39\).

### Step 2: shrinkage toward the daily mean

Let

\[
\bar{\rho}^{bc}=\frac{1}{|\mathcal{T}|}\sum_{t\in\mathcal{T}}\rho^{bc}_t
\]

Then define the processed spot forecast:

\[
\tilde{\rho}_t=\bar{\rho}^{bc}+\kappa^{spot}\left(\rho^{bc}_t-\bar{\rho}^{bc}\right), \qquad \forall t\in\mathcal{T}
\]

with \(\kappa^{spot}=0.7\).

**Source:** Rec 3

### Causal logic
The report identifies systematic negative spot bias (\(MBE=-7.39\)) and recommends correcting forecast level and shrinking interval volatility before optimization. This retains the point-forecast structure of the model, but uses a calibrated spot coefficient instead of the raw forecast.

---

## 2.4 Decision variables

All original decision variables are **unchanged**:

- \(P^d_t\): discharge power
- \(P^c_t\): charge power
- \(A_{t,f}\): FCAS offer quantity
- \(u_t\): charge/discharge mode
- \(E_t\): state of charge

### New decision variable added

Per **Rec 4**, add one nonnegative slack variable for fallback throughput control:

\[
s^{thr}\ge 0
\]

Interpretation: slack on the fallback daily throughput cap when spot is disabled.

**Source:** Rec 4

---

# 3. Updated objective function

## 3.1 Original objective components

- FCAS revenue term: **unchanged**
- degradation cost term: **unchanged**
- spot revenue term: **modified** by Rec 1, Rec 2, and Rec 3

---

## 3.2 Refined spot revenue term

The original spot term

\[
\Pi^E=\sum_{t=1}^{48}(P^d_t-P^c_t)\Delta t\,LF\,\hat{\rho}_t
\]

is replaced as follows.

### When spot is enabled

Per **Rec 2** and **Rec 3**, use the bias-corrected, shrunk, and uncertainty-buffered price coefficients:

\[
\Pi^{E,ref}
=
\sum_{t\in\mathcal{T}}
\left[
P^d_t\cdot \Delta t \cdot LF \cdot (\tilde{\rho}_t-k_t^{spot})
-
P^c_t\cdot \Delta t \cdot LF \cdot (\tilde{\rho}_t+k_t^{spot})
\right]
\]

### When spot is disabled

Per **Rec 1**, the spot arbitrage term is removed from the objective.  
This is implemented by multiplying the entire refined spot term by \(g^{spot}\):

\[
\Pi^{E,gate}=g^{spot}\cdot \Pi^{E,ref}
\]

So:

- if \(g^{spot}=1\), spot participation uses the robustified spot term above
- if \(g^{spot}=0\), \(\Pi^{E,gate}=0\)

**Source:** Rec 1, Rec 2, Rec 3

### Causal logic
- **Rec 1:** disables spot arbitrage entirely when the forecast is unusable.
- **Rec 3:** corrects the known downward bias and shrinks noisy interval coefficients.
- **Rec 2:** adds a conservative buffer \(k_t^{spot}\) so only stronger spreads survive optimization.

These changes reduce the transmission of spot forecast error into dispatch and SOC trajectory choices.

---

## 3.3 FCAS revenue term

**Unchanged**:

\[
\Pi^A=\sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}} A_{t,f}\hat{\alpha}_{t,f}\Delta t
\]

---

## 3.4 Degradation cost term

**Unchanged**:

\[
C^{deg}=c^{deg}\sum_{t\in\mathcal{T}}(P^d_t+P^c_t)\Delta t
\]

---

## 3.5 New fallback throughput penalty

Per **Rec 4**, when spot is disabled, excess daily throughput above the fallback cap is penalized through slack \(s^{thr}\). To keep the model executable in one formulation, include the penalty as:

\[
-\,(1-g^{spot})\lambda^{thr}s^{thr}
\]

Thus the penalty is active only in the fallback regime.

**Source:** Rec 4

---

## 3.6 Complete refined objective

\[
\max \ \Pi
=
g^{spot}\sum_{t\in\mathcal{T}}
\left[
P^d_t\Delta t\,LF\,(\tilde{\rho}_t-k_t^{spot})
-
P^c_t\Delta t\,LF\,(\tilde{\rho}_t+k_t^{spot})
\right]
+
\sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}}A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{deg}\sum_{t\in\mathcal{T}}(P^d_t+P^c_t)\Delta t
-
(1-g^{spot})\lambda^{thr}s^{thr}
\]

with \(\Delta t=0.5\).

---

# 4. Updated constraints

## 4.1 Original physical and market constraints

The following constraints are **unchanged**:

### C1 — Charge/discharge mutual exclusivity
\[
P^{d}_{t} \leq \bar{P}^{d} u_{t}, \qquad \forall t
\]
\[
P^{c}_{t} \leq \bar{P}^{c}(1-u_{t}), \qquad \forall t
\]

### C2 — Power bounds
\[
0 \leq P^{d}_{t} \leq \bar{P}^{d}, \qquad \forall t
\]
\[
0 \leq P^{c}_{t} \leq \bar{P}^{c}, \qquad \forall t
\]

### C3 — Joint energy–FCAS power capacity
\[
P^{d}_{t}+\sum_{f\in\mathcal{F}^+}A_{t,f}\leq \bar{P}^{d}, \qquad \forall t
\]
\[
P^{c}_{t}+\sum_{f\in\mathcal{F}^-}A_{t,f}\leq \bar{P}^{c}, \qquad \forall t
\]

### C4 — FCAS enablement limits
\[
A_{t,f}\leq UEL_f-P^d_t, \qquad \forall t,\ \forall f\in\mathcal{F}^+
\]
\[
A_{t,f}\leq P^c_t-LEL_f, \qquad \forall t,\ \forall f\in\mathcal{F}^-
\]
\[
A_{t,f}\geq 0, \qquad \forall t,\forall f
\]

### C5 — State of charge dynamics
\[
E_t=E_{t-1}+\left(\eta^cP^c_t-\frac{P^d_t}{\eta^d}\right)\Delta t-\sum_{f\in\mathcal{F}^+}\frac{A_{t,f}\tau_f}{\eta^d}, \qquad \forall t
\]

with given \(E_0\).

### C6 — State of charge bounds
\[
\underline{E}\leq E_t\leq \bar{E}, \qquad \forall t
\]

These remain in force in all regimes.

---

## 4.2 New fallback constraints when spot is disabled

Per **Rec 4**, when \(g^{spot}=0\), the optimizer must switch to an FCAS-led fallback regime.

### C7 — Mid-SOC anchoring band

For all \(t\in\mathcal{T}\),

\[
E_t \geq E^{mid}-\delta_E \quad \text{if } g^{spot}=0
\]
\[
E_t \leq E^{mid}+\delta_E \quad \text{if } g^{spot}=0
\]

where

\[
E^{mid}=\frac{\bar E+\underline E}{2}
\]

and \(\delta_E=4.5\) MWh.

Equivalently, as a regime-dependent statement:

\[
g^{spot}=0 \ \Rightarrow \ E_t\in[E^{mid}-\delta_E,\ E^{mid}+\delta_E], \qquad \forall t
\]

**Source:** Rec 4

### Causal logic
When spot is unusable, the model should preserve operational optionality and remain FCAS-ready rather than letting unreliable energy signals move SOC around the full battery range.

---

### C8 — Fallback daily throughput cap with slack

When \(g^{spot}=0\),

\[
\sum_{t\in\mathcal{T}}(P^d_t+P^c_t)\Delta t \leq \Theta^{thr}+s^{thr}
\]

with

\[
s^{thr}\ge 0
\]

and \(\Theta^{thr}=25\) MWh/day.

Equivalently:

\[
g^{spot}=0 \ \Rightarrow \ \sum_{t\in\mathcal{T}}(P^d_t+P^c_t)\Delta t \leq \Theta^{thr}+s^{thr}
\]

**Source:** Rec 4

### Causal logic
This suppresses unnecessary cycling on invalid-forecast days while still allowing exceptions if the optimizer finds enough FCAS value to pay the slack penalty.

---

# 5. Complete refined optimization model

## 5.1 Preprocessing and regime selection

For each trading day:

### Step A — compute forecast-quality gate
\[
g^{spot}=
\begin{cases}
0, & \text{if usability is INVALID}\\
0, & \text{if } RMSE^{spot}>20\\
0, & \text{if } |MBE^{spot}|>5\\
0, & \text{if } HTR^{spot}>0.20\\
1, & \text{otherwise}
\end{cases}
\]

**Rec 1**

### Step B — preprocess spot forecast
\[
\rho^{bc}_t=\hat{\rho}_t+b^{spot}
\]
\[
\bar{\rho}^{bc}=\frac{1}{|\mathcal{T}|}\sum_t \rho^{bc}_t
\]
\[
\tilde{\rho}_t=\bar{\rho}^{bc}+\kappa^{spot}\left(\rho^{bc}_t-\bar{\rho}^{bc}\right)
\]

with \(b^{spot}=7.39\), \(\kappa^{spot}=0.7\).

**Rec 3**

### Step C — if spot is enabled, use robust spot coefficients
\[
\tilde{\rho}_t-k_t^{spot} \quad \text{for discharge}
\]
\[
\tilde{\rho}_t+k_t^{spot} \quad \text{for charge}
\]

with \(k_t^{spot}=15\) \$/MWh initially.

**Rec 2**

---

## 5.2 Optimization problem

\[
\max_{P^d_t,P^c_t,A_{t,f},u_t,E_t,s^{thr}}
\quad
g^{spot}\sum_{t\in\mathcal{T}}
\left[
P^d_t\Delta t\,LF\,(\tilde{\rho}_t-k_t^{spot})
-
P^c_t\Delta t\,LF\,(\tilde{\rho}_t+k_t^{spot})
\right]
+
\sum_{t\in\mathcal{T}}\sum_{f\in\mathcal{F}}A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{deg}\sum_{t\in\mathcal{T}}(P^d_t+P^c_t)\Delta t
-
(1-g^{spot})\lambda^{thr}s^{thr}
\]

subject to:

### Unchanged constraints
- C1 charge/discharge exclusivity
- C2 power bounds
- C3 joint energy–FCAS capacity
- C4 FCAS enablement limits
- C5 SOC dynamics
- C6 SOC bounds

### New regime-dependent constraints
- C7 fallback mid-SOC band if \(g^{spot}=0\)
- C8 fallback throughput cap with slack if \(g^{spot}=0\)

and

\[
s^{thr}\ge 0
\]

---

# 6. Before-vs-after comparison

## 6.1 Spot objective term

### Before
The spot arbitrage term was always active and used the raw point forecast:

\[
\sum_t (P^d_t-P^c_t)\Delta t\,LF\,\hat{\rho}_t
\]

### After
The spot term is now:

1. **bias-corrected and shrunk** before use  
2. **uncertainty-buffered** when active  
3. **fully disabled** when forecast quality fails

\[
g^{spot}\sum_t\left[P^d_t\Delta t\,LF\,(\tilde{\rho}_t-k_t^{spot})-P^c_t\Delta t\,LF\,(\tilde{\rho}_t+k_t^{spot})\right]
\]

**Changed by:** Rec 1, Rec 2, Rec 3

---

## 6.2 Strategy regime

### Before
There was only one regime: full co-optimization with always-on spot arbitrage.

### After
There are now two regimes:

#### Regime 1: Spot-enabled regime
Condition:
\[
g^{spot}=1
\]

Behavior:
- use processed spot forecast \(\tilde{\rho}_t\)
- apply uncertainty buffer \(k_t^{spot}\)
- no fallback SOC band
- no fallback throughput cap

#### Regime 2: FCAS-led fallback regime
Condition:
\[
g^{spot}=0
\]

Behavior:
- spot objective contribution is zero
- SOC is anchored near
  \[
  E^{mid}=\frac{\bar E+\underline E}{2}
  \]
- throughput is capped softly:
  \[
  \sum_t(P^d_t+P^c_t)\Delta t \le \Theta^{thr}+s^{thr}
  \]
- FCAS revenue remains active
- degradation cost remains active

**Changed by:** Rec 1, Rec 4

---

## 6.3 Constraints and physical model

### Unchanged
The report did **not** recommend changing:
- charge/discharge exclusivity
- power bounds
- FCAS headroom logic
- SOC recursion itself
- SOC hard bounds
- FCAS pricing inputs
- degradation cost formulation

Therefore these are all **unchanged**.

### Added
Only the fallback operating constraints are added:
- mid-SOC band
- throughput cap with slack and penalty

**Changed by:** Rec 4

---

# 7. Recommendation-by-recommendation traceability

## Rec 1 — Add forecast-quality gating and disable spot arbitrage when invalid
### What changed
Introduced \(g^{spot}\) and multiplied the spot objective term by \(g^{spot}\).

### Mathematical change
\[
\Pi^{E,gate}=g^{spot}\cdot \Pi^{E,ref}
\]

### Why
The report states the spot forecast is unusable and should not drive arbitrage decisions when quality thresholds fail.

### Expected effect
Removes the dominant error transmission channel from objective to SOC and power-allocation decisions on invalid-forecast days.

---

## Rec 2 — Replace deterministic spot optimization with uncertainty-buffered participation
### What changed
The enabled spot term is no longer symmetric in \((P^d_t-P^c_t)\hat{\rho}_t\). It now uses buffered discharge and charge coefficients.

### Mathematical change
\[
P^d_t\Delta t\,LF\,(\tilde{\rho}_t-k_t^{spot})
-
P^c_t\Delta t\,LF\,(\tilde{\rho}_t+k_t^{spot})
\]

### Why
This dampens the optimizer’s willingness to take marginal energy positions under uncertain prices.

### Expected effect
Reduces severe SOC mispositioning and lowers loss amplification from heavy-tailed, serially correlated spot errors.

---

## Rec 3 — Apply spot forecast bias correction and shrinkage
### What changed
The raw forecast \(\hat{\rho}_t\) is replaced by a processed forecast \(\tilde{\rho}_t\).

### Mathematical change
\[
\rho^{bc}_t=\hat{\rho}_t+b^{spot}
\]
\[
\tilde{\rho}_t=\bar{\rho}^{bc}+\kappa^{spot}(\rho^{bc}_t-\bar{\rho}^{bc})
\]

### Why
The report identifies systematic negative bias and excessive volatility in the raw spot forecast.

### Expected effect
Improves first-order price level accuracy and reduces overreaction to noisy interval signals.

---

## Rec 4 — Add FCAS-led fallback regime with mid-SOC anchoring and throughput suppression
### What changed
When \(g^{spot}=0\), the strategy imposes:
\[
E_t\in[E^{mid}-\delta_E,\ E^{mid}+\delta_E]
\]
and
\[
\sum_t(P^d_t+P^c_t)\Delta t \le \Theta^{thr}+s^{thr}
\]
with penalty
\[
-\lambda^{thr}s^{thr}
\]

### Why
The report explicitly recommends switching to a rule-based FCAS-led operating mode when spot forecasts are invalid.

### Expected effect
Keeps the battery FCAS-ready, avoids avoidable cycling, and preserves optionality rather than allowing invalid spot signals to distort dispatch.

---

# 8. Final refined strategy in natural language

For each day, the strategy first evaluates the quality of the spot-price forecast. If the forecast is unusable—because usability is INVALID, or because RMSE, absolute bias, or heavy-tail ratio exceed the recommended thresholds—the strategy **turns off spot arbitrage completely**. In that case, the optimizer becomes an **FCAS-led fallback strategy**: it keeps SOC near the middle of the battery range and suppresses daily throughput unless additional cycling is valuable enough to justify the throughput-slack penalty.

If the spot forecast passes the quality gate, the strategy still does **not** use the raw spot forecast directly. It first applies an additive bias correction and shrinkage toward the day’s mean price level, then optimizes spot participation using **uncertainty-buffered** discharge and charge values. This means the optimizer only takes energy positions when forecast spreads are strong enough to survive the buffer.

Everything else in the original physical dispatch model—mutual exclusivity, power limits, FCAS headroom sharing, SOC dynamics, SOC hard bounds, FCAS enablement logic, and degradation cost—remains **unchanged**.

If you want, I can next rewrite this as a compact “model specification” section in thesis style, or as a concise table of “original vs refined formulation.”
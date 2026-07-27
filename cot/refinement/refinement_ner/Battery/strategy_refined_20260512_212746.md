# Refined BESS Dual-Market Bidding Optimisation Strategy

Below is the **refined complete decision logic** obtained by applying the recommendation report to the current optimisation strategy.  
I follow the four required principles:

- **Exact correspondence:** every change is tied to one or more recommendation IDs.
- **Minimal modification:** any logic not changed is marked **unchanged**.
- **Completeness:** the refined model is fully specified.
- **Traceability:** each modification states its source, reason, and expected effect.

---

# 1. Overall structure of the refined strategy

## 1.1 What remains unchanged

The following elements are **unchanged** from the current strategy:

- the plant and market sets \(\mathcal T,\mathcal F,\mathcal F^+,\mathcal F^-\);
- the 30-minute interval structure with \(\Delta t=0.5\);
- the physical battery parameters \(\bar P^d,\bar P^c,\bar E,\underline E,\eta^d,\eta^c,E_0,c^{\mathrm{deg}}\);
- the FCAS response times \(\tau_f\);
- the core decision variables \(P_t^d,P_t^c,A_{t,f},u_t,E_t\);
- the mutual exclusivity logic between charging and discharging;
- the main power-sharing structure between energy and FCAS;
- the FCAS enablement logic;
- the SOC state transition equation form;
- the use of **point forecasts** as the input paradigm.

This preserves the original optimisation-based, point-forecast co-optimisation framework.

---

## 1.2 What changes

The refined strategy modifies only the parts explicitly recommended:

1. **Spot-price input preprocessing**: apply bias correction and reliability haircut before optimisation.  
   **Source:** Rec 2

2. **Raw arbitrage objective term**: replace direct use of \(\hat\rho_t\) with a robustified energy value and add an explicit penalty on net energy exposure to spot-price error.  
   **Source:** Rec 1, dependent on Rec 2

3. **Early-interval safety margins**: tighten usable power headroom in the first few intervals and tighten usable SOC range in the first two intervals.  
   **Source:** Rec 3

4. **SOC edge treatment**: keep physical SOC bounds, but add an interior reserve band with penalised slack.  
   **Source:** Rec 4

5. **Execution architecture**: replace the single once-for-the-day solve with a rolling re-optimisation process.  
   **Source:** Rec 5

---

# 2. Updated notation and definitions

---

## 2.1 Sets and indices

All original sets are **unchanged**.

Additionally, define:

- \(\mathcal T^{P,\mathrm{early}}=\{1,2,3,4\}\): early intervals where startup power margins apply  
  **Source:** Rec 3

- \(\mathcal T^{E,\mathrm{early}}=\{1,2\}\): earliest intervals where startup SOC margins apply  
  **Source:** Rec 3

- \(\mathcal K\): set of rolling decision steps.  
  If re-optimisation is done every 2 intervals, then each \(k\in\mathcal K\) is a rebidding/resolve time.  
  **Source:** Rec 5

For each rolling step \(k\), define the forward optimisation horizon:
\[
\mathcal T_k=\{k,k+1,\dots,T_k^{\mathrm{end}}\}
\]
where \(T_k^{\mathrm{end}}\) extends at least 12 intervals ahead when feasible.  
**Source:** Rec 5

---

## 2.2 Updated forecast-input parameters

The original raw point forecast \(\hat\rho_t\) is **not deleted**, but it is no longer used directly in the objective.  
Instead, define:

### New preprocessing parameters
- \(b^{\rho}\): spot-price bias correction, recommended value \(b^{\rho}=34.9\) \$/MWh  
  **Source:** Rec 2

- \(\gamma^{\rho}\): reliability haircut / shrink factor on corrected spot forecast, recommended range \(0.25\) to \(0.50\), recommended working value \(0.35\)  
  **Source:** Rec 2

### New processed forecast
\[
\tilde\rho_t=\gamma^{\rho}(\hat\rho_t+b^{\rho}), \qquad \forall t\in\mathcal T
\]
**Source:** Rec 2

This is the corrected-and-shrunk spot forecast used as the base for robustification.

---

## 2.3 New robust-objective parameters

- \(\kappa\): additional reliability scaling applied inside the robust energy-value term.  
  In the recommendation, this is the reliability haircut used in the robust term. To keep exact traceability with Rec 1 while avoiding double ambiguity, the refined model sets:
  \[
  \rho_t^{\mathrm{rob}}=\kappa(\hat\rho_t+b^\rho)
  \]
  and, consistent with the dependency note that Rec 1 should start from the Rec 2 corrected signal, the operational implementation uses
  \[
  \rho_t^{\mathrm{rob}}=\tilde\rho_t
  \]
  with \(\tilde\rho_t\) already carrying the shrinkage.  
  Thus in practice \(\kappa\) is absorbed into \(\gamma^\rho\).  
  **Source:** Rec 1 + Rec 2

- \(\sigma^\rho\): spot-price error scale, recommended value \(44.27\) \$/MWh  
  **Source:** Rec 1

- \(\lambda^{\mathrm{risk}}\): penalty weight on net energy exposure to spot-price error, recommended range \(0.5\) to \(1.0\)  
  **Source:** Rec 1

---

## 2.4 New early-interval safety-margin parameters

- \(m_t^P\): early-interval power margin (MW), defined as
\[
m_t^P=
\begin{cases}
5, & t=1\\
3, & t\in\{2,3,4\}\\
0, & \text{otherwise}
\end{cases}
\]
**Source:** Rec 3

- \(m_t^E\): early-interval SOC margin (MWh), defined as
\[
m_t^E=
\begin{cases}
2, & t\in\{1,2\}\\
0, & \text{otherwise}
\end{cases}
\]
**Source:** Rec 3

---

## 2.5 New SOC reserve-band parameters

- \(r^{-}\): interior low-SOC reserve, recommended \(2\) MWh  
  **Source:** Rec 4

- \(r^{+}\): interior high-SOC reserve, recommended \(2\) MWh  
  **Source:** Rec 4

- \(\lambda^{\mathrm{soc}}\): penalty on reserve-band slack, recommended \(5000\) \$/MWh  
  **Source:** Rec 4

---

## 2.6 New rolling-optimisation parameters

- \(h^{\mathrm{rebid}}\): re-optimisation frequency, recommended \(2\) intervals  
  **Source:** Rec 5

- \(H^{\min}\): minimum forward recourse horizon, recommended \(12\) intervals  
  **Source:** Rec 5

These parameters define the repeated solve-execute-update cycle.

---

## 2.7 New decision variables

The original decision variables remain **unchanged**:
\[
P_t^d,\;P_t^c,\;A_{t,f},\;u_t,\;E_t
\]

Add the following new variables:

### (a) Net-energy exposure risk variable
For each \(t\in\mathcal T\), introduce
\[
z_t \ge 0
\]
to penalise net energy exposure to spot-price error.  
**Source:** Rec 1

A natural linear definition consistent with the recommendation is:
\[
z_t \ge \sigma^\rho \,(P_t^d-P_t^c)\Delta t\,LF
\]
\[
z_t \ge -\sigma^\rho \,(P_t^d-P_t^c)\Delta t\,LF
\]
so \(z_t\) upper-bounds the absolute forecast-error-scaled net energy exposure.  
This makes \(z_t\) the absolute energy-risk proxy.

### (b) SOC reserve-band slack variables
For each \(t\in\mathcal T\), introduce
\[
s_t^+ \ge 0,\qquad s_t^- \ge 0
\]
where:
- \(s_t^-\) is slack for violating the interior lower reserve band,
- \(s_t^+\) is slack for violating the interior upper reserve band.  
**Source:** Rec 4

---

# 3. Refined objective function

---

## 3.1 Before modification

Originally:
\[
\max \Pi=\Pi^E+\Pi^A-C^{\mathrm{deg}}
\]
with
\[
\Pi^E=\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

---

## 3.2 After modification

### Updated objective
\[
\max \Pi^{\mathrm{ref}}
=
\Pi^{E,\mathrm{rob}}
+\Pi^A
-C^{\mathrm{deg}}
-C^{\mathrm{risk}}
-C^{\mathrm{soc\_slack}}
\]

where

### (1) Robustified energy-value term
\[
\Pi^{E,\mathrm{rob}}
=
\sum_{t\in\mathcal T}(P_t^d-P_t^c)\Delta t\,LF\,\rho_t^{\mathrm{rob}}
\]
with
\[
\rho_t^{\mathrm{rob}}=\tilde\rho_t=\gamma^\rho(\hat\rho_t+b^\rho)
\]
using the Rec 2 bias-corrected and shrunk point forecast as the robustified price signal.  
**Source:** Rec 1 + Rec 2

### (2) FCAS revenue term
\[
\Pi^A=\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
\]
**Unchanged**.  
**Source:** unchanged, explicitly preserved under Rec 1

### (3) Degradation cost term
\[
C^{\mathrm{deg}}=c^{\mathrm{deg}}\sum_{t\in\mathcal T}(P_t^d+P_t^c)\Delta t
\]
**Unchanged**.  
**Source:** unchanged, explicitly preserved under Rec 1

### (4) Energy-risk penalty
\[
C^{\mathrm{risk}}=\lambda^{\mathrm{risk}}\sum_{t\in\mathcal T} z_t
\]
**Source:** Rec 1

### (5) SOC reserve-band slack penalty
\[
C^{\mathrm{soc\_slack}}=\lambda^{\mathrm{soc}}\sum_{t\in\mathcal T}(s_t^+ + s_t^-)
\]
**Source:** Rec 4

Hence the full refined objective is:
\[
\max
\sum_{t\in\mathcal T}
\left[
(P_t^d-P_t^c)\Delta t\,LF\,\tilde\rho_t
+
\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
-
\lambda^{\mathrm{risk}}\sum_{t\in\mathcal T} z_t
-
\lambda^{\mathrm{soc}}\sum_{t\in\mathcal T}(s_t^+ + s_t^-)
\]

---

## 3.3 Why the objective changed

### Change A — preprocess spot price
**Source:** Rec 2  
**Why:** the report identifies systematic bias \(MBE=-34.90\) and poor reliability in \(\hat\rho_t\).  
**What changed:** replace direct use of \(\hat\rho_t\) with
\[
\tilde\rho_t=\gamma^\rho(\hat\rho_t+b^\rho)
\]
**Expected effect:** de-biases and shrinks the spot signal, reducing false arbitrage incentives.

### Change B — robustify energy objective and penalise exposure
**Source:** Rec 1  
**Why:** the report states the raw deterministic arbitrage term is the dominant instability source.  
**What changed:** use robust energy value instead of raw forecast and add
\[
\lambda^{\mathrm{risk}}\sum_t z_t
\]
to penalise net spot exposure.  
**Expected effect:** lowers sensitivity of dispatch and FCAS headroom allocation to spot forecast error.

### Unchanged objective components
- FCAS revenue term: **unchanged**
- degradation term: **unchanged**

This exactly follows Rec 1, which says to keep FCAS and degradation terms unchanged.

---

# 4. Refined constraint set

---

## C1 — Charge/Discharge Mutual Exclusivity

**Unchanged**

\[
P_t^d \le \bar P^d u_t,\qquad \forall t\in\mathcal T
\]

\[
P_t^c \le \bar P^c (1-u_t),\qquad \forall t\in\mathcal T
\]

---

## C2 — Power Bounds

**Unchanged**

\[
0\le P_t^d \le \bar P^d,\qquad \forall t\in\mathcal T
\]

\[
0\le P_t^c \le \bar P^c,\qquad \forall t\in\mathcal T
\]

---

## C3 — Joint Energy–FCAS Power Capacity Constraint

### Before modification
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After modification
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d - m_t^P,\qquad \forall t\in\mathcal T
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c - m_t^P,\qquad \forall t\in\mathcal T
\]

Since \(m_t^P=0\) outside the early intervals, the constraint is only tightened for startup periods.  
Equivalently:

- for \(t=1\):
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d-5
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-5
\]

- for \(t=2,3,4\):
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d-3
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-3
\]

- for \(t\ge 5\): unchanged original form.

**Source:** Rec 3

**Why changed:** repeated interval-0 binding shows excessive early use of flexibility.  
**Expected effect:** creates startup headroom and reduces early active-set flips.

---

## C4 — FCAS Enablement Limits

**Unchanged**

For raise:
\[
A_{t,f}\le UEL_f-P_t^d,\qquad \forall t,\forall f\in\mathcal F^+
\]

For lower:
\[
A_{t,f}\le P_t^c-LEL_f,\qquad \forall t,\forall f\in\mathcal F^-
\]

\[
A_{t,f}\ge 0,\qquad \forall t,\forall f\in\mathcal F
\]

No recommendation asked to modify FCAS enablement formulas directly, so they remain unchanged.

---

## C5 — State of Charge Dynamics

**Unchanged in core physical form**

\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c-\frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal T
\]

with initial condition:
\[
E_0 \text{ given}
\]

No recommendation changes the energy-balance physics itself.  
Rec 4 changes how SOC is operationally bounded, not the dynamics equation.

---

## C6 — Physical SOC Bounds

**Unchanged and retained**

\[
\underline E \le E_t \le \bar E,\qquad \forall t\in\mathcal T
\]

This is important: Rec 4 did **not** instruct deletion of physical bounds. It explicitly says to **keep physical SOC bounds** and add interior reserve-band constraints with slack.

---

## C7 — Early-interval startup SOC margin

### New constraint
For all \(t\in\mathcal T\):
\[
\underline E + m_t^E \le E_t \le \bar E - m_t^E
\]

Since \(m_t^E=2\) for \(t=1,2\) and \(0\) otherwise, this means:

- for \(t=1,2\):
\[
\underline E + 2 \le E_t \le \bar E - 2
\]

- for \(t\ge 3\):
the constraint collapses to the unchanged physical bound and adds nothing new.

**Source:** Rec 3

**Why changed:** the report attributes instability to early boundary use at the start of day.  
**Expected effect:** prevents immediate operation too close to SOC limits.

---

## C8 — Interior SOC reserve band with penalised slack

### New constraints
For all \(t\in\mathcal T\):
\[
E_t + s_t^- \ge \underline E + r^-
\]
\[
E_t - s_t^+ \le \bar E - r^+
\]
\[
s_t^-\ge 0,\qquad s_t^+\ge 0
\]

with recommended reserve levels:
\[
r^-=2\ \text{MWh},\qquad r^+=2\ \text{MWh}
\]

**Source:** Rec 4

### Interpretation
These constraints define a preferred interior operating band:
\[
\underline E + r^- \le E_t \le \bar E - r^+
\]
but allow temporary band violation through slacks \(s_t^-,s_t^+\), which are then penalised in the objective.

### Why changed
**Why:** hard-edge SOC operation creates cliff-like marginal values.  
**What changed:** instead of using the full physical envelope as the routine operating region, the strategy now prefers an interior region and pays a high cost for entering the edge region.  
**Expected effect:** smooths intertemporal scarcity pricing and reduces large schedule swings.

---

## C9 — Energy-risk exposure linearisation

### New constraints
For all \(t\in\mathcal T\):
\[
z_t \ge \sigma^\rho (P_t^d-P_t^c)\Delta t\,LF
\]
\[
z_t \ge -\sigma^\rho (P_t^d-P_t^c)\Delta t\,LF
\]
\[
z_t\ge 0
\]

**Source:** Rec 1

### Interpretation
These constraints make \(z_t\) a linear proxy for the absolute spot-price-error-scaled net energy exposure:
\[
z_t \ge \left|\sigma^\rho (P_t^d-P_t^c)\Delta t\,LF\right|
\]

### Why changed
**Why:** Rec 1 explicitly requires a risk penalty on net-energy exposure to spot-price error.  
**Expected effect:** discourages large directional energy bets when spot-price reliability is poor.

---

# 5. Full refined single-horizon optimisation model

For any optimisation horizon \(\mathcal H\subseteq \mathcal T\) (full day or rolling sub-horizon), solve:

\[
\max
\sum_{t\in\mathcal H}
\left[
(P_t^d-P_t^c)\Delta t\,LF\,\tilde\rho_t
+
\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{\mathrm{deg}}(P_t^d+P_t^c)\Delta t
\right]
-
\lambda^{\mathrm{risk}}\sum_{t\in\mathcal H} z_t
-
\lambda^{\mathrm{soc}}\sum_{t\in\mathcal H}(s_t^+ + s_t^-)
\]

subject to, for all \(t\in\mathcal H\):

1. **Mutual exclusivity**
\[
P_t^d \le \bar P^d u_t,\qquad
P_t^c \le \bar P^c(1-u_t)
\]

2. **Power bounds**
\[
0\le P_t^d\le \bar P^d,\qquad
0\le P_t^c\le \bar P^c
\]

3. **Joint energy-FCAS headroom with early power margin**
\[
P_t^d+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d-m_t^P
\]
\[
P_t^c+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c-m_t^P
\]

4. **FCAS enablement limits**
\[
A_{t,f}\le UEL_f-P_t^d,\qquad \forall f\in\mathcal F^+
\]
\[
A_{t,f}\le P_t^c-LEL_f,\qquad \forall f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0,\qquad \forall f\in\mathcal F
\]

5. **SOC dynamics**
\[
E_t
=
E_{t-1}
+
\left(\eta^c P_t^c-\frac{P_t^d}{\eta^d}\right)\Delta t
-
\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

6. **Physical SOC bounds**
\[
\underline E \le E_t \le \bar E
\]

7. **Early startup SOC margin**
\[
\underline E + m_t^E \le E_t \le \bar E - m_t^E
\]

8. **Interior SOC reserve band with slack**
\[
E_t + s_t^- \ge \underline E + r^-
\]
\[
E_t - s_t^+ \le \bar E - r^+
\]
\[
s_t^-,s_t^+ \ge 0
\]

9. **Energy-risk exposure linearisation**
\[
z_t \ge \sigma^\rho (P_t^d-P_t^c)\Delta t\,LF
\]
\[
z_t \ge -\sigma^\rho (P_t^d-P_t^c)\Delta t\,LF
\]
\[
z_t\ge 0
\]

with initial state \(E_{t_0-1}\) given by the current realised SOC entering the horizon.

---

# 6. Rolling re-optimisation decision logic

This is the architectural refinement required by **Rec 5**.

## 6.1 Before modification

Originally, the strategy solved once on D-2 and fixed all 48 interval quantities for the whole day.

## 6.2 After modification

The refined strategy becomes a **rolling-horizon optimisation strategy**:

At each execution step \(k\in\mathcal K\):

1. observe the realised current SOC, denoted \(E_{k-1}^{\mathrm{real}}\);
2. refresh the remaining point forecasts \(\hat\rho_t,\hat\alpha_{t,f}\) for \(t\in\mathcal T_k\);
3. preprocess the spot forecast using Rec 2:
   \[
   \tilde\rho_t=\gamma^\rho(\hat\rho_t+b^\rho),\qquad t\in\mathcal T_k
   \]
4. solve the refined optimisation model over the forward horizon
   \[
   \mathcal T_k=\{k,k+1,\dots,T_k^{\mathrm{end}}\}
   \]
   with
   \[
   E_{k-1}=E_{k-1}^{\mathrm{real}}
   \]
5. implement only the first \(h^{\mathrm{rebid}}\) intervals of the solution;
6. move to the next rolling step \(k+h^{\mathrm{rebid}}\) and repeat.

Recommended settings:
\[
h^{\mathrm{rebid}}=2,\qquad H^{\min}=12
\]

This means the strategy re-optimises every 2 intervals and always looks forward at least 12 intervals when possible.

**Source:** Rec 5

---

## 6.3 Why this change is needed

**Why:** serially correlated forecast error causes early mistakes to propagate through SOC and headroom across the rest of the day.  
**What changed:** the strategy now has recourse; it repeatedly updates decisions using realised SOC and refreshed forecasts.  
**Expected effect:** reduces day-long contamination from early forecast misses and improves alignment of energy/FCAS allocation later in the day.

---

# 7. Comparative summary: before vs after

---

## 7.1 Spot-price treatment

### Before
\[
\hat\rho_t \text{ used directly in } \Pi^E
\]

### After
\[
\tilde\rho_t=\gamma^\rho(\hat\rho_t+b^\rho)
\]
and the objective uses \(\tilde\rho_t\), not raw \(\hat\rho_t\).  
Also:
\[
-\lambda^{\mathrm{risk}}\sum_t z_t
\]
penalises net spot exposure.

**Source:** Rec 1, Rec 2

---

## 7.2 Energy objective

### Before
Raw deterministic arbitrage:
\[
\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

### After
Robust energy value:
\[
\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\tilde\rho_t
-\lambda^{\mathrm{risk}}\sum_t z_t
\]

**Source:** Rec 1, Rec 2

---

## 7.3 FCAS and degradation

### Before
Included in objective.

### After
**Unchanged.**

**Source:** unchanged; Rec 1 explicitly preserves them.

---

## 7.4 Early-interval operations

### Before
No startup buffer.

### After
Power headroom reduced in first 4 intervals:
\[
m_1^P=5,\quad m_{2,3,4}^P=3
\]
SOC tighter in first 2 intervals:
\[
m_{1,2}^E=2
\]

**Source:** Rec 3

---

## 7.5 SOC boundary handling

### Before
Only hard physical bounds:
\[
\underline E \le E_t \le \bar E
\]

### After
Physical bounds remain, but now the model also prefers an interior reserve band:
\[
E_t+s_t^- \ge \underline E+r^-
\]
\[
E_t-s_t^+ \le \bar E-r^+
\]
with slack penalty:
\[
\lambda^{\mathrm{soc}}\sum_t(s_t^+ + s_t^-)
\]

**Source:** Rec 4

---

## 7.6 Execution timing

### Before
Single full-day solve, fixed all day.

### After
Rolling re-optimisation every 2 intervals, with at least 12 intervals look-ahead.

**Source:** Rec 5

---

# 8. Complete refined strategy in plain language

The refined strategy still co-optimises spot energy and FCAS using point forecasts, but it no longer trusts the raw spot-price forecast at face value.

First, it **corrects the known average downward bias** in the spot forecast and then **shrinks the signal** to reflect poor reliability. This corrected-and-shrunk price drives the energy term instead of the raw forecast. On top of that, the model adds an explicit penalty on **net spot-energy exposure**, so large directional energy positions become less attractive when spot-price uncertainty is high.  
**Source:** Rec 2 and Rec 1

Second, the model keeps the original physical and FCAS co-optimisation structure, but it becomes more conservative in the first few intervals by reserving small amounts of **power headroom** and **SOC buffer**. This specifically targets the observed start-of-day over-commitment problem.  
**Source:** Rec 3

Third, the model still respects the physical SOC bounds exactly, but it no longer treats the physical edges as the normal operating region. Instead, it aims to stay inside an **interior SOC reserve band** and only approaches the edges if justified strongly enough to pay a high slack penalty. This softens the cliff-edge marginal values associated with hard SOC boundary pressure.  
**Source:** Rec 4

Finally, the strategy no longer commits the whole day in one shot. It now **re-optimises repeatedly during the day**, carrying forward the realised SOC and updated forecasts. This adds recourse and prevents early forecast errors from distorting the rest of the trading day.  
**Source:** Rec 5

---

# 9. Recommendation-to-change traceability table

| Change | Recommendation ID | Modification |
|---|---|---|
| Bias correction \(b^\rho=34.9\) and shrinkage \(\gamma^\rho\) on spot forecast | Rec 2 | Replace direct use of \(\hat\rho_t\) with \(\tilde\rho_t=\gamma^\rho(\hat\rho_t+b^\rho)\) |
| Robust energy-value objective | Rec 1 | Use robustified energy value instead of raw arbitrage term |
| Energy-risk penalty \(z_t\) with weight \(\lambda^{\mathrm{risk}}\) | Rec 1 | Penalise net-energy exposure to spot-price error |
| Early power margin \(m_t^P\) | Rec 3 | Tighten C3 in first 4 intervals |
| Early SOC margin \(m_t^E\) | Rec 3 | Tighten SOC in first 2 intervals |
| Interior SOC reserve band \(r^-,r^+\) | Rec 4 | Add preferred operating band inside physical bounds |
| Slack variables \(s_t^+,s_t^-\) and penalty \(\lambda^{\mathrm{soc}}\) | Rec 4 | Replace cliff-edge operation with penalised reserve-band violation |
| Rolling re-optimisation every \(h^{\mathrm{rebid}}=2\) intervals with \(H^{\min}=12\) | Rec 5 | Replace one-shot daily solve with receding-horizon execution |

---

If you want, I can next present this same refined strategy in a **clean “paper-style formulation”** with only the final mathematical model and no explanatory prose.
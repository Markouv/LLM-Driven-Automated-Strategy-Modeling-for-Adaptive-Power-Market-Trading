# Refined BESS Dual-Market Bidding Optimisation Strategy

Below is the **refined complete optimisation logic** obtained by applying the improvement recommendations **R1–R5** to the current strategy. I keep the original **point-forecast input form** unchanged: the strategy still uses point forecasts for spot and FCAS prices, but the way the spot-price forecast enters the decision is modified exactly as recommended.

---

# 1. Scope of Changes vs. Unchanged Logic

## 1.1 Changed components
The following parts are modified:

- **Spot-price forecast preprocessing** by **bias correction and shrinkage**: **[R4]**
- **Reliability-gated spot arbitrage weight** in the objective: **[R1]**
- **SOC operating margins and terminal SOC floor**: **[R2]**
- **Protected reserve/headroom variables** in the energy–FCAS shared-capacity constraints: **[R3]**
- **Fallback invalid-forecast operating regime** with FCAS-first posture and neutral SOC band: **[R5]**

## 1.2 Unchanged components
The following logic remains **unchanged**:

- Trading horizon and interval structure: 48 half-hour intervals
- FCAS service set and raise/lower partition
- Charge/discharge power variables \(P_t^d, P_t^c\)
- FCAS offer variables \(A_{t,f}\)
- Binary mode variable \(u_t\)
- SOC transition equation structure
- Degradation-cost formulation
- FCAS revenue formulation
- FCAS enablement-limit logic in C4
- Use of deterministic point forecasts as the base input format

---

# 2. Updated Notation and Definitions

## 2.1 Sets and indices
These are **unchanged**.

- \(t \in \mathcal T = \{1,\dots,48\}\): trading intervals
- \(f \in \mathcal F = \{0,\dots,9\}\): FCAS services
- \(\mathcal F^+\): raise services
- \(\mathcal F^-\): lower services

---

## 2.2 Updated input parameters

All original physical and market parameters remain, plus the following new parameters.

## 2.2.1 Spot-forecast robustness parameters

### [R4] Bias-correction and shrinkage parameters
- \(b\): systematic spot-price forecast bias correction, in \$/MWh  
  **Recommended value:** \(b = 110.43\)

- \(\kappa\): spot-price shrinkage factor  
  **Recommended value:** \(\kappa = 0.25\)

- \(\tilde{\rho}_t\): corrected effective spot-price forecast used by the optimiser
\[
\tilde{\rho}_t = \kappa(\hat{\rho}_t - b), \qquad \forall t \in \mathcal T
\]

### [R1] Reliability-gating parameter
- \(w_E \in [0,1]\): energy-arbitrage reliability weight applied to the spot term
\[
w_E =
\begin{cases}
0, & \text{if spot-price forecast usability is INVALID} \\
0.25, & \text{if RMSE > 500 or heavy-tail condition holds} \\
1, & \text{otherwise}
\end{cases}
\]

**Immediate setting required by the report:**  
\[
w_E = 0
\]

- \(q^{price}\): exogenous forecast-quality regime indicator for spot-price usability  
  Typical operational state in this report:
\[
q^{price}=\text{INVALID}
\]

---

## 2.2.2 SOC robustness parameters

### [R2] SOC operating margins
- \(m_{low}\): lower SOC safety margin in MWh  
  **Recommended value:** \(m_{low}=5\)

- \(m_{high}\): upper SOC safety margin in MWh  
  **Recommended value:** \(m_{high}=5\)

- \(E^{op}_{min}\): internal lower operating SOC bound
\[
E^{op}_{min} = \underline E + m_{low}
\]

- \(E^{op}_{max}\): internal upper operating SOC bound
\[
E^{op}_{max} = \bar E - m_{high}
\]

### [R2] Terminal SOC floor
- \(E_{term}\): minimum end-of-day SOC  
  **Recommended value:** \(E_{term}=20\ \text{MWh}\)

---

## 2.2.3 Reserve/headroom protection parameters

### [R3] Protected flexibility minima
- \(r_d\): minimum protected discharge-side reserve/headroom in MW  
  **Recommended value:** \(r_d=5\)

- \(r_c\): minimum protected charge-side reserve/headroom in MW  
  **Recommended value:** \(r_c=5\)

---

## 2.2.4 Invalid-forecast fallback regime parameters

### [R5] Neutral SOC band for invalid forecast regime
When \(q^{price}=\text{INVALID}\), the strategy adopts a neutral SOC band:
\[
0.4\bar E \le E_t \le 0.6\bar E, \qquad \forall t
\]

For BHB1 with \(\bar E=50\) MWh, this becomes:
\[
20 \le E_t \le 30, \qquad \forall t
\]

This fallback regime is applied **only when the price forecast is invalid**, exactly as recommended in **R5**.

---

## 2.3 Updated decision variables

All original decision variables remain, plus two new reserve variables.

### Original variables — unchanged
- \(P_t^d\): discharge power, MW
- \(P_t^c\): charge power, MW
- \(A_{t,f}\): FCAS offered quantity, MW
- \(u_t\in\{0,1\}\): charge/discharge mode
- \(E_t\): state of charge, MWh

### New variables from [R3]
- \(R_t^d\): protected discharge-side reserve/headroom, MW
- \(R_t^c\): protected charge-side reserve/headroom, MW

Domains:
\[
0 \le R_t^d \le \bar P^d,\qquad 0 \le R_t^c \le \bar P^c,\qquad \forall t
\]

Interpretation: these variables represent power capacity that is intentionally **withheld** from immediate use by energy dispatch and FCAS enablement so that the co-optimised schedule retains flexibility.

---

# 3. Refined Objective Function

---

## 3.1 Updated objective

### Before
The original model maximised:
\[
\Pi = \Pi^E + \Pi^A - C^{deg}
\]
with
\[
\Pi^E = \sum_{t=1}^{48}(P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

### After
Applying **[R1]** and **[R4]**, the refined objective is:
\[
\max \Pi
=
\sum_{t=1}^{48}
\left[
w_E (P_t^d-P_t^c)\Delta t\,LF\,\tilde{\rho}_t
+
\sum_{f\in\mathcal F} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{deg}(P_t^d+P_t^c)\Delta t
\right]
\]

where
\[
\tilde{\rho}_t = \kappa(\hat{\rho}_t - b)
\]
with recommended values
\[
b=110.43,\qquad \kappa=0.25
\]
and
\[
w_E=
\begin{cases}
0, & q^{price}=\text{INVALID}\\
0.25, & \text{if RMSE>500 or heavy-tail condition holds}\\
1, & \text{otherwise}
\end{cases}
\]

### Immediate setting from the report
Because the current report classifies the spot-price forecast as **INVALID**, the immediate operating objective is:

\[
\max \Pi
=
\sum_{t=1}^{48}
\left[
\sum_{f\in\mathcal F} A_{t,f}\hat{\alpha}_{t,f}\Delta t
-
c^{deg}(P_t^d+P_t^c)\Delta t
\right]
\]

since
\[
w_E=0.
\]

---

## 3.2 Meaning of the objective change

### [R1] Reliability-gated energy term
**Why changed:** the report states the spot-price forecast is invalid and deterministic arbitrage cannot be trusted.  
**What changed:** the spot revenue term is multiplied by \(w_E\), which is set to zero under invalid forecast conditions.  
**Expected effect:** the optimiser no longer takes large energy positions based on non-decision-grade spot forecasts, reducing error amplification into SOC boundary hits.

### [R4] Bias correction and shrinkage
**Why changed:** the forecast has systematic positive bias (\(MBE=+110.43\)).  
**What changed:** \(\hat\rho_t\) is replaced by \(\tilde\rho_t=\kappa(\hat\rho_t-b)\).  
**Expected effect:** when the spot term is later reactivated, its magnitude is debiased and damped, reducing systematic over-dispatch.

### [R5] Invalid-forecast fallback regime
**Why changed:** the report explicitly recommends a rule-based fallback regime under invalid forecast conditions.  
**What changed:** in that regime the effective objective becomes FCAS-first:
\[
\max \Pi^A - C^{deg}
\]
because \(w_E=0\).  
**Expected effect:** the strategy becomes defensive rather than speculative on invalid-forecast days.

---

# 4. Refined Constraints

Below I present the complete executable constraint set.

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
**Unchanged for original variables; extended to reserve variables via C2b**

\[
0 \le P_t^d \le \bar P^d,\qquad \forall t\in\mathcal T
\]

\[
0 \le P_t^c \le \bar P^c,\qquad \forall t\in\mathcal T
\]

### C2b — Reserve Variable Bounds
### [R3]
\[
0 \le R_t^d \le \bar P^d,\qquad \forall t\in\mathcal T
\]

\[
0 \le R_t^c \le \bar P^c,\qquad \forall t\in\mathcal T
\]

**Why added:** the original model had no variable for protected flexibility.  
**Effect:** reserve/headroom becomes an explicit controlled quantity instead of an unmodelled residual.

---

## C3 — Joint Energy–FCAS–Reserve Power Capacity Constraint
### [R3] Modified

### Before
\[
P_t^d + \sum_{f\in\mathcal F^+} A_{t,f} \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-} A_{t,f} \le \bar P^c
\]

### After
\[
P_t^d + \sum_{f\in\mathcal F^+} A_{t,f} + R_t^d \le \bar P^d,\qquad \forall t\in\mathcal T
\]

\[
P_t^c + \sum_{f\in\mathcal F^-} A_{t,f} + R_t^c \le \bar P^c,\qquad \forall t\in\mathcal T
\]

### Minimum protected reserve constraints
\[
R_t^d \ge r_d,\qquad \forall t\in\mathcal T
\]

\[
R_t^c \ge r_c,\qquad \forall t\in\mathcal T
\]

with recommended values
\[
r_d=5,\qquad r_c=5.
\]

**Why changed:** the original co-optimisation allowed all power headroom to be monetised immediately.  
**What changed:** a fixed minimum portion of discharge-side and charge-side capability must remain protected.  
**Expected effect:** reduced instability in energy/FCAS allocation and less propagation into early SOC binding.

---

## C4 — FCAS Enablement Limits
**Unchanged**

For raise services:
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall t,\ \forall f\in\mathcal F^+
\]

For lower services:
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall t,\ \forall f\in\mathcal F^-
\]

\[
A_{t,f}\ge 0,\qquad \forall t,\ \forall f\in\mathcal F
\]

Note: **R3 does not recommend changing C4**, so it remains unchanged.

---

## C5 — State of Charge Dynamics
**Unchanged**

\[
E_t = E_{t-1} + \left(\eta^c P_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal T
\]

with given initial condition:
\[
E_0 \text{ given.}
\]

The report explicitly states the SOC equation is mathematically appropriate, so the structure is unchanged.

---

## C6 — SOC Bounds
### [R2] Modified; [R5] regime-dependent override

---

## C6a — Standard robust operating SOC band
### [R2]
Outside the invalid-forecast fallback regime, replace the physical SOC bounds by operating bounds:

\[
E^{op}_{min} \le E_t \le E^{op}_{max},\qquad \forall t\in\mathcal T
\]

where
\[
E^{op}_{min}=\underline E+m_{low},\qquad
E^{op}_{max}=\bar E-m_{high}
\]

with recommended values
\[
m_{low}=5,\qquad m_{high}=5.
\]

For BHB1:
\[
E^{op}_{min}=5+5=10\ \text{MWh},\qquad
E^{op}_{max}=50-5=45\ \text{MWh}.
\]

---

## C6b — Terminal SOC floor
### [R2]
\[
E_{48} \ge E_{term}
\]
with recommended value
\[
E_{term}=20\ \text{MWh}.
\]

**Why changed:** repeated binding at the start of the day indicates insufficient SOC feasibility buffer.  
**What changed:** the strategy no longer uses the full physical SOC range commercially, and it preserves end-of-day optionality.  
**Expected effect:** fewer boundary-driven active-set flips and lower decision volatility.

---

## C6c — Invalid-forecast fallback neutral SOC band
### [R5]
If
\[
q^{price}=\text{INVALID},
\]
then the SOC operating band is replaced by a neutral band:

\[
0.4\bar E \le E_t \le 0.6\bar E,\qquad \forall t\in\mathcal T
\]

For BHB1:
\[
20 \le E_t \le 30,\qquad \forall t\in\mathcal T.
\]

This is the recommended FCAS-first defensive operating posture.

### Regime logic for SOC constraints
Thus, the SOC-bound constraint is:

\[
\begin{cases}
E^{op}_{min} \le E_t \le E^{op}_{max}, & \text{if } q^{price}\neq \text{INVALID} \\
0.4\bar E \le E_t \le 0.6\bar E, & \text{if } q^{price}= \text{INVALID}
\end{cases}
\qquad \forall t\in\mathcal T
\]

and the terminal floor remains
\[
E_{48}\ge E_{term}.
\]

**Why changed:** the report recommends a regime switch rather than using one logic for all forecast-quality states.  
**Expected effect:** when spot forecasts are unusable, the BESS stays near a neutral SOC level, preserving two-sided FCAS capability and reducing commitment error.

---

# 5. Complete Refined Model

---

## 5.1 Preprocessing of spot forecast
### [R4]
\[
\tilde{\rho}_t = \kappa(\hat{\rho}_t-b),\qquad \forall t
\]

with recommended values:
\[
b=110.43,\qquad \kappa=0.25.
\]

---

## 5.2 Forecast-quality regime and energy weight
### [R1], [R5]
\[
w_E =
\begin{cases}
0, & q^{price}=\text{INVALID}\\
0.25, & \text{if RMSE > 500 or heavy-tail condition holds}\\
1, & \text{otherwise}
\end{cases}
\]

Current report setting:
\[
q^{price}=\text{INVALID},\qquad w_E=0.
\]

---

## 5.3 Optimisation problem

\[
\max_{P_t^d,P_t^c,A_{t,f},u_t,E_t,R_t^d,R_t^c}
\sum_{t=1}^{48}
\left[
w_E(P_t^d-P_t^c)\Delta t\,LF\,\tilde\rho_t
+
\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
-
c^{deg}(P_t^d+P_t^c)\Delta t
\right]
\]

subject to, for all \(t\in\mathcal T\):

### Mutual exclusivity
\[
P_t^d \le \bar P^d u_t
\]
\[
P_t^c \le \bar P^c(1-u_t)
\]

### Power bounds
\[
0 \le P_t^d \le \bar P^d
\]
\[
0 \le P_t^c \le \bar P^c
\]

### Reserve bounds
\[
0 \le R_t^d \le \bar P^d
\]
\[
0 \le R_t^c \le \bar P^c
\]

### Joint power-sharing with protected reserve
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f} + R_t^d \le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f} + R_t^c \le \bar P^c
\]
\[
R_t^d \ge r_d
\]
\[
R_t^c \ge r_c
\]

### FCAS enablement limits
\[
A_{t,f} \le UEL_f - P_t^d,\qquad \forall f\in\mathcal F^+
\]
\[
A_{t,f} \le P_t^c - LEL_f,\qquad \forall f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0,\qquad \forall f\in\mathcal F
\]

### SOC dynamics
\[
E_t = E_{t-1} + \left(\eta^cP_t^c - \frac{P_t^d}{\eta^d}\right)\Delta t
-\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### SOC band: regime-dependent
\[
\begin{cases}
\underline E + m_{low} \le E_t \le \bar E - m_{high}, & q^{price}\neq \text{INVALID}\\[4pt]
0.4\bar E \le E_t \le 0.6\bar E, & q^{price}= \text{INVALID}
\end{cases}
\]

### Terminal SOC floor
\[
E_{48}\ge E_{term}
\]

### Variable domains
\[
u_t\in\{0,1\}
\]

with initial condition
\[
E_0 \text{ given.}
\]

---

# 6. Invalid-Forecast Day Operating Logic

This part is required for completeness because **R5** adds a regime switch.

## 6.1 If spot-price forecast is INVALID
Apply all of the following:

### [R1]
\[
w_E=0
\]

### [R5]
Use the fallback FCAS-first objective:
\[
\max \Pi^A - C^{deg}
\]

### [R5]
Use the neutral SOC band:
\[
0.4\bar E \le E_t \le 0.6\bar E,\qquad \forall t
\]

### [R2]
Maintain the terminal floor:
\[
E_{48}\ge E_{term}
\]

### [R3]
Maintain the protected headroom:
\[
R_t^d \ge r_d,\qquad R_t^c \ge r_c,\qquad \forall t
\]

So on invalid-forecast days, the strategy is:

- **do not pursue deterministic spot arbitrage**
- **prioritise FCAS revenue**
- **keep SOC near the middle**
- **retain discharge and charge flexibility**
- **avoid boundary-hitting schedules**

---

## 6.2 If spot-price forecast is not INVALID
Then the strategy remains optimisation-based with the same structure, but:

- spot forecast first goes through **bias correction and shrinkage**: **[R4]**
- spot term is weighted by forecast reliability \(w_E\): **[R1]**
- SOC margins and terminal floor still apply: **[R2]**
- reserve/headroom protection still applies: **[R3]**

This preserves the original model form while making it more robust.

---

# 7. Comparative Summary: Before vs. After

## 7.1 Objective function

### Before
\[
\max \Pi^E + \Pi^A - C^{deg}
\]
with full coefficient \(1\) on raw \(\hat\rho_t\).

### After
\[
\max
\sum_t
\left[
w_E(P_t^d-P_t^c)\Delta t\,LF\,\tilde\rho_t
+\sum_f A_{t,f}\hat\alpha_{t,f}\Delta t
-c^{deg}(P_t^d+P_t^c)\Delta t
\right]
\]

**Difference:**
- raw \(\hat\rho_t\) is replaced by corrected \(\tilde\rho_t\): **[R4]**
- spot term is reliability-gated by \(w_E\): **[R1]**
- when forecast is invalid, effectively:
\[
\max \Pi^A - C^{deg}
\]
as fallback regime: **[R5]**

---

## 7.2 SOC bounds

### Before
\[
\underline E \le E_t \le \bar E
\]

### After
Standard robust regime:
\[
\underline E + m_{low} \le E_t \le \bar E - m_{high}
\]
plus
\[
E_{48}\ge E_{term}
\]

Invalid-forecast fallback regime:
\[
0.4\bar E \le E_t \le 0.6\bar E
\]
plus
\[
E_{48}\ge E_{term}
\]

**Difference:** internal operating bounds replace full physical range: **[R2]**; invalid-forecast days use a tighter neutral SOC posture: **[R5]**.

---

## 7.3 Shared energy–FCAS capacity constraints

### Before
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f}+R_t^d\le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f}+R_t^c\le \bar P^c
\]
with
\[
R_t^d\ge r_d,\qquad R_t^c\ge r_c
\]

**Difference:** explicit non-tradable reserve/headroom is added: **[R3]**.

---

## 7.4 Forecast input handling

### Before
\[
\hat\rho_t \text{ used directly}
\]

### After
\[
\tilde\rho_t=\kappa(\hat\rho_t-b)
\]

**Difference:** debiasing and shrinkage applied before optimisation: **[R4]**.

---

# 8. Causal Logic and Expected Strategic Effect

## [R1] Disable or robustify spot arbitrage
- **Why:** price forecast usability is explicitly invalid.
- **What changed:** add \(w_E\), set \(w_E=0\) now.
- **Effect:** removes the main source of forecast-driven overreaction.

## [R2] Add SOC margins and terminal floor
- **Why:** repeated early SOC boundary binding.
- **What changed:** replace physical SOC band by safer operating band and require end-of-day SOC floor.
- **Effect:** smoother SOC path, less corner-solution behaviour.

## [R3] Add reserve/headroom variables
- **Why:** co-optimisation was using all headroom immediately.
- **What changed:** introduce \(R_t^d,R_t^c\) and minimum reserve requirements.
- **Effect:** preserves optionality and reduces instability in energy–FCAS trade-offs.

## [R4] Bias-correct and shrink the spot forecast
- **Why:** spot forecast has strong positive systematic bias.
- **What changed:** use \(\tilde\rho_t=\kappa(\hat\rho_t-b)\) instead of \(\hat\rho_t\).
- **Effect:** reduces overvaluation of discharge and underprotection of charging flexibility.

## [R5] Add fallback rule-based / regime-dependent control
- **Why:** one optimisation logic should not be used for both valid and invalid forecast regimes.
- **What changed:** when forecast is invalid, use FCAS-first objective and neutral SOC band.
- **Effect:** defensive operation on bad-forecast days, reduced extreme realised-loss events.

---

# 9. Final Refined Strategy in Plain Language

The refined strategy remains a **daily 48-interval deterministic optimisation using point forecasts**, but it now treats the spot-price forecast as **non-trustworthy unless proven reliable**.

- If the spot-price forecast is **invalid**:
  - the model **switches off spot arbitrage** by setting \(w_E=0\),
  - optimises for **FCAS revenue minus degradation**,
  - keeps SOC in a **neutral mid-band**,
  - and preserves explicit charge-side and discharge-side headroom.

- If the spot-price forecast is **usable**:
  - the model may include the energy term,
  - but only after **bias correction and shrinkage**,
  - and only with a reliability-dependent weight \(w_E\).

Across all regimes:
- charge and discharge remain mutually exclusive,
- FCAS enablement logic is unchanged,
- SOC follows the same physical transition equation,
- but the battery operates within a safer commercial SOC band,
- ends the day above a terminal SOC floor,
- and must retain minimum protected reserve on both power directions.

This is the complete refined strategy implied by **R1–R5**, with no extra unreported modifications.
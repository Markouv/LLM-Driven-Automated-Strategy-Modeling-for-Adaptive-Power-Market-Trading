# Refined BESS Dual-Market Bidding Optimisation Model

Below is the **complete refined strategy logic** obtained by applying the recommendation report to the current model, while following the **Exact Correspondence**, **Minimal Modification**, **Completeness**, and **Traceability** principles.

---

# 1. Refinement Scope and Traceability

The refined model incorporates the following recommendation IDs:

- **[Rec 1]** Disable raw deterministic spot arbitrage and replace it with forecast-reliability-gated spot participation
- **[Rec 2]** Add internal SOC safety margins, with larger buffers at the start of day
- **[Rec 3]** Replace hard binary mode exclusivity with a smoother net-power formulation and switching penalty
- **[Rec 4]** Add explicit FCAS energy-reservation constraints for both raise and lower services
- **[Rec 5]** Increase degradation penalty and make it conditional on forecast unreliability

No other changes are introduced.

---

# 2. Unchanged Components

The following parts of the original strategy remain **unchanged**:

- Trading horizon and interval structure: \(\mathcal{T}=\{1,\dots,48\}\), \(\Delta t=0.5\) h
- FCAS service set \(\mathcal{F}\), raise/lower subsets \(\mathcal{F}^+\), \(\mathcal{F}^-\)
- FCAS response times \(\tau_f\)
- Physical battery parameters \(\bar P^d,\bar P^c,\bar E,\underline E,\eta^d,\eta^c,E_0\)
- Loss factor \(LF\)
- FCAS forecast inputs \(\hat \alpha_{t,f}\)
- FCAS power headroom logic based on raise using discharge-side capability and lower using charge-side capability
- Daily fixed D-2 optimisation structure
- Deterministic forecast-input form: the strategy still uses forecast inputs directly, but the **spot forecast contribution is now reliability-gated** rather than used raw

---

# 3. Updated Notation and Definitions

## 3.1 Sets and Indices

Unchanged:

- \(t \in \mathcal{T} = \{1,\dots,48\}\)
- \(f \in \mathcal{F} = \{0,\dots,9\}\)
- \(\mathcal{F}^+ = \{0,2,4,6,8\}\)
- \(\mathcal{F}^- = \{1,3,5,7,9\}\)

---

## 3.2 Updated Known Parameters

In addition to the unchanged parameters, the following new parameters are introduced.

## A. Spot forecast robustness parameters — **[Rec 1]**

- \(\rho^{bias}\) : spot-price bias correction, in \$/MWh  
  Recommended initial value:  
  \[
  \rho^{bias}=116.23
  \]

- \(\gamma_t \in [0,1]\) : spot forecast reliability gate at interval \(t\)  
  Recommended immediate setting under current evidence:
  \[
  \gamma_t=0,\qquad \forall t\in\mathcal T
  \]

- Effective spot value:
  \[
  \rho^{eff}_t = \gamma_t\bigl(\hat\rho_t-\rho^{bias}\bigr)
  \]

This preserves the original point-forecast input structure but gates its economic use.

---

## B. SOC operating margins — **[Rec 2]**

- \(m_t^{low}\) : internal lower SOC safety margin at interval \(t\), in MWh
- \(m_t^{high}\) : internal upper SOC safety margin at interval \(t\), in MWh

Buffered operating limits:
\[
\underline E_t^{op}=\underline E+m_t^{low},\qquad
\bar E_t^{op}=\bar E-m_t^{high}
\]

Recommended initial schedule:
- intervals \(1\)–\(8\):  
  \[
  m_t^{low}=m_t^{high}=7.5
  \]
- intervals \(9\)–\(24\):  
  \[
  m_t^{low}=m_t^{high}=5.0
  \]
- intervals \(25\)–\(48\):  
  \[
  m_t^{low}=m_t^{high}=2.5
  \]

---

## C. FCAS energy reservation robustness multipliers — **[Rec 4]**

- \(\beta_f^{raise}\) : raise-service energy reservation multiplier
- \(\beta_f^{lower}\) : lower-service energy reservation multiplier

Recommended initial values:
\[
\beta_f^{raise}=2.0,\qquad \forall f\in\mathcal F^+
\]
\[
\beta_f^{lower}=1.5,\qquad \forall f\in\mathcal F^-
\]

---

## D. Degradation uplift / reliability-conditioned throughput penalty — **[Rec 5]**

- \(\phi_t\) : degradation-cost uplift at interval \(t\), in \$/MWh
- Effective degradation coefficient:
  \[
  c_{t}^{deg,eff}=c^{deg}+\phi_t
  \]

Recommended initial static uplift:
\[
\phi_t=10,\qquad \forall t\in\mathcal T
\]
so that:
\[
c_t^{deg,eff}=30\ \$/\text{MWh}
\]

Later dynamic form recommended in the report:
\[
\phi_t = k(1-\gamma_t)
\]
but the immediate executable setting is the static uplift above.

---

## E. Switching penalty parameter — **[Rec 3]**

- \(\lambda^{sw}\) : switching-penalty coefficient, in \$/MW-change

Recommended initial value:
\[
\lambda^{sw}=10
\]

---

## 3.3 Updated Decision Variables

### Energy dispatch / mode variables — changed by **[Rec 3]**

The original variables \(P_t^d\), \(P_t^c\), and binary \(u_t\) are replaced by a smoother net-power representation.

- \(P_t^{+}\) : discharge-side power component at interval \(t\), MW
- \(P_t^{-}\) : charge-side power component at interval \(t\), MW
- \(P_t\) : net energy power at interval \(t\), MW

with:
\[
P_t = P_t^{+}-P_t^{-}
\]

Domains:
\[
0\le P_t^{+}\le \bar P^d,\qquad
0\le P_t^{-}\le \bar P^c,\qquad
-\bar P^c \le P_t \le \bar P^d
\]

### FCAS variables — unchanged

- \(A_{t,f}\ge 0\) : offered FCAS quantity for service \(f\) at interval \(t\), MW

### SOC variable — unchanged in role

- \(E_t\) : state of charge at end of interval \(t\), MWh

### New switching auxiliaries — **[Rec 3]**

- \(dP_t\ge 0\) : absolute net-power change proxy at interval \(t\), MW

used to represent:
\[
dP_t \ge |P_t-P_{t-1}|
\]

### New FCAS energy reservation variables — **[Rec 4]**

- \(R_t^{raise}\ge 0\) : reserved energy for raise FCAS at interval \(t\), MWh
- \(R_t^{lower}\ge 0\) : reserved energy headroom for lower FCAS at interval \(t\), MWh

---

# 4. Updated Auxiliary Expressions

## 4.1 Adjusted gross energy — updated from new net-power form

Before:
\[
AGE_t=(P_t^d-P_t^c)\Delta t
\]

After **[Rec 3]**:
\[
AGE_t=P_t\Delta t=(P_t^+ - P_t^-)\Delta t
\]

## 4.2 Effective spot price signal — **[Rec 1]**

\[
\rho_t^{eff}=\gamma_t(\hat\rho_t-\rho^{bias})
\]

Immediate operational setting:
\[
\gamma_t=0 \Rightarrow \rho_t^{eff}=0,\qquad \forall t
\]

---

# 5. Updated Constraints

Below, each changed block is explicitly compared with the original model.

---

## C1 — Charge/Discharge Mutual Exclusivity

### Before
The model enforced hard binary exclusivity:
\[
P_t^d \le \bar P^d u_t,\qquad
P_t^c \le \bar P^c(1-u_t),\qquad
u_t\in\{0,1\}
\]

### After — **replaced by [Rec 3]**
The binary mode variable is removed. The operating point is represented using smooth net power:

\[
P_t = P_t^{+}-P_t^{-},\qquad \forall t\in\mathcal T
\]

\[
0\le P_t^{+}\le \bar P^d,\qquad \forall t
\]

\[
0\le P_t^{-}\le \bar P^c,\qquad \forall t
\]

\[
-\bar P^c \le P_t \le \bar P^d,\qquad \forall t
\]

### Causal logic — **[Rec 3]**
- **Why modified:** The report identifies the binary variable \(u_t\) as causing discontinuous regime flips under spot forecast error.
- **What changed:** Hard binary exclusivity is replaced by a smoother net-power formulation.
- **Expected effect:** Forecast perturbations should now cause incremental redispatch rather than full charge/discharge mode flips.

---

## C2 — Power Bounds

### Before
\[
0 \le P_t^d \le \bar P^d,\qquad
0 \le P_t^c \le \bar P^c
\]

### After — **updated form under [Rec 3]**
These bounds are absorbed into:

\[
0\le P_t^{+}\le \bar P^d,\qquad \forall t
\]

\[
0\le P_t^{-}\le \bar P^c,\qquad \forall t
\]

\[
-\bar P^c \le P_t \le \bar P^d,\qquad \forall t
\]

### Status
Same physical meaning, different variable representation.

---

## C3 — Joint Energy–FCAS Power Capacity Constraint

### Before
\[
P_t^d + \sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d
\]
\[
P_t^c + \sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c
\]

### After — **updated variable substitution under [Rec 3]**
\[
P_t^{+} + \sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d,\qquad \forall t
\]
\[
P_t^{-} + \sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c,\qquad \forall t
\]

### Status
Logic is **unchanged**; only the energy-power variables are replaced.

---

## C4 — FCAS Enablement Limits

### Before
For raise:
\[
A_{t,f}\le UEL_f-P_t^d,\qquad f\in\mathcal F^+
\]

For lower:
\[
A_{t,f}\le P_t^c-LEL_f,\qquad f\in\mathcal F^-
\]

### After — **updated variable substitution under [Rec 3]**
For raise:
\[
A_{t,f}\le UEL_f-P_t^{+},\qquad \forall t,\ \forall f\in\mathcal F^+
\]

For lower:
\[
A_{t,f}\le P_t^{-}-LEL_f,\qquad \forall t,\ \forall f\in\mathcal F^-
\]

and:
\[
A_{t,f}\ge 0,\qquad \forall t,\forall f\in\mathcal F
\]

### Status
Core headroom logic is **unchanged**.  
Only the discharge/charge variables are replaced by \(P_t^+\) and \(P_t^-\).

---

## C5 — State of Charge Dynamics

### Before
\[
E_t = E_{t-1} + \left(\eta^{c} P_t^c - \frac{P_t^d}{\eta^{d}}\right)\Delta t
-\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d}
\]

### After — **updated under [Rec 3]**, with original structure otherwise **unchanged**
\[
E_t = E_{t-1} + \left(\eta^{c} P_t^{-} - \frac{P_t^{+}}{\eta^{d}}\right)\Delta t
-\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t\in\mathcal T
\]

Initial condition:
\[
E_0 \text{ is given}
\]

### Status
The SOC law remains structurally the same.  
The only direct update here is the replacement of \((P_t^d,P_t^c)\) by \((P_t^+,P_t^-)\).

---

## C6 — SOC Bounds

### Before
\[
\underline E \le E_t \le \bar E,\qquad \forall t
\]

### After — **replaced by buffered operating SOC bounds under [Rec 2] and further coupled to FCAS reservation under [Rec 4]**

First define buffered operating range:
\[
\underline E_t^{op}=\underline E + m_t^{low}
\]
\[
\bar E_t^{op}=\bar E - m_t^{high}
\]

Then impose:

\[
E_t \ge \underline E_t^{op},\qquad \forall t
\]
\[
E_t \le \bar E_t^{op},\qquad \forall t
\]

### Causal logic — **[Rec 2]**
- **Why modified:** Early-horizon SOC constraints became too frequently and too sharply binding under forecast error.
- **What changed:** The economic operating region is tightened inside the physical limits using time-varying internal margins.
- **Expected effect:** Preserve slack early in the day and reduce wrong-SOC-region lock-in.

---

## C7 — Switching-Penalty Constraints

### New constraint set — **[Rec 3]**

To model absolute net-power changes, define for each \(t\in\mathcal T\):

For \(t\ge 2\),
\[
dP_t \ge P_t-P_{t-1}
\]
\[
dP_t \ge -(P_t-P_{t-1})
\]

For \(t=1\), a consistent initialization is required. Let the previous-day terminal net power be a known parameter \(P_0\). Then:
\[
dP_1 \ge P_1-P_0
\]
\[
dP_1 \ge -(P_1-P_0)
\]

If no better initialization is available, \(P_0=0\) MW is the default operational assumption.

### Causal logic — **[Rec 3]**
- **Why modified:** The report recommends smoothing dispatch geometry and discouraging whipsaw.
- **What changed:** A linearized absolute change penalty is introduced.
- **Expected effect:** Lower frequency of abrupt redispatch and reduced sensitivity of mode-linked rows.

---

## C8 — Explicit FCAS Energy Reservation Constraints

### New constraint set — **[Rec 4]**

The original model only embedded raise FCAS energy draw in SOC dynamics. The refined model adds explicit ex-ante reserve constraints for **both raise and lower services**.

### Raise reserve definition
\[
R_t^{raise} \ge \sum_{f\in\mathcal F^+}\beta_f^{raise}\frac{\tau_f}{\eta^d}A_{t,f},
\qquad \forall t
\]

### Lower reserve definition
\[
R_t^{lower} \ge \sum_{f\in\mathcal F^-}\beta_f^{lower}\eta^c\tau_f A_{t,f},
\qquad \forall t
\]

### SOC-with-reserve enforceability
\[
E_t \ge \underline E_t^{op} + R_t^{raise},\qquad \forall t
\]

\[
E_t \le \bar E_t^{op} - R_t^{lower},\qquad \forall t
\]

### Causal logic — **[Rec 4]**
- **Why modified:** The report found repeated actual-side FCAS-energy feasibility surprises because energy reservation was not explicitly modeled for both directions.
- **What changed:** Reserve variables \(R_t^{raise}\) and \(R_t^{lower}\) are introduced and tied to buffered SOC limits.
- **Expected effect:** FCAS enablement becomes explicitly backed by usable energy capacity, reducing ex-post infeasibility risk.

---

# 6. Updated Objective Function

## 6.1 Before

\[
\max \Pi = \Pi^E + \Pi^A - C^{deg}
\]

with:
\[
\Pi^E=\sum_{t=1}^{48}(P_t^d-P_t^c)\Delta t \, LF \,\hat\rho_t
\]
\[
\Pi^A=\sum_{t=1}^{48}\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
\]
\[
C^{deg}=c^{deg}\sum_{t=1}^{48}(P_t^d+P_t^c)\Delta t
\]

---

## 6.2 After

\[
\max \Pi^{rob} = \Pi^{E,rob} + \Pi^A - C^{deg,rob} - C^{sw}
\]

where:

## A. Reliability-gated spot term — **[Rec 1]**
\[
\Pi^{E,rob}
=
\sum_{t=1}^{48}
(P_t^{+}-P_t^{-})\Delta t\; LF\; \rho_t^{eff}
\]
with
\[
\rho_t^{eff}=\gamma_t(\hat\rho_t-\rho^{bias})
\]

Immediate operating setting:
\[
\gamma_t=0 \Rightarrow \Pi^{E,rob}=0
\]

So under current evidence, spot arbitrage is disabled.

---

## B. FCAS revenue — unchanged except variable compatibility
\[
\Pi^A=\sum_{t=1}^{48}\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
\]

This term is **unchanged**.

---

## C. Reliability-conditioned degradation cost — **[Rec 5]**
\[
C^{deg,rob}
=
\sum_{t=1}^{48}
c_t^{deg,eff}(P_t^{+}+P_t^{-})\Delta t
\]
with
\[
c_t^{deg,eff}=c^{deg}+\phi_t
\]

Recommended immediate setting:
\[
\phi_t=10,\qquad \forall t
\]
thus
\[
c_t^{deg,eff}=30\ \$/\text{MWh}
\]

---

## D. Switching penalty — **[Rec 3]**
\[
C^{sw}=\lambda^{sw}\sum_{t=1}^{48} dP_t
\]

Recommended initial value:
\[
\lambda^{sw}=10
\]

---

## 6.3 Full Refined Objective

\[
\max
\sum_{t=1}^{48}
\left[
(P_t^{+}-P_t^{-})\Delta t\,LF\,\gamma_t(\hat\rho_t-\rho^{bias})
+
\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
-
(c^{deg}+\phi_t)(P_t^{+}+P_t^{-})\Delta t
-
\lambda^{sw} dP_t
\right]
\]

---

# 7. Complete Refined Optimisation Model

## Decision variables
\[
P_t^{+},\ P_t^{-},\ P_t,\ A_{t,f},\ E_t,\ dP_t,\ R_t^{raise},\ R_t^{lower}
\]

## Objective
\[
\max
\sum_{t=1}^{48}
\left[
(P_t^{+}-P_t^{-})\Delta t\,LF\,\gamma_t(\hat\rho_t-\rho^{bias})
+
\sum_{f\in\mathcal F}A_{t,f}\hat\alpha_{t,f}\Delta t
-
(c^{deg}+\phi_t)(P_t^{+}+P_t^{-})\Delta t
-
\lambda^{sw} dP_t
\right]
\]

## Subject to

### Power representation
\[
P_t=P_t^{+}-P_t^{-},\qquad \forall t
\]
\[
0\le P_t^{+}\le \bar P^d,\qquad \forall t
\]
\[
0\le P_t^{-}\le \bar P^c,\qquad \forall t
\]
\[
-\bar P^c \le P_t \le \bar P^d,\qquad \forall t
\]

### Joint energy–FCAS power capacity
\[
P_t^{+}+\sum_{f\in\mathcal F^+}A_{t,f}\le \bar P^d,\qquad \forall t
\]
\[
P_t^{-}+\sum_{f\in\mathcal F^-}A_{t,f}\le \bar P^c,\qquad \forall t
\]

### FCAS enablement bounds
\[
A_{t,f}\le UEL_f-P_t^{+},\qquad \forall t,\ \forall f\in\mathcal F^+
\]
\[
A_{t,f}\le P_t^{-}-LEL_f,\qquad \forall t,\ \forall f\in\mathcal F^-
\]
\[
A_{t,f}\ge 0,\qquad \forall t,\forall f\in\mathcal F
\]

### SOC dynamics
\[
E_t = E_{t-1} + \left(\eta^c P_t^{-}-\frac{P_t^{+}}{\eta^d}\right)\Delta t
-\sum_{f\in\mathcal F^+}\frac{A_{t,f}\tau_f}{\eta^d},
\qquad \forall t
\]
with given \(E_0\).

### Buffered operating SOC bounds
\[
\underline E_t^{op}=\underline E+m_t^{low},\qquad \forall t
\]
\[
\bar E_t^{op}=\bar E-m_t^{high},\qquad \forall t
\]
\[
E_t \ge \underline E_t^{op},\qquad \forall t
\]
\[
E_t \le \bar E_t^{op},\qquad \forall t
\]

### FCAS explicit energy reservation
\[
R_t^{raise}\ge \sum_{f\in\mathcal F^+}\beta_f^{raise}\frac{\tau_f}{\eta^d}A_{t,f},
\qquad \forall t
\]
\[
R_t^{lower}\ge \sum_{f\in\mathcal F^-}\beta_f^{lower}\eta^c\tau_f A_{t,f},
\qquad \forall t
\]
\[
E_t \ge \underline E_t^{op}+R_t^{raise},\qquad \forall t
\]
\[
E_t \le \bar E_t^{op}-R_t^{lower},\qquad \forall t
\]

### Switching penalty linearization
For \(t=1\):
\[
dP_1 \ge P_1-P_0
\]
\[
dP_1 \ge -(P_1-P_0)
\]

For \(t=2,\dots,48\):
\[
dP_t \ge P_t-P_{t-1}
\]
\[
dP_t \ge -(P_t-P_{t-1})
\]
\[
dP_t\ge 0,\qquad \forall t
\]

---

# 8. Comparative Explanation: Before vs After

## 8.1 Spot arbitrage logic

### Before
The model maximized raw deterministic spot arbitrage:
\[
\sum_t (P_t^d-P_t^c)\Delta t\,LF\,\hat\rho_t
\]

### After — **[Rec 1]**
The spot term is gated:
\[
\sum_t (P_t^{+}-P_t^{-})\Delta t\,LF\,\gamma_t(\hat\rho_t-\rho^{bias})
\]
with immediate setting:
\[
\gamma_t=0
\]

### Meaning
The strategy no longer trusts the current spot forecast as a valid marginal value signal. Operationally, the battery becomes **FCAS-led** until forecast quality improves.

---

## 8.2 SOC operating range

### Before
The optimiser could use the full physical SOC range:
\[
\underline E \le E_t \le \bar E
\]

### After — **[Rec 2]**
It may only use the buffered operating range:
\[
\underline E+m_t^{low} \le E_t \le \bar E-m_t^{high}
\]

### Meaning
The battery now preserves internal energy slack, especially early in the day.

---

## 8.3 Charge/discharge mode representation

### Before
A binary variable \(u_t\) forced hard mode selection.

### After — **[Rec 3]**
The model uses:
\[
P_t=P_t^{+}-P_t^{-}
\]
with a switching penalty:
\[
\lambda^{sw}\sum_t dP_t
\]

### Meaning
The feasible region is smoother, so small forecast changes should no longer trigger cliff-edge operating-mode flips.

---

## 8.4 FCAS energy feasibility

### Before
The model reserved power headroom for FCAS and embedded only raise FCAS energy use in SOC dynamics.

### After — **[Rec 4]**
The model explicitly reserves:
\[
R_t^{raise},\ R_t^{lower}
\]
and requires:
\[
E_t \ge \underline E_t^{op}+R_t^{raise},\qquad
E_t \le \bar E_t^{op}-R_t^{lower}
\]

### Meaning
FCAS offers must now be backed by explicit energy room on both sides of SOC.

---

## 8.5 Throughput penalty

### Before
A fixed degradation coefficient was used:
\[
c^{deg}=20
\]

### After — **[Rec 5]**
A reliability-conditioned effective coefficient is used:
\[
c_t^{deg,eff}=c^{deg}+\phi_t
\]
with immediate setting:
\[
c_t^{deg,eff}=30
\]

### Meaning
Cycling is made more expensive when the market value signal is unreliable, reducing fragile over-dispatch.

---

# 9. Operational Interpretation of the Refined Strategy

Putting all recommendations together, the refined strategy is:

1. **Do not pursue deterministic spot arbitrage under the current invalid spot forecast** — **[Rec 1]**  
   The spot objective contribution is shut off via \(\gamma_t=0\).

2. **Primarily optimize FCAS revenue**, subject to physical power and SOC feasibility — unchanged core role, but now with stronger robustness protections.

3. **Keep the battery away from physical SOC edges**, especially in intervals 1–8 — **[Rec 2]**.

4. **Use a smooth net-power dispatch representation rather than binary charging/discharging modes** — **[Rec 3]**.

5. **Back FCAS enablement with explicit energy reservation for both raise and lower services** — **[Rec 4]**.

6. **Penalize throughput more heavily when forecast reliability is poor** — **[Rec 5]**.

---

# 10. Immediate Recommended Parameterization

Consistent with the report, the refined model should initially operate with:

\[
\gamma_t = 0,\qquad \forall t
\]
\[
\rho^{bias}=116.23
\]
\[
m_t^{low}=m_t^{high}=
\begin{cases}
7.5,& t=1,\dots,8\\
5.0,& t=9,\dots,24\\
2.5,& t=25,\dots,48
\end{cases}
\]
\[
\beta_f^{raise}=2.0,\qquad \forall f\in\mathcal F^+
\]
\[
\beta_f^{lower}=1.5,\qquad \forall f\in\mathcal F^-
\]
\[
\phi_t=10,\qquad \forall t
\]
\[
c_t^{deg,eff}=30,\qquad \forall t
\]
\[
\lambda^{sw}=10
\]

---

If you want, I can also provide this refined strategy in a **compact “formal model only” version** or in a **“decision-flow / step-by-step operational logic” version**.
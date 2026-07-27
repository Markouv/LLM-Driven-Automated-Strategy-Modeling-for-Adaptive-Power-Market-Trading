Below is the complete refined optimization-based strategy after applying the recommendation report. I only change the parts explicitly supported by Recommendations **[Rec 1]–[Rec 5]** and mark all other logic as **unchanged**.

---

# Refined Strategy Logic with Traceable Modifications

## 1. Overall refinement summary

The refined strategy remains a **rolling-horizon co-optimization** of:
- unit commitment,
- energy dispatch,
- FCAS enablement,
- post-solve bid reconstruction,

with the same forecast-input form as the current strategy: **point forecasts** for energy and FCAS prices.

The changes are:

1. **[Rec 1]** Reliability-gate the energy arbitrage term in the objective, with immediate setting \(\gamma^E=0\) under the current INVALID energy forecast regime.
2. **[Rec 2]** Replace the hard FCAS enablement threshold logic with **soft enablement penalties**.
3. **[Rec 3]** Add an explicit **upper-headroom safety margin** to the energy upper bound and raise co-optimization limit.
4. **[Rec 4]** Tighten the FCAS activation link by replacing the global big-\(M\) with a **physical service-specific bound**.
5. **[Rec 5]** Introduce **directional ramp recourse slack** with penalties in the energy ramp constraints.

All other model components are **unchanged** unless explicitly noted below.

---

# 2. Updated symbol definitions

## 2.1 Sets and indices

All sets and indices are **unchanged**:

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

### Existing variables retained unchanged
The following decision variables remain **unchanged**:
- \(Q^E_{i,t}\ge 0\)
- \(Q^{self}_{i,t}\ge 0\)
- \(u_{i,t}\in\{0,1\}\)
- \(v_{i,t}\in\{0,1\}\)
- \(w_{i,t}\in\{0,1\}\)
- \(q^{AS}_{i,t,q,f}\in\mathbb Z_+\)
- \(Q^{AS}_{i,t,f}\ge 0\)
- \(z_{i,t,f}\in\{0,1\}\)
- \(C^{var,PWL}_{i,t}\)

### New variables introduced

#### [Rec 2] Soft FCAS enablement violation variables
- \(s^{en,lb}_{i,t,f}\ge 0\): soft shortfall below the FCAS lower enablement threshold.
- \(s^{en,ub}_{i,t,f}\ge 0\): soft excess above the FCAS upper enablement threshold.

**Why introduced:** the report identifies the hard threshold formulation in \(C13\) and \(C14\) as structurally brittle.  
**Expected effect:** replaces binary threshold jumps with graded penalties, reducing sensitivity of FCAS enablement to small dispatch forecast errors.

#### [Rec 5] Ramp recourse slack variables
- \(r^{up,slack}_{i,t}\ge 0\): upward ramp recourse slack for unit \(i\) in interval \(t\).
- \(r^{dn,slack}_{i,t}\ge 0\): downward ramp recourse slack for unit \(i\) in interval \(t\).

**Why introduced:** the report identifies the hard ramp trajectory as too brittle under forecast-driven redispatch.  
**Expected effect:** allows controlled violation of nominal ramp limits at a penalty, so forecast error is absorbed continuously rather than causing unstable hard-boundary switching.

---

## 2.3 Intermediate variables / auxiliary expressions

### [Rec 1] Reliability-gated energy valuation
Before:
\[
\tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]

After:
\[
P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]
\[
\tilde P_{t,\text{gate}}^E=\gamma^E P_{t,\text{base}}^E
\]

where \(\gamma^E\in[0,1]\) is an energy-forecast reliability gate.

Immediate deployment under the current report:
\[
\gamma^E=0
\]

Fallback degraded mode for future use:
\[
\gamma^E=
\begin{cases}
0, & \text{if energy forecast grade is INVALID}\\
0.2, & \text{if forecast is heavy-tailed / unstable but not INVALID}\\
1, & \text{otherwise}
\end{cases}
\]

**Causal logic:**  
- The report shows that the energy forecast is INVALID and cannot be repaired by affine correction alone.
- Therefore the model must stop letting that forecast drive marginal energy dispatch.
- The gate suppresses the distorted arbitrage signal directly.

---

### [Rec 3] Effective upper energy capacity
Define:
\[
\overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E
\]

**Causal logic:**  
- The report shows actual solves bind upper-capacity and raise-sharing constraints more often than forecast solves.
- Therefore a small ex-ante derating should reserve headroom and reduce boundary instability.

---

### [Rec 4] Tight FCAS activation bound
Define a service-specific activation bound:
\[
M^{AS}_{i,f}=
\begin{cases}
\min\!\left(\overline R_{i,f},\, R_i^{up}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{raise}\\[1mm]
\min\!\left(\overline R_{i,f},\, R_i^{dn}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{lower}
\end{cases}
\]

**Causal logic:**  
- The original global \(M\) is excessively loose.
- Tightening it to a physical bound strengthens the formulation without changing the intended economic logic.

---

### Existing expressions retained unchanged
The following remain **unchanged**:
- \(\overline R_i^{up,eff}=(1-\rho_i^{up})R_i^{up}\cdot 30\)
- \(\overline R_i^{dn,eff}=(1-\rho_i^{dn})R_i^{dn}\cdot 30\)
- \(Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}\)
- \(Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}\)
- \(C^{var,PWL}_{i,t}=\text{PWL}(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K)\)

---

## 2.4 Known parameters

### Existing parameters retained unchanged
The following are **unchanged**:
- \(\hat P_t^E,\hat P^{AS}_{f,t},\Delta t,LF_i\)
- \(\beta^E,\lambda^E,\sigma^E,m^E\)
- \(R_i^{up},R_i^{dn},\rho_i^{up},\rho_i^{dn}\)
- \(\underline Q_i^E,\overline Q_i^E,MUT_i,MDT_i,u_{i,0}\)
- \(C_i^{SU},\{x_i^k,y_i^k\}_{k=0}^K\)
- \(\overline R_{i,f},Q^{en,min}_{i,f},Q^{en,max}_{i,f},m^{en}_{i,f},\tau_{i,f}\)
- \(p^{AS}_{i,q,f}\)
- \(s_p^E\)
- \(c_i^{fuel},a_i,b_i,c_i,c_i^{VOC}\)

### New parameters introduced

#### [Rec 1] Forecast quality gate parameters
- \(\gamma^E\in[0,1]\): reliability gate applied to the energy valuation term.
- \(g^E\): categorical forecast quality label for energy price forecast.

Recommended immediate value under the current report:
\[
g^E=\text{INVALID},\qquad \gamma^E=0
\]

#### [Rec 2] Soft enablement penalty parameters
- \(\kappa^{lb}_{i,f}\ge 0\): penalty per MW of lower enablement shortfall.
- \(\kappa^{ub}_{i,f}\ge 0\): penalty per MW of upper enablement exceedance.

Recommended initial values:
\[
\kappa^{lb}_{i,f}=300,\qquad \kappa^{ub}_{i,f}=300
\]

#### [Rec 3] Capacity-headroom margin
- \(\rho_i^{cap}\in[0,1)\): upper-capacity derating fraction.

Recommended initial value:
\[
\rho_i^{cap}=0.03
\]
with calibration range \(0.03\) to \(0.05\).

#### [Rec 5] Ramp slack penalty parameters
- \(\kappa_i^{up}\ge 0\): penalty per MW of upward ramp slack.
- \(\kappa_i^{dn}\ge 0\): penalty per MW of downward ramp slack.

Recommended initial values:
\[
\kappa_i^{up}=200,\qquad \kappa_i^{dn}=250
\]
with
\[
\kappa_i^{dn}>\kappa_i^{up}
\]
as recommended by the report.

---

## 2.5 Variables removed from the core optimization

This section is **unchanged** relative to the current strategy:
- energy bid prices and activation binaries remain outside the core optimization,
- forecast-clearing binaries remain removed from the core optimization.

No additional deletions are made beyond what is explicitly recommended.

---

# 3. Updated constraints

The refined rolling-horizon optimization is still solved at decision epoch \(\tau\) over \(t=\tau,\dots,48\).

---

## 3.1 Energy dispatch bounds

### (C1a) Dispatch lower bound — unchanged
\[
\underline Q_i^E\,u_{i,t}\le Q^E_{i,t},
\qquad \forall i,\ t=\tau,\dots,48
\]

### (C1b-mod) Dispatch upper bound with headroom margin — [Rec 3]
Before:
\[
Q^E_{i,t}\le \overline Q_i^E\,u_{i,t}
\]

After:
\[
Q^E_{i,t}\le \overline Q_i^{E,eff}\,u_{i,t},
\qquad \forall i,\ t=\tau,\dots,48
\]
where
\[
\overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E
\]

**Why modified:** the report shows systematic under-protection near the upper boundary.  
**Expected effect:** preserve explicit headroom and reduce forecast-vs-actual binding mismatch.

### (C2) Self-dispatch bounds — unchanged
\[
\underline Q_i^E\,u_{i,t}\le Q^{self}_{i,t}\le \overline Q_i^E\,u_{i,t},
\qquad \forall i,\ t=\tau,\dots,48
\]

---

## 3.2 Ramp constraints with recourse

### (C3-mod) Ramp-up with recourse slack — [Rec 5]
Before:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le \overline R_i^{up,eff}
\]

After:
\[
Q^E_{i,t}-Q^E_{i,t-1}\le \overline R_i^{up,eff}+r^{up,slack}_{i,t},
\qquad \forall i,\ t=\tau+1,\dots,48
\]

### (C4-mod) Ramp-down with recourse slack — [Rec 5]
Before:
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \overline R_i^{dn,eff}
\]

After:
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \overline R_i^{dn,eff}+r^{dn,slack}_{i,t},
\qquad \forall i,\ t=\tau+1,\dots,48
\]

**Why modified:** the report identifies hard ramp limits as too brittle and lacking recourse.  
**Expected effect:** smoother absorption of forecast-driven redispatch needs, with downward deviations penalized more heavily than upward deviations.

---

## 3.3 Unit commitment constraints

Constraints (C5)–(C9) are **unchanged**:
- startup/shutdown state transition,
- mutual exclusivity,
- minimum up time,
- minimum down time,
- initial condition.

---

## 3.4 FCAS quantity aggregation and ordering

### (C10) FCAS quantity aggregation — unchanged
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f},
\qquad \forall i,t,f
\]

### (C11) FCAS price monotonicity — unchanged
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},
\qquad \forall i,\ q=1,\dots,9,\ f\in\mathcal F
\]

---

## 3.5 FCAS technical feasibility

### (C12) FCAS response capability upper bound — unchanged
\[
Q^{AS}_{i,t,f}\le \overline R_{i,f}\,u_{i,t},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F
\]

### (C13-mod) Soft lower enablement condition — [Rec 2]
Before:
\[
Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f})
\]

After:
\[
Q^E_{i,t}+s^{en,lb}_{i,t,f}\ge Q^{en,min}_{i,f},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F
\]

### (C14-mod) Soft upper enablement condition — [Rec 2]
Before:
\[
Q^E_{i,t}\le Q^{en,max,eff}_{i,f}+M(1-z_{i,t,f})
\]

After:
\[
Q^E_{i,t}-s^{en,ub}_{i,t,f}\le Q^{en,max,eff}_{i,f},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F
\]

### (C15-mod) FCAS activation link with tight physical bound — [Rec 4]
Before:
\[
Q^{AS}_{i,t,f}\le M z_{i,t,f}
\]

After:
\[
Q^{AS}_{i,t,f}\le M^{AS}_{i,f} z_{i,t,f},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F
\]

where
\[
M^{AS}_{i,f}=
\begin{cases}
\min\!\left(\overline R_{i,f},\, R_i^{up}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{raise}\\[1mm]
\min\!\left(\overline R_{i,f},\, R_i^{dn}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{lower}
\end{cases}
\]

**Why modified:**  
- [Rec 2] replaces brittle threshold enforcement by soft threshold penalties.  
- [Rec 4] keeps the activation-link structure but makes its logical bound physically tight.

**Important traceability note:**  
The report does **not** recommend deleting \(z_{i,t,f}\), so it is retained. What changes is that the hard enablement thresholds are no longer switched by \(z_{i,t,f}\); instead, threshold deviations are priced through \(s^{en,lb}\) and \(s^{en,ub}\), while FCAS quantity still requires activation via \(z_{i,t,f}\).

---

## 3.6 FCAS response-time constraints

### (C16) Raise-service response-time limit — unchanged
\[
Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F^{raise}
\]

### (C17) Lower-service response-time limit — unchanged
\[
Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F^{lower}
\]

**Traceability note:**  
Although [Rec 5] diagnoses brittleness in \(C16/C17\), the explicit mathematical recommendation introduces recourse slack only for the energy ramp constraints \(C3/C4\), plus objective penalties for those slacks. The report does not provide a separate FCAS response-time slack variable formulation. Therefore \(C16\) and \(C17\) are kept **unchanged** to respect the Exact Correspondence Principle.

---

## 3.7 Energy–FCAS co-optimization sharing constraints

### (C18-mod) Raise FCAS headroom constraint with effective max capacity — [Rec 3]
Before:
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}
\le \overline Q_i^E u_{i,t}
\]

After:
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}
\le \overline Q_i^{E,eff} u_{i,t},
\qquad \forall i,\ t=\tau,\dots,48
\]

### (C19) Lower FCAS footroom constraint — unchanged
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}
\ge \underline Q_i^E u_{i,t},
\qquad \forall i,\ t=\tau,\dots,48
\]

**Why modified:** [Rec 3] explicitly requires adding upper-headroom safety margins to both the energy upper bound and raise co-optimization limit.

---

## 3.8 Variable-cost approximation

### (C20) Piecewise-linear variable cost — unchanged
\[
C^{var,PWL}_{i,t}=\text{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right),
\qquad \forall i,\ t=\tau,\dots,48
\]

---

## 3.9 New nonnegativity constraints

### [Rec 2] Soft enablement slack nonnegativity
\[
s^{en,lb}_{i,t,f}\ge 0,\qquad s^{en,ub}_{i,t,f}\ge 0,
\qquad \forall i,\ t=\tau,\dots,48,\ f\in\mathcal F
\]

### [Rec 5] Ramp recourse slack nonnegativity
\[
r^{up,slack}_{i,t}\ge 0,\qquad r^{dn,slack}_{i,t}\ge 0,
\qquad \forall i,\ t=\tau+1,\dots,48
\]

---

# 4. Updated objective function

## 4.1 Refined rolling-horizon objective

At decision epoch \(\tau\), solve:

\[
\max \Pi^{ref}_\tau=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\tilde P_{t,\text{gate}}^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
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
\]

with
\[
\tilde P_{t,\text{gate}}^E=\gamma^E\left(\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E\right)
\]

and under the current report:
\[
\gamma^E=0
\]

---

## 4.2 Objective components and differences from before

### (O1-mod) Energy value term — [Rec 1]
Before:
\[
\Delta t\sum_{i,t}\tilde P_t^E LF_i Q^E_{i,t}
\]

After:
\[
\Delta t\sum_{i,t}\tilde P_{t,\text{gate}}^E LF_i Q^E_{i,t}
\]

Immediate current-regime effect:
\[
\gamma^E=0 \implies \tilde P_{t,\text{gate}}^E=0
\]
so the energy arbitrage term is effectively removed from the objective under the present INVALID forecast regime.

**Why modified:** the report identifies this term as the root cause of the largest robustness failures.  
**Expected effect:** remove false marginal pressure from invalid energy forecasts and reduce downstream instability in FCAS and capacity-linked constraints.

---

### (O2) FCAS revenue term — unchanged
\[
\Delta t\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
\]

---

### (O3) Variable production cost term — unchanged
\[
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
\]

---

### (O4) Startup cost term — unchanged
\[
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\]

---

### (O5-new) Soft enablement penalty — [Rec 2]
\[
-\sum_{i\in\mathcal I}\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}
\left(
\kappa^{lb}_{i,f}s^{en,lb}_{i,t,f}
+
\kappa^{ub}_{i,f}s^{en,ub}_{i,t,f}
\right)
\]

**Why added:** to convert hard enablement feasibility jumps into a continuous penalty-based trade-off.  
**Expected effect:** fewer binary FCAS eligibility flips near threshold boundaries.

---

### (O6-new) Ramp recourse penalty — [Rec 5]
\[
-\sum_{i\in\mathcal I}\sum_{t=\tau+1}^{48}
\left(
\kappa_i^{up}r^{up,slack}_{i,t}
+
\kappa_i^{dn}r^{dn,slack}_{i,t}
\right)
\]

with
\[
\kappa_i^{dn}>\kappa_i^{up}
\]

**Why added:** to price redispatch flexibility explicitly rather than forcing all forecast error through hard ramp limits.  
**Expected effect:** smoother trajectory adjustment and lower repeated ramp-related sensitivity, especially on the downward side.

---

# 5. Complete refined decision logic

At each rolling decision epoch \(\tau\):

1. Observe the inherited unit state and updated point forecasts.  
   This step is **unchanged**.

2. Determine the energy forecast reliability gate \(\gamma^E\).  
   **[Rec 1]**
   - Under the current reported regime, set:
     \[
     \gamma^E=0
     \]
   - More generally:
     \[
     \gamma^E=
     \begin{cases}
     0, & \text{if energy forecast grade is INVALID}\\
     0.2, & \text{if heavy-tailed / unstable but not INVALID}\\
     1, & \text{otherwise}
     \end{cases}
     \]

3. Form the internal energy valuation:
   \[
   P_{t,\text{base}}^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
   \]
   \[
   \tilde P_{t,\text{gate}}^E=\gamma^E P_{t,\text{base}}^E
   \]

4. Form the effective upper capacity:
   \[
   \overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E
   \]
   **[Rec 3]**

5. Form the service-specific FCAS activation bound:
   \[
   M^{AS}_{i,f}=
   \begin{cases}
   \min\!\left(\overline R_{i,f},\, R_i^{up}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{raise}\\
   \min\!\left(\overline R_{i,f},\, R_i^{dn}\tau_{i,f},\, \overline Q_i^E-\underline Q_i^E\right), & f\in\mathcal F^{lower}
   \end{cases}
   \]
   **[Rec 4]**

6. Solve the rolling-horizon optimization over \(t=\tau,\dots,48\) with:
   - unchanged commitment logic,
   - unchanged FCAS aggregation and ordering,
   - modified upper-capacity and raise-sharing limits,
   - modified soft FCAS enablement conditions,
   - tight FCAS activation link,
   - modified energy ramp constraints with recourse slack,
   - unchanged FCAS response-time constraints,
   - unchanged cost approximation,
   - updated objective with energy gating and penalty terms.

7. Implement only the first-interval decisions.  
   This rolling execution rule is **unchanged**.

8. Reconstruct market bid bands from the solved dispatch.  
   Post-solve reconstruction logic is **unchanged**, except that it now uses dispatch outcomes from the refined optimization.

---

# 6. Comparative summary: before vs after

## 6.1 Energy objective driver
- **Before:** energy dispatch was directly driven by a conservatively shifted but still fully active energy price forecast.
- **After [Rec 1]:** the same point-forecast input form is retained, but its influence is reliability-gated:
  \[
  \tilde P_t^E \rightarrow \tilde P_{t,\text{gate}}^E=\gamma^E \tilde P_t^{E,\text{base}}
  \]
  and under the current INVALID regime:
  \[
  \gamma^E=0
  \]
- **Effect:** removes the root cause of distorted energy/FCAS trade-offs when forecast quality is unusable.

## 6.2 FCAS enablement logic
- **Before:** FCAS eligibility was controlled by hard binary threshold switching via \(C13\), \(C14\), and \(C15\).
- **After [Rec 2] + [Rec 4]:**
  - threshold conditions become soft via \(s^{en,lb}\), \(s^{en,ub}\),
  - FCAS activation remains binary-linked, but with a tight physical \(M^{AS}_{i,f}\) instead of a loose global \(M\).
- **Effect:** reduced sensitivity to small dispatch errors near enablement boundaries and improved formulation strength.

## 6.3 Upper-bound protection
- **Before:** energy and raise-FCAS sharing used full \(\overline Q_i^E\).
- **After [Rec 3]:**
  \[
  \overline Q_i^E \rightarrow \overline Q_i^{E,eff}=(1-\rho_i^{cap})\overline Q_i^E
  \]
- **Effect:** reserves headroom and reduces actual-vs-forecast upper-bound mismatch.

## 6.4 Ramp treatment
- **Before:** ramp feasibility was entirely hard.
- **After [Rec 5]:**
  \[
  Q^E_{i,t}-Q^E_{i,t-1}\le \overline R_i^{up,eff}+r^{up,slack}_{i,t}
  \]
  \[
  Q^E_{i,t-1}-Q^E_{i,t}\le \overline R_i^{dn,eff}+r^{dn,slack}_{i,t}
  \]
  with directional penalties.
- **Effect:** introduces priced recourse for forecast-driven redispatch instead of forcing abrupt trajectory corrections.

---

# 7. Final complete refined model

For each rolling epoch \(\tau\), choose
\[
\{Q^E,Q^{self},u,v,w,q^{AS},Q^{AS},z,C^{var,PWL},s^{en,lb},s^{en,ub},r^{up,slack},r^{dn,slack}\}
\]
to maximize
\[
\max \Pi^{ref}_\tau=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\tilde P_{t,\text{gate}}^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
-\sum_{i,t,f}
\left(
\kappa^{lb}_{i,f}s^{en,lb}_{i,t,f}
+
\kappa^{ub}_{i,f}s^{en,ub}_{i,t,f}
\right)
-\sum_{i}\sum_{t=\tau+1}^{48}
\left(
\kappa_i^{up}r^{up,slack}_{i,t}
+
\kappa_i^{dn}r^{dn,slack}_{i,t}
\right)
\]
subject to:

- **Energy bounds**
\[
\underline Q_i^E u_{i,t}\le Q^E_{i,t}\le \overline Q_i^{E,eff}u_{i,t}
\]
\[
\underline Q_i^E u_{i,t}\le Q^{self}_{i,t}\le \overline Q_i^E u_{i,t}
\]

- **Ramp with recourse**
\[
Q^E_{i,t}-Q^E_{i,t-1}\le \overline R_i^{up,eff}+r^{up,slack}_{i,t}
\]
\[
Q^E_{i,t-1}-Q^E_{i,t}\le \overline R_i^{dn,eff}+r^{dn,slack}_{i,t}
\]

- **Commitment**
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1}
\]
\[
v_{i,t}+w_{i,t}\le 1
\]
\[
\sum_{s=\max(\tau,t-MUT_i+1)}^{t} v_{i,s}\le u_{i,t}
\]
\[
\sum_{s=\max(\tau,t-MDT_i+1)}^{t} w_{i,s}\le 1-u_{i,t}
\]
\[
u_{i,0}=1
\]

- **FCAS aggregation and ordering**
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q}q^{AS}_{i,t,q,f}
\]
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f}
\]

- **FCAS feasibility**
\[
Q^{AS}_{i,t,f}\le \overline R_{i,f}u_{i,t}
\]
\[
Q^E_{i,t}+s^{en,lb}_{i,t,f}\ge Q^{en,min}_{i,f}
\]
\[
Q^E_{i,t}-s^{en,ub}_{i,t,f}\le Q^{en,max,eff}_{i,f}
\]
\[
Q^{AS}_{i,t,f}\le M^{AS}_{i,f} z_{i,t,f}
\]

- **FCAS response-time**
\[
Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},\qquad f\in\mathcal F^{raise}
\]
\[
Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},\qquad f\in\mathcal F^{lower}
\]

- **Energy–FCAS sharing**
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}
\le \overline Q_i^{E,eff}u_{i,t}
\]
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}
\ge \underline Q_i^E u_{i,t}
\]

- **Variable cost**
\[
C^{var,PWL}_{i,t}=\text{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right)
\]

- **Nonnegativity / domains**
\[
s^{en,lb}_{i,t,f}\ge 0,\quad s^{en,ub}_{i,t,f}\ge 0,\quad
r^{up,slack}_{i,t}\ge 0,\quad r^{dn,slack}_{i,t}\ge 0
\]
plus all original domain restrictions on \(Q^E,Q^{self},q^{AS},Q^{AS},u,v,w,z\).

---

If you want, I can next rewrite this into a more compact “implementation-ready business rules” version, or into a “before/after table by constraint and recommendation ID.”
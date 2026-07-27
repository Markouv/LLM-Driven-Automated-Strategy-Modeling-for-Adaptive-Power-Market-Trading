# Refined Strategy Logic for Bayswater Power Station  
## Based strictly on Recommendations Rec 1–Rec 5

Below is the **complete refined decision logic** obtained by modifying the current model **only where the recommendation report explicitly requires change**.  
For traceability, every modification is marked with its source recommendation ID.

---

# 1. Refinement summary

## 1.1 What changes
The recommendation report requires five changes:

- **[Rec 1]** Replace the raw deterministic energy-price objective coefficient \(\hat P_t^E\) with a **bias-corrected, risk-discounted robust energy value** \(\tilde P_t^E\), and execute the optimisation in **rolling horizon** mode.
- **[Rec 2]** Remove **forecast-clearing acceptance binaries** from the core optimisation and move to **quantity-first optimisation** with post-processed bid construction.
- **[Rec 3]** Add **ramp safety margins** to the energy ramp-up and ramp-down constraints.
- **[Rec 4]** Derate the **FCAS enablement upper limits** in \(C22b\) by service-specific safety margins.
- **[Rec 5]** Remove direct optimisation of **static energy bid-band prices and activation binaries** from the core MILP, and reconstruct monotone energy bids from the solved dispatch trajectory afterward.

## 1.2 What remains unchanged
The following logic is **unchanged** because no recommendation asks to remove or alter it:

- Unit commitment logic \(u,v,w\), including startup/shutdown, MUT, MDT.
- Variable cost formulation and PWL heat-rate approximation.
- FCAS quantity optimisation structure, FCAS monotonicity, FCAS response capability, response-time constraints, and FCAS co-optimisation sharing constraints \(C24\)–\(C25\), except for the explicit change to \(C22b\) from **[Rec 4]**.
- Use of **point forecasts** as model inputs. The report does **not** recommend switching to probabilistic forecasts, so the refined strategy remains a **point-forecast-based** optimisation, with a risk-adjusted transformation applied to the energy forecast per **[Rec 1]**.

---

# 2. Updated notation and definitions

## 2.1 Sets and indices
All original sets remain **unchanged**:

\[
\mathcal I=\{1,2,3,4\},\quad
\mathcal T=\{1,\dots,48\},\quad
\mathcal Q=\{1,\dots,10\},\quad
\mathcal F,\ \mathcal F^{raise},\ \mathcal F^{lower}
\]

## 2.2 Decision variables

## 2.2.1 Core optimisation variables after refinement
The core optimisation now directly determines dispatch and FCAS quantities.

### Energy and unit commitment variables
These remain in the optimisation core:

\[
Q^{E}_{i,t}\ge 0,\qquad
Q^{self}_{i,t}\ge 0,\qquad
u_{i,t}\in\{0,1\},\quad
v_{i,t}\in\{0,1\},\quad
w_{i,t}\in\{0,1\}
\]

### FCAS variables
These remain in the optimisation core:

\[
q^{AS}_{i,t,q,f}\in \mathbb Z_+,\qquad
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f},\qquad
z_{i,t,f}\in\{0,1\}
\]

### Variable cost variable
Unchanged:

\[
C^{var,PWL}_{i,t}
\]

## 2.2.2 Variables removed from the core optimisation

### Removed from core MILP per [Rec 2] and [Rec 5]
The following variables are **no longer optimisation variables in the core dispatch model**:

- Energy bid prices:
  \[
  p^{load}_{i,p},\quad p^{off}_{i,p}
  \]
- Energy bid activation binaries:
  \[
  \delta^{load}_{i,p},\quad \delta^{off}_{i,p}
  \]
- Energy forecast-clearing binaries:
  \[
  \alpha^{load}_{i,t,p},\quad \alpha^{off}_{i,t,p}
  \]
- FCAS forecast-clearing binaries:
  \[
  \alpha^{AS}_{i,t,q,f}
  \]

**Reason:**  
- **[Rec 2]** explicitly requires removal of endogenous forecast-clearing binaries from the core MILP.  
- **[Rec 5]** explicitly requires removing direct optimisation of static energy bid bands from the core MILP.

These quantities are now handled in a **post-processing bid reconstruction layer** after the dispatch solve.

---

# 3. Updated parameters

## 3.1 Forecast inputs

### Energy forecast input
The original point forecast input remains:

\[
\hat P_t^E \quad \text{(unchanged as input)}
\]

### FCAS forecast input
Unchanged:

\[
\hat P^{AS}_{f,t}
\]

## 3.2 New robust-energy-valuation parameters [Rec 1]

Introduce:

- \(\beta^{E}\): energy forecast bias correction, initial value
  \[
  \beta^E = 34.90 \ \text{USD/MWh}
  \]
- \(\lambda^{E}\): energy risk discount coefficient, initial value
  \[
  \lambda^E = 0.5
  \]
- \(\sigma^E\): energy forecast RMSE, initial value
  \[
  \sigma^E = 44.27 \ \text{USD/MWh}
  \]
- \(m^E\): additional conservative energy margin, initial value
  \[
  m^E = 10 \ \text{USD/MWh}
  \]

Define the **robust energy value**:

\[
\tilde P_t^E = \hat P_t^E + \beta^E - \lambda^E \sigma^E - m^E
\qquad \forall t\in\mathcal T
\]

With the initial calibration from the report:

\[
\tilde P_t^E = \hat P_t^E + 34.90 - 0.5\times 44.27 - 10
\]

## 3.3 New ramp safety-margin parameters [Rec 3]

Introduce:

\[
\rho_i^{up}\in[0,1),\qquad \rho_i^{dn}\in[0,1)
\]

Initial recommended values:

\[
\rho_i^{up}=0.10,\qquad \rho_i^{dn}=0.10
\qquad \forall i\in\mathcal I
\]

Effective interval ramp limits:

\[
\overline R_i^{up,eff}=(1-\rho_i^{up})R_i^{up}\cdot 30
\]

\[
\overline R_i^{dn,eff}=(1-\rho_i^{dn})R_i^{dn}\cdot 30
\]

## 3.4 New FCAS enablement derating parameters [Rec 4]

Introduce service-specific enablement safety margin:

\[
m^{en}_{i,f}\ge 0
\]

Recommended initial values:

- for \(f\in\{3,5,7\}\):
  \[
  m^{en}_{i,f}=15\ \text{MW}
  \]
- for other FCAS services:
  \[
  m^{en}_{i,f}=10\ \text{MW}
  \]

Define effective FCAS upper enablement limit:

\[
Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}
\]

## 3.5 New bid reconstruction parameter [Rec 5]

Introduce fixed monotone spread vector for post-processed energy bids:

\[
s_p^{E},\qquad p\in\mathcal P
\]

Recommended initial values:

\[
(s_1^E,\dots,s_{10}^E)=(0,3,6,10,15,22,30,45,70,120)
\]

with monotonicity:

\[
s_{p+1}^E\ge s_p^E,\qquad \forall p=1,\dots,9
\]

---

# 4. Refined objective function

## 4.1 Core optimisation objective after modification

### Before
The original energy revenue term was:

\[
\Delta t\sum_{i,t}\hat P_t^E\cdot LF_i\cdot Q_{i,t}^E
\]

### After [Rec 1]
Replace \(\hat P_t^E\) by the robust value \(\tilde P_t^E\):

\[
\max \Pi^{rob}=
\sum_{i\in\mathcal I}\Bigg[
\underbrace{\Delta t\sum_{t\in\mathcal T}\tilde P_t^E\cdot LF_i\cdot Q^E_{i,t}}_{\text{Robust energy value}}
+
\underbrace{\Delta t\sum_{t\in\mathcal T}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}\cdot Q^{AS}_{i,t,f}}_{\text{FCAS revenue, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T}C^{var,PWL}_{i,t}}_{\text{Variable cost, unchanged}}
-
\underbrace{\sum_{t\in\mathcal T}C^{SU}_i v_{i,t}}_{\text{Startup cost, unchanged}}
\Bigg]
\]

### Traceability and causal logic
- **Source:** **[Rec 1]**
- **Why modified:** The report identifies \(\hat P_t^E\) as invalid and the main source of non-robust decisions.
- **What changed:** Raw energy-price arbitrage coefficients are replaced by bias-corrected, risk-discounted coefficients.
- **Expected effect:** Lower overreaction to unusable energy forecast inputs, reduced downstream instability in dispatch, ramping, and FCAS feasibility.

## 4.2 Rolling optimisation execution logic [Rec 1]

The refined strategy is no longer a single static once-per-day solve.  
Instead, it is executed in **rolling horizon** form.

At each decision time \(\tau\in\mathcal T\):

1. observe the current unit state carried from the previous implementation step;
2. solve the refined optimisation over the remaining horizon
   \[
   t=\tau,\tau+1,\dots,48
   \]
   using updated point forecasts \(\hat P_t^E,\hat P^{AS}_{f,t}\);
3. implement only the first interval decision at time \(\tau\);
4. roll forward to \(\tau+1\) and repeat.

### Traceability
- **Source:** **[Rec 1]**
- **Why modified:** The recommendation explicitly requires rolling re-optimisation rather than a once-per-day static optimisation.
- **What changed:** The decision framework is receding horizon.
- **Expected effect:** Forecast errors are corrected through time instead of being locked in for the full day.

---

# 5. Refined constraint set

---

## 5.1 Energy-bid-band optimisation constraints

### 5.1.1 Constraints removed from the core optimisation [Rec 2, Rec 5]

The following original constraints are **removed from the core MILP**:

- \(C1\) Price band mutual exclusivity
- \(C2\) Shared 10-band limit
- \(C3a\) Inactive band quantity forced to zero
- \(C3b\) Uncleared band quantity forced to zero
- \(C3c\) Load-up price clearing condition
- \(C3d\) Load-down price clearing condition
- \(C7\) Load-up quantity upper bound
- \(C8\) Load-down quantity equals SDL
- \(C11\) Load-up price monotonicity
- \(C12\) Load-down price monotonicity and range
- \(C13\) Load-up price floor
- \(C5e\) Uncleared FCAS band quantity forced to zero
- \(C5f\) FCAS price clearing condition

### Why these are removed
- **[Rec 2]** explicitly requires removing forecast-clearing binaries and constraints tied only to those binaries.
- **[Rec 5]** explicitly requires removing direct optimisation of static energy bid bands from the core model.

### Comparative explanation
- **Before:** the MILP jointly solved dispatch, bid prices, bid-band activation, and forecast-based clearing acceptance.
- **After:** the MILP solves **dispatch and FCAS quantities only**; market bid bands are reconstructed after the solve.

---

## 5.2 Core physical energy constraints

These constraints remain, with only the noted changes.

### (R1) Dispatch physical bounds — unchanged
Equivalent to original \(C6\):

\[
\underline Q_i^E\cdot u_{i,t}\le Q_{i,t}^E\le \overline Q_i^E\cdot u_{i,t},
\qquad \forall i,t
\]

### (R2) Self-dispatch bounds — unchanged
Equivalent to original \(C4\):

\[
\underline Q_i^E\cdot u_{i,t}\le Q_{i,t}^{self}\le \overline Q_i^E\cdot u_{i,t},
\qquad \forall i,t
\]

### Note on \(Q^{self}_{i,t}\)
Although the original band-linked equation \(Q^{off}_{i,t}=Q^{self}_{i,t}\) is removed from the core by **[Rec 2]** and **[Rec 5]**, the self-dispatch variable itself is kept because the recommendation examples still use \(Q^{self*}_{i,t}\) in bid reconstruction. Thus, \(Q^{self}_{i,t}\) remains part of the solved dispatch trajectory.

---

## 5.3 Ramp constraints

### Before
Original \(C15\) and \(C16\):

\[
Q^E_{i,t}-Q^E_{i,t-1}\le R_i^{up}\cdot 30
\]

\[
Q^E_{i,t-1}-Q^E_{i,t}\le R_i^{dn}\cdot 30
\]

### After [Rec 3]
Use effective derated ramp capability:

#### (R3) Ramp-up with safety margin
\[
Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho_i^{up})R_i^{up}\cdot 30,
\qquad \forall i,\ t\ge 2
\]

#### (R4) Ramp-down with safety margin
\[
Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho_i^{dn})R_i^{dn}\cdot 30,
\qquad \forall i,\ t\ge 2
\]

With initial values:

\[
\rho_i^{up}=0.10,\qquad \rho_i^{dn}=0.10
\]

### Traceability and causal logic
- **Source:** **[Rec 3]**
- **Why modified:** The report finds the ramp constraints are physically correct but are used too aggressively under forecast error.
- **What changed:** 10% of technical ramp capability is reserved as robustness headroom.
- **Expected effect:** Reduced aggressive MW movement and fewer forecast-only ramp bindings.

---

## 5.4 Unit commitment constraints — unchanged

The unit commitment structure is **unchanged**.

### (R5) Startup/shutdown logic
\[
v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1},
\qquad \forall i,t
\]

with initial condition retained from the original model:
\[
u_{i,0}=1
\]

### (R6) Startup/shutdown mutual exclusivity
\[
v_{i,t}+w_{i,t}\le 1,
\qquad \forall i,t
\]

### (R7) Minimum up time
\[
\sum_{s=\max(1,t-MUT_i+1)}^{t} v_{i,s}\le u_{i,t},
\qquad \forall i,t
\]

### (R8) Minimum down time
\[
\sum_{s=\max(1,t-MDT_i+1)}^{t} w_{i,s}\le 1-u_{i,t},
\qquad \forall i,t
\]

### Traceability
- **Unchanged**
- No recommendation asks for modifications to startup logic, MUT, or MDT.

---

## 5.5 FCAS quantity aggregation — unchanged in substance

### (R9) FCAS quantity definition
\[
Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f},
\qquad \forall i,t,f
\]

### Traceability
- **Unchanged**, except that forecast-clearing binary linkage has been removed from the core per **[Rec 2]**.

---

## 5.6 FCAS monotonicity — unchanged

### (R10) FCAS enablement price monotonicity
\[
p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f},
\qquad \forall i,\ q\in\{1,\dots,9\},\ f\in\mathcal F
\]

### Note
This logic is **unchanged** because the report does not explicitly recommend removing FCAS price-band optimisation itself; it only removes **forecast-clearing binaries** from the core and leaves FCAS forecast quality untreated as a dominant issue.

---

## 5.7 FCAS technical feasibility constraints

### (R11) FCAS response capability upper bound — unchanged
Equivalent to original \(C21\):

\[
Q^{AS}_{i,t,f}\le \overline R_{i,f}\cdot u_{i,t},
\qquad \forall i,t,f
\]

### (R12a) FCAS enablement lower-limit constraint — unchanged
Original lower enablement condition in \(C22\) remains unchanged:

\[
Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

### (R12b) FCAS enablement upper-limit constraint — modified [Rec 4]

#### Before
\[
Q^E_{i,t}\le Q^{en,max}_{i,f}+M(1-z_{i,t,f})
\]

#### After
\[
Q^E_{i,t}\le Q^{en,max,eff}_{i,f}+M(1-z_{i,t,f}),
\qquad \forall i,t,f
\]

where

\[
Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}
\]

and initially:

\[
m^{en}_{i,f}=
\begin{cases}
15, & f\in\{3,5,7\} \\
10, & \text{otherwise}
\end{cases}
\]

### (R12c) FCAS service activation link — unchanged
\[
Q^{AS}_{i,t,f}\le M z_{i,t,f},
\qquad \forall i,t,f
\]

### Traceability and causal logic
- **Source:** **[Rec 4]**
- **Why modified:** Actual scenarios require \(C22b\) to bind more often than forecast solves, implying insufficient reserve headroom.
- **What changed:** Effective enablement maxima are internally derated by service-specific margins.
- **Expected effect:** More robust FCAS-energy sharing and fewer ex post feasibility surprises.

---

## 5.8 FCAS response-time constraints — unchanged

### (R13a) Raise services
\[
Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{raise}
\]

### (R13b) Lower services
\[
Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},
\qquad \forall i,t,\ f\in\mathcal F^{lower}
\]

### Traceability
- **Unchanged**
- No recommendation requests changes to these constraints.

---

## 5.9 Energy–FCAS co-optimisation sharing constraints — unchanged

### (R14) Raise FCAS headroom
\[
Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}
\le \overline Q_i^E u_{i,t},
\qquad \forall i,t
\]

### (R15) Lower FCAS footroom
\[
Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}
\ge \underline Q_i^E u_{i,t},
\qquad \forall i,t
\]

### Traceability
- **Unchanged**
- The report explicitly points to improving \(C22b\), not replacing \(C24\) or \(C25\).

---

## 5.10 Variable cost PWL approximation — unchanged

The PWL approximation remains unchanged:

\[
C^{var,PWL}_{i,t}=\text{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right)
\]

with the same breakpoints and cost definitions as in the original model.

### Traceability
- **Unchanged**
- No recommendation concerns variable-cost approximation.

---

# 6. Complete refined optimisation model

The refined rolling-horizon optimisation solved at each decision epoch \(\tau\) is:

\[
\max \Pi^{rob}_\tau=
\sum_{i\in\mathcal I}\Bigg[
\Delta t\sum_{t=\tau}^{48}\tilde P_t^E LF_i Q^E_{i,t}
+\Delta t\sum_{t=\tau}^{48}\sum_{f\in\mathcal F}\hat P^{AS}_{f,t}Q^{AS}_{i,t,f}
-\sum_{t=\tau}^{48}C^{var,PWL}_{i,t}
-\sum_{t=\tau}^{48}C_i^{SU}v_{i,t}
\Bigg]
\]

subject to, for all \(i,t,f\) in the relevant rolling horizon:

1. **Dispatch bounds**
   \[
   \underline Q_i^E u_{i,t}\le Q_{i,t}^E\le \overline Q_i^E u_{i,t}
   \]

2. **Self-dispatch bounds**
   \[
   \underline Q_i^E u_{i,t}\le Q_{i,t}^{self}\le \overline Q_i^E u_{i,t}
   \]

3. **Ramp-up with margin**
   \[
   Q^E_{i,t}-Q^E_{i,t-1}\le (1-\rho_i^{up})R_i^{up}\cdot 30
   \qquad (t\ge \tau+1)
   \]

4. **Ramp-down with margin**
   \[
   Q^E_{i,t-1}-Q^E_{i,t}\le (1-\rho_i^{dn})R_i^{dn}\cdot 30
   \qquad (t\ge \tau+1)
   \]

5. **Startup/shutdown logic**
   \[
   v_{i,t}-w_{i,t}=u_{i,t}-u_{i,t-1}
   \]

6. **Startup/shutdown mutual exclusivity**
   \[
   v_{i,t}+w_{i,t}\le 1
   \]

7. **Minimum up time**
   \[
   \sum_{s=\max(\tau,t-MUT_i+1)}^{t}v_{i,s}\le u_{i,t}
   \]

8. **Minimum down time**
   \[
   \sum_{s=\max(\tau,t-MDT_i+1)}^{t}w_{i,s}\le 1-u_{i,t}
   \]

9. **FCAS aggregation**
   \[
   Q^{AS}_{i,t,f}=\sum_{q\in\mathcal Q} q^{AS}_{i,t,q,f}
   \]

10. **FCAS price monotonicity**
   \[
   p^{AS}_{i,q+1,f}\ge p^{AS}_{i,q,f}
   \]

11. **FCAS response capability**
   \[
   Q^{AS}_{i,t,f}\le \overline R_{i,f}u_{i,t}
   \]

12. **FCAS enablement lower bound**
   \[
   Q^E_{i,t}\ge Q^{en,min}_{i,f}-M(1-z_{i,t,f})
   \]

13. **FCAS enablement upper bound with derating**
   \[
   Q^E_{i,t}\le Q^{en,max,eff}_{i,f}+M(1-z_{i,t,f})
   \]

14. **FCAS service activation link**
   \[
   Q^{AS}_{i,t,f}\le M z_{i,t,f}
   \]

15. **Response-time raise**
   \[
   Q^{AS}_{i,t,f}\le R_i^{up}\tau_{i,f},
   \qquad f\in\mathcal F^{raise}
   \]

16. **Response-time lower**
   \[
   Q^{AS}_{i,t,f}\le R_i^{dn}\tau_{i,f},
   \qquad f\in\mathcal F^{lower}
   \]

17. **Raise headroom**
   \[
   Q^E_{i,t}+\sum_{f\in\mathcal F^{raise}}Q^{AS}_{i,t,f}\le \overline Q_i^E u_{i,t}
   \]

18. **Lower footroom**
   \[
   Q^E_{i,t}-\sum_{f\in\mathcal F^{lower}}Q^{AS}_{i,t,f}\ge \underline Q_i^E u_{i,t}
   \]

19. **PWL variable cost**
   \[
   C^{var,PWL}_{i,t}=\text{PWL}\!\left(Q^E_{i,t};\{x_i^k,y_i^k\}_{k=0}^K\right)
   \]

---

# 7. Post-solve bid reconstruction logic

This section is required to keep the refined strategy **complete and executable**, because **[Rec 2]** and **[Rec 5]** remove bid-price optimisation from the core MILP.

## 7.1 Purpose
After solving the rolling-horizon dispatch problem, reconstruct market-compliant bids from the optimal dispatch trajectory:

\[
Q_{i,t}^{E*},\quad Q_{i,t}^{self*},\quad Q_{i,t,f}^{AS*},\quad u_{i,t}^*
\]

## 7.2 Energy load-up bid price reconstruction [Rec 5]

For each unit \(i\), choose a reference dispatch level \(Q^{E*}_{i,\tau}\) from the current implementation interval \(\tau\), and define:

\[
p^{load}_{i,p}=c_i^{MC}(Q^{E*}_{i,\tau})+s_p^E,
\qquad p\in\mathcal P
\]

where:

\[
c_i^{MC}(Q)=\frac{c_i^{fuel}}{LF_i}\left(a_i+2b_iQ+3c_iQ^2\right)+c_i^{VOC}
\]

and \((s_p^E)\) is the fixed monotone spread vector:

\[
(0,3,6,10,15,22,30,45,70,120)
\]

This guarantees:

\[
p^{load}_{i,p+1}\ge p^{load}_{i,p}
\]

### Traceability
- **Source:** **[Rec 5]**
- **Why modified:** Static band prices should no longer be endogenous reactions to unreliable energy price forecasts.
- **What changed:** Monotone prices are reconstructed from solved dispatch and a fixed spread template.
- **Expected effect:** \(C11\)-type sensitivity is removed from the core dispatch optimisation.

## 7.3 Energy quantity bucket allocation [Rec 2, Rec 5]

For each interval \(t\), allocate solved energy quantity \(Q_{i,t}^{E*}\) and self-dispatch level \(Q_{i,t}^{self*}\) into bid bands using a deterministic bucket rule:

\[
q^{load}_{i,t,p}=\operatorname{alloc}_p\!\left(Q_{i,t}^{E*},Q_{i,t}^{self*}\right)
\]

\[
q^{off}_{i,t,p}=\operatorname{bucket}_p\!\left(Q_{i,t}^{self*}\right)
\]

subject to reconstruction consistency:

\[
\sum_{p\in\mathcal P} q^{load}_{i,t,p}=Q_{i,t}^{E*}-Q_{i,t}^{self*}
\]

\[
\sum_{p\in\mathcal P} q^{off}_{i,t,p}=Q_{i,t}^{self*}
\]

\[
q^{load}_{i,t,p}\ge 0,\qquad q^{off}_{i,t,p}\ge 0
\]

and market-compliant 10-band formatting.

### Traceability
- **Source:** **[Rec 2]**, **[Rec 5]**
- **Why modified:** Dispatch must be optimised first; band quantities should be reconstructed afterward rather than being determined through forecast-clearing binaries.
- **What changed:** Band quantities are now derived from solved dispatch.
- **Expected effect:** Elimination of threshold-driven acceptance flips from the core model.

## 7.4 FCAS bid post-processing [Rec 2]

Because \(\alpha^{AS}\) and forecast-clearing logic are removed from the core per **[Rec 2]**, FCAS bid formatting is also performed post-solve so that submitted FCAS bands reflect solved enabled quantities \(Q_{i,t,f}^{AS*}\) while preserving FCAS band ordering and market submission structure.

### Traceability
- **Source:** **[Rec 2]**
- **What changed:** Forecast-clearing emulation is removed from the optimisation core; compliance formatting occurs after optimisation.
- **Unchanged aspect:** FCAS quantity feasibility itself is still determined in the core optimisation.

---

# 8. Side-by-side comparison of original vs refined strategy

## 8.1 Energy valuation
- **Original:**  
  \[
  \hat P_t^E
  \]
  directly enters the objective as trusted energy value.
- **Refined [Rec 1]:**  
  \[
  \tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
  \]
  replaces the raw coefficient.

## 8.2 Solve timing
- **Original:** once-per-day static optimisation.
- **Refined [Rec 1]:** rolling-horizon re-optimisation across the day.

## 8.3 Market-clearing emulation
- **Original:** energy and FCAS clearing are represented by forecast-based acceptance binaries \(\alpha\).
- **Refined [Rec 2]:** acceptance binaries are removed from the core MILP; dispatch is solved directly.

## 8.4 Energy bid-band optimisation
- **Original:** the MILP optimises \(p^{load}, p^{off}, \delta^{load}, \delta^{off}\) directly.
- **Refined [Rec 5]:** these are removed from the core; monotone bid bands are reconstructed after dispatch is solved.

## 8.5 Ramp usage
- **Original:** full physical ramp capability is used:
  \[
  R_i^{up}\cdot 30,\quad R_i^{dn}\cdot 30
  \]
- **Refined [Rec 3]:** only derated effective ramp is available:
  \[
  (1-\rho_i^{up})R_i^{up}\cdot 30,\quad (1-\rho_i^{dn})R_i^{dn}\cdot 30
  \]

## 8.6 FCAS enablement upper limits
- **Original:** nominal upper enablement bound \(Q^{en,max}_{i,f}\).
- **Refined [Rec 4]:** derated effective upper limit
  \[
  Q^{en,max,eff}_{i,f}=Q^{en,max}_{i,f}-m^{en}_{i,f}
  \]

---

# 9. Final complete refined strategy in natural language

At each trading interval, Bayswater solves a **rolling-horizon, point-forecast-based, risk-adjusted co-optimisation** of energy dispatch, FCAS enablement, and unit commitment across all four units.

The model no longer treats the raw energy price forecast as fully trustworthy. Instead, it converts the point forecast into a **robust internal energy value** by adding a bias correction and subtracting a risk discount and conservative margin:

\[
\tilde P_t^E=\hat P_t^E+\beta^E-\lambda^E\sigma^E-m^E
\]

using the initial calibration recommended in **[Rec 1]**.

The core optimisation then maximises:
- robust energy value,
- plus FCAS revenue,
- minus variable production cost,
- minus startup cost,

subject to:
- unit capacity limits,
- unit commitment logic,
- minimum up/down times,
- ramping with a 10% safety margin,
- FCAS technical feasibility,
- FCAS enablement bounds with service-specific derating,
- and energy/FCAS capacity-sharing constraints.

The model **does not** use forecast-clearing acceptance binaries in the core solve. It also **does not** optimise static energy bid-band prices directly. Instead, it first determines a stable physically feasible dispatch trajectory, then reconstructs market-compliant monotone energy bids and FCAS bid bands afterward using fixed monotone templates and solved dispatch quantities.

This refined architecture directly implements:
- **[Rec 1]** robust energy valuation and rolling optimisation,
- **[Rec 2]** removal of forecast-clearing binaries from the core,
- **[Rec 3]** ramp safety margins,
- **[Rec 4]** FCAS enablement derating,
- **[Rec 5]** dispatch-first monotone bid reconstruction.

If you want, I can next rewrite this into a **clean “final model specification” format** with numbered equations only, suitable for direct inclusion in a methodology report.
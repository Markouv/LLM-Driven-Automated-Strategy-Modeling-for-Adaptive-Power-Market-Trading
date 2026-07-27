# Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

## 1. Notation and Definitions

### 1.1 Sets and Indices

| Symbol                                           | Type   | Description                                                  |
| ------------------------------------------------ | ------ | ------------------------------------------------------------ |
| $\mathcal{I} = \{1,2,3,4\}$                      | Set    | Generator unit set (BW01, BW02, BW03, BW04)                  |
| $\mathcal{T} = \{1,\dots,288\}$                  | Set    | All 5-minute trading intervals in a trading day              |
| $\mathcal{P} = \{1,\dots,10\}$                   | Set    | Energy bid price band indices (shared by load-up and load-down) |
| $\mathcal{Q} = \{1,\dots,10\}$                   | Set    | FCAS bid price band indices                                  |
| $\mathcal{F}$                                    | Set    | FCAS service type set (see table below)                      |
| $\mathcal{F}^{\text{raise}} \subset \mathcal{F}$ | Subset | Raise FCAS service type subset                               |
| $\mathcal{F}^{\text{lower}} \subset \mathcal{F}$ | Subset | Lower FCAS service type subset                               |
| $i$                                              | Index  | Unit index, $i \in \mathcal{I}$                              |
| $t$                                              | Index  | Trading interval index, $t \in \mathcal{T}$                  |
| $p$                                              | Index  | Energy bid price band index, $p \in \mathcal{P}$             |
| $q$                                              | Index  | FCAS bid price band index, $q \in \mathcal{Q}$               |
| $f$                                              | Index  | FCAS service type index, $f \in \mathcal{F}$                 |

**FCAS Service Type Set $\mathcal{F}$ Enumeration:**

| Symbol | Service Name     | Response Time | Direction | Index |
| ------ | ---------------- | ------------- | --------- | ----- |
| FR     | Fast Raise       | 6 seconds     | Raise     | 0     |
| FL     | Fast Lower       | 6 seconds     | Lower     | 1     |
| SR     | Slow Raise       | 60 seconds    | Raise     | 2     |
| SL     | Slow Lower       | 60 seconds    | Lower     | 3     |
| DR     | Delayed Raise    | 5 minutes     | Raise     | 4     |
| DL     | Delayed Lower    | 5 minutes     | Lower     | 5     |
| RR     | Regulation Raise | 5 minutes     | Raise     | 6     |
| RL     | Regulation Lower | 5 minutes     | Lower     | 7     |

---

### 1.2 Decision Variables

**Energy Bidding Variables (Load-up/Load-down Structure):**

| Symbol                       | Domain         | Description                                                  |
| ---------------------------- | -------------- | ------------------------------------------------------------ |
| $p^{\text{load}}_{i,p}$      | $\mathbb{R}_+$ | Unit $i$ load-up band $p$ price offer (USD/MWh, at RRN)      |
| $p^{\text{off}}_{i,p}$       | $\mathbb{R}_-$ | Unit $i$ load-down band $p$ price offer (USD/MWh, must be negative) |
| $q^{\text{load}}_{i,t,p}$    | $\mathbb{Z}_+$ | Unit $i$ load-up band $p$ quantity bid at interval $t$ (MW)  |
| $q^{\text{off}}_{i,t,p}$     | $\mathbb{Z}_+$ | Unit $i$ load-down band $p$ quantity bid at interval $t$ (MW) |
| $\delta^{\text{load}}_{i,p}$ | $\{0,1\}$      | Binary indicator: unit $i$ load-up band $p$ is activated     |
| $\delta^{\text{off}}_{i,p}$  | $\{0,1\}$      | Binary indicator: unit $i$ load-down band $p$ is activated   |
| $Q^{\text{self}}_{i,t}$      | $\mathbb{R}_+$ | Unit $i$ self-dispatch level (SDL) at interval $t$ (MW)      |

**Unit Commitment Variables:**

| Symbol    | Domain    | Description                                                  |
| --------- | --------- | ------------------------------------------------------------ |
| $u_{i,t}$ | $\{0,1\}$ | Unit $i$ online status at interval $t$ (1=online, 0=offline) |
| $v_{i,t}$ | $\{0,1\}$ | Unit $i$ startup indicator at interval $t$ (1=starts up)     |
| $w_{i,t}$ | $\{0,1\}$ | Unit $i$ shutdown indicator at interval $t$ (1=shuts down)   |

**FCAS Bidding Variables:**

| Symbol                    | Domain         | Description                                                  |
| ------------------------- | -------------- | ------------------------------------------------------------ |
| $p^{\text{AS}}_{i,q,f}$   | $\mathbb{R}_+$ | Unit $i$ FCAS service $f$ band $q$ enablement price (USD/MW/h) |
| $q^{\text{AS}}_{i,t,q,f}$ | $\mathbb{Z}_+$ | Unit $i$ FCAS service $f$ band $q$ quantity bid at interval $t$ (MW) |

---

### 1.3 Intermediate Variables (Auxiliary Expressions)

| Symbol                  | Expression                                                   | Description                                                  |
| ----------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| $Q^{\text{load}}_{i,t}$ | $\displaystyle\sum_{p \in \mathcal{P}} q^{\text{load}}_{i,t,p}$ | Unit $i$ total load-up cleared quantity at interval $t$ (MW) |
| $Q^{\text{off}}_{i,t}$  | $\displaystyle\sum_{p \in \mathcal{P}} q^{\text{off}}_{i,t,p}$ | Unit $i$ total load-down cleared quantity at interval $t$ (MW) |
| $Q^{E}_{i,t}$           | $Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}$               | Unit $i$ actual dispatched output at interval $t$ (MW)       |
| $Q^{\text{AS}}_{i,t,f}$ | $\displaystyle\sum_{q \in \mathcal{Q}} q^{\text{AS}}_{i,t,q,f}$ | Unit $i$ total FCAS service $f$ enabled quantity at interval $t$ (MW) |
| $z_{i,t,f}$             | $\{0,1\}$                                                    | Auxiliary binary: whether unit $i$ provides service $f$ at interval $t$ |

---

### 1.4 Known Parameters (Input Data)

**Price Forecast Inputs:**

| Symbol                      | Unit     | Description                                             |
| --------------------------- | -------- | ------------------------------------------------------- |
| $\hat{P}^{E}_t$             | USD/MWh  | Regional reference price (RRP) forecast at interval $t$ |
| $\hat{P}^{\text{AS}}_{f,t}$ | USD/MW/h | FCAS service $f$ market price forecast at interval $t$  |

**Unit Physical Parameters:**

| Symbol                | Unit   | Description                          | Value (by unit)            |
| --------------------- | ------ | ------------------------------------ | -------------------------- |
| $\overline{Q}^{E}_i$  | MW     | Unit $i$ maximum generation capacity | BW01: 660; BW02/03/04: 685 |
| $\underline{Q}^{E}_i$ | MW     | Unit $i$ minimum loading level       | BW01: 200; BW02/03/04: 170 |
| $R^{\text{up}}_i$     | MW/min | Unit $i$ ramp-up rate                | 137 (all units)            |
| $R^{\text{dn}}_i$     | MW/min | Unit $i$ ramp-down rate              | 137 (all units)            |
| $LF_i$                | -      | Unit $i$ intra-regional loss factor  | 0.9762 (all units)         |

**Cost Parameters (Quadratic Heat Rate Model):**

| Symbol               | Unit    | Description                                                  | Value (all units) |
| -------------------- | ------- | ------------------------------------------------------------ | ----------------- |
| $c^{\text{fuel}}_i$  | USD/GJ  | Unit $i$ fuel cost                                           | 3.50              |
| $a_i$                | GJ/MWh  | Unit $i$ heat rate quadratic coefficient (constant term)     | 11.8              |
| $b_i$                | GJ/MWh² | Unit $i$ heat rate quadratic coefficient (linear term)       | -0.0095           |
| $c_i$                | GJ/MWh³ | Unit $i$ heat rate quadratic coefficient (quadratic term)    | 1.5×10⁻⁵          |
| $e_i(Q)$             | GJ/MWh  | Unit $i$ heat rate function, $e_i(Q) = a_i + b_i \cdot Q + c_i \cdot Q^2$ | -                 |
| $c^{\text{VOC}}_i$   | USD/MWh | Unit $i$ variable operating cost                             | 4.00              |
| $c^{\text{MC}}_i(Q)$ | USD/MWh | Unit $i$ marginal generation cost, $c^{\text{MC}}_i(Q) = \frac{c^{\text{fuel}}_i}{LF_i}[a_i + 2b_iQ + 3c_iQ^2] + c^{\text{VOC}}_i$ | -                 |

**Startup Cost Parameters (Aurecon/ElectraNet 2020, Black Coal reference = Bayswater):**

| Symbol              | Unit      | Description                                                  | Value                              |
| ------------------- | --------- | ------------------------------------------------------------ | ---------------------------------- |
| $C^{\text{hot}}_i$  | USD/MW    | Unit $i$ hot-start cost (offline < 8h)                       | 298 USD/MW                         |
| $C^{\text{warm}}_i$ | USD/MW    | Unit $i$ warm-start cost (8h ≤ offline < 48h)                | 379 USD/MW                         |
| $C^{\text{cold}}_i$ | USD/MW    | Unit $i$ cold-start cost (offline ≥ 48h)                     | 549 USD/MW                         |
| $C^{\text{SU}}_i$   | USD       | Unit $i$ single startup cost, $C^{\text{SU}}_i = C^{\text{hot}}_i \times \overline{Q}^{E}_i$ | BW01: 196,680; BW02/03/04: 204,130 |
| $MUT_i$             | intervals | Unit $i$ minimum up time                                     | 48 intervals = 4 hours             |
| $MDT_i$             | intervals | Unit $i$ minimum down time                                   | 96 intervals = 8 hours             |

**Market Rule Parameters:**

| Symbol                       | Unit    | Description                                       |
| ---------------------------- | ------- | ------------------------------------------------- |
| $\overline{P}^{\text{MPC}}$  | USD/MWh | Market price cap (approximately USD 16,600/MWh)   |
| $\underline{P}^{\text{MFP}}$ | USD/MWh | Market floor price (approximately -USD 1,000/MWh) |
| $\Delta t$                   | h       | Trading interval duration, $\Delta t = 1/12$ h    |

**FCAS Technical Parameters:**

| Symbol                | Unit | Description                                  |
| --------------------- | ---- | -------------------------------------------- |
| $\overline{R}_f$      | MW   | FCAS service $f$ maximum response capability |
| $Q^{\text{en,max}}_f$ | MW   | FCAS service $f$ upper enablement limit      |
| $Q^{\text{en,min}}_f$ | MW   | FCAS service $f$ lower enablement limit      |
| $\tau_f$              | min  | FCAS service $f$ response time requirement   |

---

## 2. Constraints

### 2.1 Energy Bidding Structure Constraints (Load-up/Load-down)

**(C1) Price Band Mutual Exclusivity:**

Each price band can only be designated as either load-up or load-down:

$$\delta^{\text{load}}_{i,p} + \delta^{\text{off}}_{i,p} \leq 1, \qquad \forall i \in \mathcal{I},\ p \in \mathcal{P}$$

**(C2) Shared 10-Band Limit (NEM Rule 3.8.6(a)(1)):**

Total number of load-up and load-down bands cannot exceed 10:

$$\sum_{p \in \mathcal{P}} \delta^{\text{load}}_{i,p} + \sum_{p \in \mathcal{P}} \delta^{\text{off}}_{i,p} \leq 10, \qquad \forall i \in \mathcal{I}$$

**(C3) Inactive Band Quantity Forced to Zero:**

$$q^{\text{load}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ p \in \mathcal{P}$$

$$q^{\text{off}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \delta^{\text{off}}_{i,p}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ p \in \mathcal{P}$$

**(C4) Self-Dispatch Level and Unit Commitment Status:**

$$\underline{Q}^{E}_i \cdot u_{i,t} \leq Q^{\text{self}}_{i,t} \leq \overline{Q}^{E}_i \cdot u_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C5) Intermediate Variable Definitions:**

$$Q^{\text{load}}_{i,t} = \sum_{p \in \mathcal{P}} q^{\text{load}}_{i,t,p}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

$$Q^{\text{off}}_{i,t} = \sum_{p \in \mathcal{P}} q^{\text{off}}_{i,t,p}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

$$\boxed{Q^{E}_{i,t} = Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C6) Actual Output Physical Constraints:**

$$\underline{Q}^{E}_i \cdot u_{i,t} \leq Q^{E}_{i,t} \leq \overline{Q}^{E}_i \cdot u_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C7) Load-up Band Total Quantity Upper Bound:**

$$Q^{\text{load}}_{i,t} \leq \overline{Q}^{E}_i - Q^{\text{self}}_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C8) Load-down Band Total Equals SDL (NEM Rule 3.8.6(a)(3)):**

$$\boxed{Q^{\text{off}}_{i,t} = Q^{\text{self}}_{i,t}}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C11) Load-up Price Monotonicity:**

$$p^{\text{load}}_{i,p+1} \geq p^{\text{load}}_{i,p}, \qquad \forall i \in \mathcal{I},\ p \in \{1,\dots,9\}$$

**(C11b) Inactive Load-up Band Price Forced to Zero:**

$$p^{\text{load}}_{i,p} \leq \overline{P}^{\text{MPC}} \cdot LF_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i \in \mathcal{I},\ p \in \mathcal{P}$$

**(C13) Load-up Price Floor (Marginal Cost Protection):**

Define marginal cost at minimum output:

$$c^{\text{MC}}_{i,\text{min}} = \frac{c^{\text{fuel}}_i}{LF_i}\left[a_i + 2b_i \cdot \underline{Q}^{E}_i + 3c_i \cdot (\underline{Q}^{E}_i)^2\right] + c^{\text{VOC}}_i$$

Then:

$$p^{\text{load}}_{i,p} \geq c^{\text{MC}}_{i,\text{min}} \cdot LF_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i \in \mathcal{I},\ p \in \mathcal{P}$$

**(C12) Load-down Price Monotonicity:**

$$p^{\text{off}}_{i,p+1} \geq p^{\text{off}}_{i,p}, \qquad \forall i \in \mathcal{I},\ p \in \{1,\dots,9\}$$

$$\underline{P}^{\text{MFP}} \cdot LF_i \leq p^{\text{off}}_{i,p} \leq -10^{-6}, \qquad \forall i \in \mathcal{I},\ p \in \mathcal{P}$$

---

### 2.2 Unit Physical Operation Constraints

**(C15) Ramp-up Constraint:**

$$Q^{E}_{i,t} - Q^{E}_{i,t-1} \leq R^{\text{up}}_i \cdot 5, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T} \setminus \{1\}$$

**(C16) Ramp-down Constraint:**

$$Q^{E}_{i,t-1} - Q^{E}_{i,t} \leq R^{\text{dn}}_i \cdot 5, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T} \setminus \{1\}$$

---

### 2.3 Unit Commitment Constraints

**(C26a) Startup/Shutdown Logic:**

$$v_{i,t} - w_{i,t} = u_{i,t} - u_{i,t-1}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

where $u_{i,0} = 1$ (assume all units are online at the start of planning horizon).

**(C26b) Startup/Shutdown Mutual Exclusivity:**

$$v_{i,t} + w_{i,t} \leq 1, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C27) Minimum Up Time Constraint (MUT):**

$$\sum_{s=\max(1, t-MUT_i+1)}^{t} v_{i,s} \leq u_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C28) Minimum Down Time Constraint (MDT):**

$$\sum_{s=\max(1, t-MDT_i+1)}^{t} w_{i,s} \leq 1 - u_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

---

### 2.4 FCAS Technical Feasibility Constraints

**(C19) FCAS Enablement Price Monotonicity:**

$$p^{\text{AS}}_{i,q+1,f} \geq p^{\text{AS}}_{i,q,f}, \qquad \forall i \in \mathcal{I},\ q \in \{1,\dots,9\},\ f \in \mathcal{F}$$

$$0 \leq p^{\text{AS}}_{i,q,f} \leq \overline{P}^{\text{MPC}}, \qquad \forall i \in \mathcal{I},\ q \in \mathcal{Q},\ f \in \mathcal{F}$$

**(C21) FCAS Response Capability Upper Bound:**

$$Q^{\text{AS}}_{i,t,f} \leq \overline{R}_f \cdot u_{i,t}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}$$

**(C22) FCAS Enablement Limit Constraints (Big-M Linearization):**

$$Q^{E}_{i,t} \geq Q^{\text{en,min}}_f - M(1 - z_{i,t,f}), \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}$$

$$Q^{E}_{i,t} \leq Q^{\text{en,max}}_f + M(1 - z_{i,t,f}), \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}$$

$$Q^{\text{AS}}_{i,t,f} \leq M \cdot z_{i,t,f}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}$$

**(C23) Response Time Implied Ramp Capability Constraints:**

$$Q^{\text{AS}}_{i,t,f} \leq R^{\text{up}}_i \cdot \tau_f, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}^{\text{raise}}$$

$$Q^{\text{AS}}_{i,t,f} \leq R^{\text{dn}}_i \cdot \tau_f, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F}^{\text{lower}}$$

---

### 2.5 Co-optimisation Capacity Sharing Constraints (Core Constraints)

**(C24) Raise FCAS Capacity Constraint:**

$$\boxed{Q^{E}_{i,t} + \sum_{f \in \mathcal{F}^{\text{raise}}} Q^{\text{AS}}_{i,t,f} \leq \overline{Q}^{E}_i \cdot u_{i,t}}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

**(C25) Lower FCAS Capacity Constraint:**

$$\boxed{Q^{E}_{i,t} - \sum_{f \in \mathcal{F}^{\text{lower}}} Q^{\text{AS}}_{i,t,f} \geq \underline{Q}^{E}_i \cdot u_{i,t}}, \qquad \forall i \in \mathcal{I},\ t \in \mathcal{T}$$

---

## 3. Objective Function

### 3.1 Complete Objective Function (Quadratic Cost Model, Multi-Unit)

$$\boxed{\begin{aligned}
\max \quad \Pi = &\ \sum_{i \in \mathcal{I}} \Bigg[ \underbrace{\Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E}_t \cdot LF_i \cdot Q^{E}_{i,t}}_{\text{Term ①: Spot Market Revenue}} \\
&+ \underbrace{\Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\text{AS}}_{f,t} \cdot Q^{\text{AS}}_{i,t,f}}_{\text{Term ②: FCAS Revenue}} \\
&- \underbrace{\Delta t \sum_{t \in \mathcal{T}} \left[\frac{c^{\text{fuel}}_i}{LF_i}\left(a_i \cdot Q^{E}_{i,t} + b_i \cdot (Q^{E}_{i,t})^2 + c_i \cdot (Q^{E}_{i,t})^3\right) + c^{\text{VOC}}_i \cdot Q^{E}_{i,t}\right]}_{\text{Term ③: Variable Generation Cost (Quadratic)}} \\
&- \underbrace{\sum_{t \in \mathcal{T}} C^{\text{SU}}_i \cdot v_{i,t}}_{\text{Term ④: Startup Cost}} \Bigg]
\end{aligned}}$$

---

### 3.2 Economic Interpretation of Each Term

#### Term ① — Spot Market Revenue (All Units)

$$\Pi^{E} = \sum_{i \in \mathcal{I}} \Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E}_t \cdot LF_i \cdot Q^{E}_{i,t}$$

**Economic Meaning:** Total revenue from selling electricity at connection point spot prices across all four units.

---

#### Term ② — FCAS Revenue (All Units)

$$\Pi^{\text{AS}} = \sum_{i \in \mathcal{I}} \Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\text{AS}}_{f,t} \cdot Q^{\text{AS}}_{i,t,f}$$

**Economic Meaning:** Enablement fee revenue for reserving FCAS capacity (capacity payment) across all four units.

---

#### Term ③ — Variable Generation Cost (Quadratic Heat Rate Model, All Units)

$$C^{\text{var}} = \sum_{i \in \mathcal{I}} \Delta t \sum_{t \in \mathcal{T}} \left[\frac{c^{\text{fuel}}_i}{LF_i}\left(a_i \cdot Q^{E}_{i,t} + b_i \cdot (Q^{E}_{i,t})^2 + c_i \cdot (Q^{E}_{i,t})^3\right) + c^{\text{VOC}}_i \cdot Q^{E}_{i,t}\right]$$

**Derivation:** Heat rate $e_i(Q) = a_i + b_iQ + c_iQ^2$, total cost is:

$$C^{\text{var}} = \sum_{i \in \mathcal{I}} \int_0^{Q^{E}_{i,t}} c^{\text{MC}}_i(Q) \, dQ = \sum_{i \in \mathcal{I}} \frac{c^{\text{fuel}}_i}{LF_i} \int_0^{Q^{E}_{i,t}} (a_i + 2b_iQ + 3c_iQ^2) \, dQ + c^{\text{VOC}}_i \cdot Q^{E}_{i,t}$$

**Economic Meaning:** True generation cost considering part-load efficiency losses for all four units.

---

#### Term ④ — Startup Cost (All Units)

$$C^{\text{SU}} = \sum_{i \in \mathcal{I}} \sum_{t \in \mathcal{T}} C^{\text{SU}}_i \cdot v_{i,t}$$

where $C^{\text{SU}}_i = C^{\text{hot}}_i \times \overline{Q}^{E}_i$ (BW01: USD 196,680; BW02/03/04: USD 204,130 per startup).

**Economic Meaning:** Fuel consumption, equipment wear, and labor costs during unit startup for all four units.

---

### 3.3 Marginal Cost Function (Unit-Specific)

$$c^{\text{MC}}_i(Q) = \frac{c^{\text{fuel}}_i}{LF_i}[a_i + 2b_iQ + 3c_iQ^2] + c^{\text{VOC}}_i$$

**Typical Values (Bayswater, $a=11.8, b=-0.0095, c=1.5 \times 10^{-5}$):**

| Output (MW) | Marginal Cost (USD/MWh) |
| ----------- | ----------------------- |
| 170         | ~40                     |
| 350         | ~34                     |
| 550         | ~33                     |
| 685         | ~36                     |

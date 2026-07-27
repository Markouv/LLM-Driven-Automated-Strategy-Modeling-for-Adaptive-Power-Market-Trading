# Multi-Unit Joint Bidding Strategy Optimization Model for Bayswater Power Station

## 1. Notation and Definitions

### 1.1 Sets and Indices

| Symbol                                           | Type   | Description                                                  |
| ------------------------------------------------ | ------ | ------------------------------------------------------------ |
| $\mathcal{I} = \{1,2,3,4\}$                      | Set    | Generator unit set (BW01–BW04)                               |
| $\mathcal{T} = \{1,\dots,288\}$                  | Set    | All 5-minute trading intervals in a trading day              |
| $\mathcal{P} = \{1,\dots,10\}$                   | Set    | Energy bid price band indices (shared by load-up and load-down) |
| $\mathcal{Q} = \{1,\dots,10\}$                   | Set    | FCAS bid price band indices                                  |
| $\mathcal{F}$                                    | Set    | FCAS service type set (10 services, see table below)         |
| $\mathcal{F}^{\text{raise}} \subset \mathcal{F}$ | Subset | Raise FCAS services, indices $\{0,2,4,6,8\}$                 |
| $\mathcal{F}^{\text{lower}} \subset \mathcal{F}$ | Subset | Lower FCAS services, indices $\{1,3,5,7,9\}$                 |

**FCAS Service Type Set $\mathcal{F}$ (F = 10):**

| Index | Service               | Response Time | Direction |
| ----- | --------------------- | ------------- | --------- |
| 0     | Fast Raise (FR)       | 6 s           | Raise     |
| 1     | Fast Lower (FL)       | 6 s           | Lower     |
| 2     | Slow Raise (SR)       | 60 s          | Raise     |
| 3     | Slow Lower (SL)       | 60 s          | Lower     |
| 4     | Delayed Raise (DR)    | 5 min         | Raise     |
| 5     | Delayed Lower (DL)    | 5 min         | Lower     |
| 6     | Regulation Raise (RR) | 5 min         | Raise     |
| 7     | Regulation Lower (RL) | 5 min         | Lower     |
| 8     | Very Fast Raise       | 1 s           | Raise     |
| 9     | Very Fast Lower       | 1 s           | Lower     |

---

### 1.2 Decision Variables

**Energy Bidding Variables (Load-up / Load-down Structure):**

| Symbol                       | Domain                                                       | Description                                                  |
| ---------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| $p^{\text{load}}_{i,p}$      | $[c^{\text{MC}}_{i,\min} \cdot LF_i,\ \overline{P}^{\text{MPC}} \cdot LF_i]$ | Load-up band $p$ price offer for unit $i$ (USD/MWh, at RRN)  |
| $p^{\text{off}}_{i,p}$       | $[\underline{P}^{\text{MFP}} \cdot LF_i,\ -10^{-6}]$         | Load-down band $p$ price offer for unit $i$ (USD/MWh, strictly negative) |
| $q^{\text{load}}_{i,t,p}$    | $\mathbb{Z}_+$                                               | Load-up band $p$ quantity bid for unit $i$ at interval $t$ (MW) |
| $q^{\text{off}}_{i,t,p}$     | $\mathbb{Z}_+$                                               | Load-down band $p$ quantity bid for unit $i$ at interval $t$ (MW) |
| $\delta^{\text{load}}_{i,p}$ | $\{0,1\}$                                                    | Binary: whether load-up band $p$ of unit $i$ is activated    |
| $\delta^{\text{off}}_{i,p}$  | $\{0,1\}$                                                    | Binary: whether load-down band $p$ of unit $i$ is activated  |
| $Q^{\text{self}}_{i,t}$      | $\mathbb{R}_+$                                               | Self-dispatch level (SDL) of unit $i$ at interval $t$ (MW)   |

**Price Clearing Binary Variables (newly introduced):**

| Symbol                         | Domain    | Description                                                  |
| ------------------------------ | --------- | ------------------------------------------------------------ |
| $\alpha^{\text{load}}_{i,t,p}$ | $\{0,1\}$ | Whether load-up band $p$ of unit $i$ is cleared at interval $t$ |
| $\alpha^{\text{off}}_{i,t,p}$  | $\{0,1\}$ | Whether load-down band $p$ of unit $i$ is cleared at interval $t$ |
| $\alpha^{\text{AS}}_{i,t,q,f}$ | $\{0,1\}$ | Whether FCAS band $q$ of service $f$ for unit $i$ is cleared at interval $t$ |

**Unit Commitment Variables:**

| Symbol    | Domain    | Description                                    |
| --------- | --------- | ---------------------------------------------- |
| $u_{i,t}$ | $\{0,1\}$ | Online status of unit $i$ at interval $t$      |
| $v_{i,t}$ | $\{0,1\}$ | Startup indicator of unit $i$ at interval $t$  |
| $w_{i,t}$ | $\{0,1\}$ | Shutdown indicator of unit $i$ at interval $t$ |

**FCAS Bidding Variables:**

| Symbol                    | Domain                            | Description                                                  |
| ------------------------- | --------------------------------- | ------------------------------------------------------------ |
| $p^{\text{AS}}_{i,q,f}$   | $[0,\ \overline{P}^{\text{MPC}}]$ | Enablement price for unit $i$, FCAS service $f$, band $q$ (USD/MW/h) |
| $q^{\text{AS}}_{i,t,q,f}$ | $\mathbb{Z}_+$                    | Quantity bid for unit $i$, FCAS service $f$, band $q$ at interval $t$ (MW) |

---

### 1.3 Intermediate Variables

| Symbol                     | Expression                                                   | Description                                                  |
| -------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| $Q^{\text{load}}_{i,t}$    | $\displaystyle\sum_{p \in \mathcal{P}} q^{\text{load}}_{i,t,p}$ | Total cleared load-up quantity of unit $i$ at interval $t$ (MW) |
| $Q^{\text{off}}_{i,t}$     | $\displaystyle\sum_{p \in \mathcal{P}} q^{\text{off}}_{i,t,p}$ | Total cleared load-down quantity of unit $i$ at interval $t$ (MW) |
| $Q^{E}_{i,t}$              | $Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}$               | Actual dispatched output of unit $i$ at interval $t$ (MW)    |
| $Q^{\text{AS}}_{i,t,f}$    | $\displaystyle\sum_{q \in \mathcal{Q}} q^{\text{AS}}_{i,t,q,f}$ | Total enabled FCAS quantity of unit $i$, service $f$, at interval $t$ (MW) |
| $z_{i,t,f}$                | $\{0,1\}$                                                    | Auxiliary binary: whether unit $i$ provides service $f$ at interval $t$ |
| $C^{\text{var,PWL}}_{i,t}$ | PWL approximation                                            | Variable cost PWL approximation for unit $i$ at interval $t$ (USD) |

---

### 1.4 Parameters

**Price Forecast Inputs:**

| Symbol                      | Unit     | Description                                             |
| --------------------------- | -------- | ------------------------------------------------------- |
| $\hat{P}^{E}_t$             | USD/MWh  | Regional reference price (RRP) forecast at interval $t$ |
| $\hat{P}^{\text{AS}}_{f,t}$ | USD/MW/h | FCAS service $f$ market price forecast at interval $t$  |

**Unit Physical Parameters:**

| Symbol                | Unit   | Description                 | Value                      |
| --------------------- | ------ | --------------------------- | -------------------------- |
| $\overline{Q}^{E}_i$  | MW     | Maximum generation capacity | BW01: 660; BW02/03/04: 685 |
| $\underline{Q}^{E}_i$ | MW     | Minimum loading level       | BW01: 200; BW02/03/04: 170 |
| $R^{\text{up}}_i$     | MW/min | Ramp-up rate                | 137 (all units)            |
| $R^{\text{dn}}_i$     | MW/min | Ramp-down rate              | 137 (all units)            |
| $LF_i$                | —      | Intra-regional loss factor  | 0.9762 (all units)         |

**Cost Parameters (Cubic Heat Rate Model):**

| Symbol              | Unit    | Description              | Value              |
| ------------------- | ------- | ------------------------ | ------------------ |
| $c^{\text{fuel}}_i$ | USD/GJ  | Fuel cost                | 3.50               |
| $a_i$               | GJ/MWh  | Heat rate constant term  | 11.8               |
| $b_i$               | GJ/MWh² | Heat rate linear term    | −0.0095            |
| $c_i$               | GJ/MWh³ | Heat rate quadratic term | $1.5\times10^{-5}$ |
| $c^{\text{VOC}}_i$  | USD/MWh | Variable operating cost  | 4.00               |

**Startup Cost Parameters:**

| Symbol              | Unit      | Description                                                  | Value                              |
| ------------------- | --------- | ------------------------------------------------------------ | ---------------------------------- |
| $C^{\text{hot}}_i$  | USD/MW    | Hot-start cost (offline < 8 h)                               | 298                                |
| $C^{\text{warm}}_i$ | USD/MW    | Warm-start cost (8 h ≤ offline < 48 h)                       | 379                                |
| $C^{\text{cold}}_i$ | USD/MW    | Cold-start cost (offline ≥ 48 h)                             | 549                                |
| $C^{\text{SU}}_i$   | USD       | Single startup cost $= C^{\text{hot}}_i \times \overline{Q}^{E}_i$ | BW01: 196,680; BW02/03/04: 204,130 |
| $MUT_i$             | intervals | Minimum up time                                              | 48 (= 4 h)                         |
| $MDT_i$             | intervals | Minimum down time                                            | 96 (= 8 h)                         |

**Market Rule Parameters:**

| Symbol                       | Unit    | Description                          |
| ---------------------------- | ------- | ------------------------------------ |
| $\overline{P}^{\text{MPC}}$  | USD/MWh | Market price cap (~16,600)           |
| $\underline{P}^{\text{MFP}}$ | USD/MWh | Market floor price (~−1,000)         |
| $\Delta t$                   | h       | Interval duration, $\Delta t = 1/12$ |
| $M$                          | —       | Big-M constant ($10^6$)              |
| $K$                          | —       | Number of PWL segments (default 12)  |

**FCAS Technical Parameters:**

| Symbol                    | Unit | Description                                             |
| ------------------------- | ---- | ------------------------------------------------------- |
| $\overline{R}_{i,f}$      | MW   | Maximum response capability of unit $i$ for service $f$ |
| $Q^{\text{en,max}}_{i,f}$ | MW   | Upper enablement limit for service $f$                  |
| $Q^{\text{en,min}}_{i,f}$ | MW   | Lower enablement limit for service $f$                  |
| $\tau_{i,f}$              | min  | Response time requirement of unit $i$ for service $f$   |

---

## 2. Constraints

### 2.1 Energy Bidding Structure Constraints

**(C1) Price Band Mutual Exclusivity:**

$$\delta^{\text{load}}_{i,p} + \delta^{\text{off}}_{i,p} \leq 1, \qquad \forall i \in \mathcal{I},\ p \in \mathcal{P}$$

**(C2) Shared 10-Band Limit (NEM Rule 3.8.6(a)(1)):**

$$\sum_{p \in \mathcal{P}} \delta^{\text{load}}_{i,p} + \sum_{p \in \mathcal{P}} \delta^{\text{off}}_{i,p} \leq 10, \qquad \forall i \in \mathcal{I}$$

**(C3a) Inactive Band Quantity Forced to Zero:**

$$q^{\text{load}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i,t,p$$

$$q^{\text{off}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \delta^{\text{off}}_{i,p}, \qquad \forall i,t,p$$

**(C3b) Uncleared Band Quantity Forced to Zero (new):**

$$q^{\text{load}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \alpha^{\text{load}}_{i,t,p}, \qquad \forall i,t,p$$

$$q^{\text{off}}_{i,t,p} \leq \overline{Q}^{E}_i \cdot \alpha^{\text{off}}_{i,t,p}, \qquad \forall i,t,p$$

**(C3c) Load-up Price Clearing Condition (new):**

Band $p$ is cleared only if its offer price does not exceed the forecast market price:

$$p^{\text{load}}_{i,p} \leq \hat{P}^{E}_t \cdot LF_i + M\left(1 - \alpha^{\text{load}}_{i,t,p}\right), \qquad \forall i,t,p$$

**(C3d) Load-down Price Clearing Condition (new):**

$$p^{\text{off}}_{i,p} \leq \hat{P}^{E}_t \cdot LF_i + M\left(1 - \alpha^{\text{off}}_{i,t,p}\right), \qquad \forall i,t,p$$

> **Economic interpretation:** C3c/C3d use Big-M constraints to simulate the price-taker clearing mechanism. If the offer price exceeds the forecast market price, $\alpha = 0$ forces the corresponding quantity to zero; if the offer price is at or below the market price, $\alpha = 1$ is permitted and the quantity can be cleared.

**(C4) Self-Dispatch Level and Unit Commitment:**

$$\underline{Q}^{E}_i \cdot u_{i,t} \leq Q^{\text{self}}_{i,t} \leq \overline{Q}^{E}_i \cdot u_{i,t}, \qquad \forall i,t$$

**(C5) Intermediate Variable Definitions:**

$$Q^{\text{load}}_{i,t} = \sum_{p \in \mathcal{P}} q^{\text{load}}_{i,t,p}, \quad Q^{\text{off}}_{i,t} = \sum_{p \in \mathcal{P}} q^{\text{off}}_{i,t,p}, \quad Q^{E}_{i,t} = Q^{\text{load}}_{i,t} + Q^{\text{off}}_{i,t}, \qquad \forall i,t$$

$$Q^{\text{AS}}_{i,t,f} = \sum_{q \in \mathcal{Q}} q^{\text{AS}}_{i,t,q,f}, \qquad \forall i,t,f$$

**(C5e) Uncleared FCAS Band Quantity Forced to Zero (new):**

$$q^{\text{AS}}_{i,t,q,f} \leq \overline{Q}^{E}_i \cdot \alpha^{\text{AS}}_{i,t,q,f}, \qquad \forall i,t,q,f$$

**(C5f) FCAS Price Clearing Condition (new):**

$$p^{\text{AS}}_{i,q,f} \leq \hat{P}^{\text{AS}}_{f,t} + M\left(1 - \alpha^{\text{AS}}_{i,t,q,f}\right), \qquad \forall i,t,q,f$$

**(C6) Dispatched Output Physical Bounds:**

$$\underline{Q}^{E}_i \cdot u_{i,t} \leq Q^{E}_{i,t} \leq \overline{Q}^{E}_i \cdot u_{i,t}, \qquad \forall i,t$$

**(C7) Load-up Quantity Upper Bound:**

$$Q^{\text{load}}_{i,t} \leq \overline{Q}^{E}_i - Q^{\text{self}}_{i,t}, \qquad \forall i,t$$

**(C8) Load-down Quantity Equals SDL (NEM Rule 3.8.6(a)(3)):**

$$\boxed{Q^{\text{off}}_{i,t} = Q^{\text{self}}_{i,t}}, \qquad \forall i,t$$

**(C11) Load-up Price Monotonicity:**

$$p^{\text{load}}_{i,p+1} \geq p^{\text{load}}_{i,p}, \qquad \forall i,\ p \in \{1,\dots,9\}$$

$$p^{\text{load}}_{i,p} \leq \overline{P}^{\text{MPC}} \cdot LF_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i,p$$

**(C12) Load-down Price Monotonicity and Range:**

$$p^{\text{off}}_{i,p+1} \geq p^{\text{off}}_{i,p}, \qquad \forall i,\ p \in \{1,\dots,9\}$$

$$\underline{P}^{\text{MFP}} \cdot LF_i \leq p^{\text{off}}_{i,p} \leq -10^{-6}, \qquad \forall i,p$$

**(C13) Load-up Price Floor (Marginal Cost Protection):**

Define marginal cost at minimum output:

$$c^{\text{MC}}_{i,\min} = \frac{c^{\text{fuel}}_i}{LF_i}\left[a_i + 2b_i \underline{Q}^{E}_i + 3c_i \left(\underline{Q}^{E}_i\right)^2\right] + c^{\text{VOC}}_i$$

Then:

$$p^{\text{load}}_{i,p} \geq c^{\text{MC}}_{i,\min} \cdot LF_i \cdot \delta^{\text{load}}_{i,p}, \qquad \forall i,p$$

---

### 2.2 Unit Physical Operation Constraints

**(C15) Ramp-up Constraint:**

$$Q^{E}_{i,t} - Q^{E}_{i,t-1} \leq R^{\text{up}}_i \cdot 5, \qquad \forall i,\ t \geq 2$$

**(C16) Ramp-down Constraint:**

$$Q^{E}_{i,t-1} - Q^{E}_{i,t} \leq R^{\text{dn}}_i \cdot 5, \qquad \forall i,\ t \geq 2$$

---

### 2.3 Unit Commitment Constraints

**(C26a) Startup/Shutdown Logic:**

$$v_{i,t} - w_{i,t} = u_{i,t} - u_{i,t-1}, \qquad \forall i,t \quad (u_{i,0} = 1)$$

**(C26b) Startup/Shutdown Mutual Exclusivity:**

$$v_{i,t} + w_{i,t} \leq 1, \qquad \forall i,t$$

**(C27) Minimum Up Time (MUT):**

$$\sum_{s=\max(1,\, t - MUT_i + 1)}^{t} v_{i,s} \leq u_{i,t}, \qquad \forall i,t$$

**(C28) Minimum Down Time (MDT):**

$$\sum_{s=\max(1,\, t - MDT_i + 1)}^{t} w_{i,s} \leq 1 - u_{i,t}, \qquad \forall i,t$$

---

### 2.4 FCAS Technical Feasibility Constraints

**(C19) FCAS Enablement Price Monotonicity:**

$$p^{\text{AS}}_{i,q+1,f} \geq p^{\text{AS}}_{i,q,f}, \qquad \forall i,\ q \in \{1,\dots,9\},\ f \in \mathcal{F}$$

**(C21) FCAS Response Capability Upper Bound:**

$$Q^{\text{AS}}_{i,t,f} \leq \overline{R}_{i,f} \cdot u_{i,t}, \qquad \forall i,t,f$$

**(C22) FCAS Enablement Limit Constraints (Big-M Linearisation):**

$$Q^{E}_{i,t} \geq Q^{\text{en,min}}_{i,f} - M(1 - z_{i,t,f}), \qquad \forall i,t,f$$

$$Q^{E}_{i,t} \leq Q^{\text{en,max}}_{i,f} + M(1 - z_{i,t,f}), \qquad \forall i,t,f$$

$$Q^{\text{AS}}_{i,t,f} \leq M \cdot z_{i,t,f}, \qquad \forall i,t,f$$

**(C23) Response-Time-Implied Ramp Capability Constraints:**

$$Q^{\text{AS}}_{i,t,f} \leq R^{\text{up}}_i \cdot \tau_{i,f}, \qquad \forall i,t,\ f \in \mathcal{F}^{\text{raise}}$$

$$Q^{\text{AS}}_{i,t,f} \leq R^{\text{dn}}_i \cdot \tau_{i,f}, \qquad \forall i,t,\ f \in \mathcal{F}^{\text{lower}}$$

---

### 2.5 Co-optimisation Capacity Sharing Constraints

**(C24) Raise FCAS Headroom Constraint:**

$$\boxed{Q^{E}_{i,t} + \sum_{f \in \mathcal{F}^{\text{raise}}} Q^{\text{AS}}_{i,t,f} \leq \overline{Q}^{E}_i \cdot u_{i,t}}, \qquad \forall i,t$$

**(C25) Lower FCAS Footroom Constraint:**

$$\boxed{Q^{E}_{i,t} - \sum_{f \in \mathcal{F}^{\text{lower}}} Q^{\text{AS}}_{i,t,f} \geq \underline{Q}^{E}_i \cdot u_{i,t}}, \qquad \forall i,t$$

---

## 3. Objective Function

### 3.1 Complete Objective Function (PWL Variable Cost, Multi-Unit)

$$\boxed{\begin{aligned}
\max \quad \Pi = \sum_{i \in \mathcal{I}} \Bigg[
&\underbrace{\Delta t \sum_{t \in \mathcal{T}} \hat{P}^{E}_t \cdot LF_i \cdot Q^{E}_{i,t}}_{\text{① Spot Market Revenue}} \\
+\ &\underbrace{\Delta t \sum_{t \in \mathcal{T}} \sum_{f \in \mathcal{F}} \hat{P}^{\text{AS}}_{f,t} \cdot Q^{\text{AS}}_{i,t,f}}_{\text{② FCAS Revenue}} \\
-\ &\underbrace{\sum_{t \in \mathcal{T}} C^{\text{var,PWL}}_{i,t}}_{\text{③ Variable Cost (PWL)}} \\
-\ &\underbrace{\sum_{t \in \mathcal{T}} C^{\text{SU}}_i \cdot v_{i,t}}_{\text{④ Startup Cost}}
\Bigg]
\end{aligned}}$$

---

### 3.2 PWL Variable Cost Approximation (key improvement)

The original formulation in strategy_0422.md evaluates variable cost directly via a cubic polynomial, making the objective non-convex. The improved formulation replaces this with a piecewise-linear (PWL) approximation, preserving the MILP structure.

Define $K+1$ uniformly spaced breakpoints over $[0, \overline{Q}^{E}_i]$:

$$x^k_i = \frac{k}{K} \cdot \overline{Q}^{E}_i, \qquad k = 0, 1, \dots, K$$

with corresponding exact cost values:

$$y^k_i = \Delta t \left[\frac{c^{\text{fuel}}_i}{LF_i}\left(a_i x^k_i + b_i (x^k_i)^2 + c_i (x^k_i)^3\right) + c^{\text{VOC}}_i \cdot x^k_i\right]$$

The PWL constraint is then:

$$C^{\text{var,PWL}}_{i,t} = \text{PWL}\!\left(Q^{E}_{i,t};\ \{x^k_i,\ y^k_i\}_{k=0}^{K}\right), \qquad \forall i,t$$

implemented via Gurobi's `addGenConstrPWL`. Approximation error decreases as $K$ increases (default $K = 12$).

---

### 3.3 Economic Interpretation

| Term            | Expression                                                   | Economic Meaning                                             |
| --------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| ① Spot revenue  | $\Delta t \sum_{i,t} \hat{P}^{E}_t \cdot LF_i \cdot Q^{E}_{i,t}$ | Revenue from selling energy at connection-point spot prices across all four units |
| ② FCAS revenue  | $\Delta t \sum_{i,t,f} \hat{P}^{\text{AS}}_{f,t} \cdot Q^{\text{AS}}_{i,t,f}$ | Enablement fee revenue for reserving FCAS capacity (capacity payment) |
| ③ Variable cost | $\sum_{i,t} C^{\text{var,PWL}}_{i,t}$                        | True generation cost accounting for part-load efficiency losses, approximated via PWL |
| ④ Startup cost  | $\sum_{i,t} C^{\text{SU}}_i \cdot v_{i,t}$                   | Fuel, equipment wear, and labour costs incurred at each unit startup |

---

### 3.4 Marginal Cost Function (Reference)

$$c^{\text{MC}}_i(Q) = \frac{c^{\text{fuel}}_i}{LF_i}\left[a_i + 2b_iQ + 3c_iQ^2\right] + c^{\text{VOC}}_i$$

Used to compute the load-up price floor $c^{\text{MC}}_{i,\min}$ evaluated at $Q = \underline{Q}^{E}_i$.


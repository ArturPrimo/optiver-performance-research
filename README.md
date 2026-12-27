# optiver-performance-research

## Research directions of explorations

### performance Research
#### 1. Opportunity identification (waiting for quote entirely?)
#### 2. Latency (how early to begin transmitting)
#### 3. trade selection (which ones are useful)
#### 4. edge threshold 
#### 5. symbol treatment (modifying strats for different tickers)
#### 6. Quantity (almost always request full quote?)

### quant research
#### 1. 
#### 2. filling up of order modelling
#### 3. EV and opp selection


# QuantFocus — Mathematical Framework

## 1. Buy and Sell Edge

### Buy Edge per Contract

$$
e_{\text{buy}} = V - P_{\text{ask}}
$$

### Sell Edge per Contract

$$
e_{\text{sell}} = P_{\text{bid}} - V
$$

### Total Buy Edge

$$
E_{\text{buy}} = (V - P_{\text{ask}})Q_{\text{ask}}
$$

### Total Sell Edge

$$
E_{\text{sell}} = (P_{\text{bid}} - V)Q_{\text{bid}}
$$

### Best Available Gross Edge

$$
E_{\text{best}} = \max(E_{\text{buy}}, E_{\text{sell}})
$$

## 2. Market Microstructure

### Bid-Ask Spread

$$
S = P_{\text{ask}} - P_{\text{bid}}
$$

### Midprice

$$
M = \frac{P_{\text{bid}} + P_{\text{ask}}}{2}
$$

### Relative Spread

$$
S_{\text{rel}} = \frac{S}{M}
$$

### Mispricing

$$
D = V - M
$$

### Relative Mispricing

$$
D_{\text{rel}} = \frac{V-M}{V}
$$

### Maximum Available Unit Edge

$$
e_{\max} = |V-M| - \frac{S}{2}
$$

### Liquidity Imbalance

$$
I = \frac{Q_{\text{bid}}-Q_{\text{ask}}}
{Q_{\text{bid}}+Q_{\text{ask}}}
$$

### Quote Interarrival Time

$$
\Delta t_i = t_i-t_{i-1}
$$

## 3. Profitability and Expected Value

### Potential Net PnL (Full Execution)

$$
\text{PnL}_{\text{potential}} = E_{\text{best}} - 25
$$

### Empirical Fill Probability

Assuming one trade per filled order:

$$
\hat{p}_{\text{fill}} =
\frac{\text{Successful Trades}}{\text{Submitted Orders}}
$$

### Expected Value

Assuming full execution or no execution, with fixed edge:

$$
EV = p_{\text{fill}} E_{\text{best}} - 25
$$

### Break-Even Fill Probability

For positive gross edge:

$$
p_{\text{break-even}} = \frac{25}{E_{\text{best}}}
$$

### Conditional Fill Probability

$$
p_{\text{fill}} = P(\text{Fill} \mid X,L)
$$

Where $X$ represents market characteristics and $L$
represents execution latency.

### Generalized Expected Value

$$
EV(X,L) =
P(\text{Fill}\mid X,L)
\mathbb{E}[E_{\text{realized}}\mid\text{Fill},X,L]
-25
$$

## 4. Opportunity Selection

### Baseline Strategy

$$
\text{Trade if } E_{\text{best}} > 25
$$

### Threshold-Based Strategy

$$
\text{Trade if } E_{\text{best}} > \tau
$$

### Optimal Edge Threshold

$$
\tau^* = \arg\max_{\tau \in T}
\text{PnL}_{\text{net}}(\tau)
$$

Where $T$ is the set of tested thresholds.

### Expected Value-Based Strategy

$$
\text{Trade if } EV(X,L) > 0
$$

## 5. Variable Definitions

| Variable | Definition |
|---|---|
| $V$ | Theoretical fair value (theo) |
| $P_{\text{bid}}$ | Bid price |
| $P_{\text{ask}}$ | Ask price |
| $Q_{\text{bid}}$ | Bid quantity |
| $Q_{\text{ask}}$ | Ask quantity |
| $e$ | Edge per contract |
| $E$ | Total gross edge |
| $S$ | Bid-ask spread |
| $M$ | Midprice |
| $D$ | Mispricing |
| $I$ | Liquidity imbalance |
| $t_i$ | Completion clock of quote $i$ |
| $p_{\text{fill}}$ | Probability of successful execution |
| $\tau$ | Minimum gross edge threshold |
| $L$ | Execution latency |
| $X$ | Market characteristics |
| $EV$ | Expected net profit per attempted order |
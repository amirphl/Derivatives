# 2. When should a put be exercised?

## The choice to wait

A put gives the right to sell for $K$. With $K=100$ and stock price $S=80$, immediate exercise produces 20. If waiting gives a discounted expected value of 19, exercise wins. If it gives 21, the right to wait is valuable. An American holder can make this choice throughout the contract. In a discrete tree take the larger of immediate payoff and discounted continuation at every node.

## Why a second derivative appears

Assume a dividend-free stock with constant annual volatility $\sigma$ and rate $r$. Under the pricing probability its stochastic differential equation is

$$dS=rS\,dt+\sigma S\,dW.$$

Brownian motion $W$ has independent normal increments with mean zero and variance equal to elapsed time. Over a short interval $h$, the random term is of order $\sqrt h$. Its square therefore contributes at order $h$, just like the drift. For a smooth continuation value $V(t,S)$, a Taylor expansion keeps the time term, the price term and the squared price term. Itô's formula makes this precise:

$$dV=(V_t+rSV_S+\tfrac12\sigma^2S^2V_{SS})\,dt+\sigma SV_S\,dW.$$

Subscripts mean partial derivatives. $V_S$ measures sensitivity to price and $V_{SS}$ measures how quickly that sensitivity changes. In the waiting region the discounted value has zero conditional drift. Multiplication by $e^{-rt}$ contributes $-rV$, giving

$$V_t+LV=0,\qquad LV=\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV.$$

Write $\tau=T-t$ for remaining years and $g(S)=(K-S)^+$. The holder can exercise immediately, so $V\ge g$. Waiting cannot improve on an optimal decision, giving $V_\tau-LV\ge0$. At each point at least one inequality is tight:

$$\min(V-g,V_\tau-LV)=0.$$

At expiry $V=g$. For $r>0$ the American value at zero is $K$ because receiving $K$ now is best. A European holder receives it only at expiry, worth $Ke^{-r\tau}$. At a sufficiently high stock price approximate both puts by zero.

\newpage

## From a decision today to a differential inequality

The **continuation value** is what the right to make future decisions is worth if we commit to waiting for one time step. Let $h$ denote a small interval in years. Suppose the put can next be exercised at $t+h$. With $E_t$ denoting a pricing expectation conditional on today's information,

$$C_h=e^{-rh}E_t[V(t+h,S_{t+h})],\qquad V(t,S)=\max\{g(S),C_h\}.$$

This recursion is exact for exercise on the chosen dates. To see the sign of the continuous inequality, expand the expected future value using Itô's formula and use $e^{-rh}\approx1-rh$. In a smooth region,

$$C_h-V\approx h(V_t+LV)=h(LV-V_\tau).$$

The best available decision is worth at least $C_h$. Therefore $C_h-V\le0$, explaining the sign of $V_\tau-LV$. In the waiting region this difference vanishes. In the exercise region $V=g$. The curve separating the two is called a **free boundary** because its location must be found along with the solution.

### What is the economic cost of waiting?

Deep in the exercise region $V=K-S$. Here $V_S=-1$, $V_{SS}=0$ and $V_\tau=0$. Substitute directly:

$$LV=rS(-1)-r(K-S)=-rK,\qquad V_\tau-LV=rK.$$

At 5% with strike 100 this is 5 currency units per year. For a short interval spent well inside this region, the first-order cost of waiting one trading day is about $5/252=0.020$. Near the boundary curvature matters and this local estimate can fail.

### What does one matrix row mean?

For an interior grid point put $a_i=(\sigma^2i^2-ri)/2$ and $c_i=(\sigma^2i^2+ri)/2$. The centered differences on the next page give the continuation row

$$-ha_i v_{i-1}+[1+h(\sigma^2i^2+r)]v_i-hc_i v_{i+1}=b_i.$$

At $i=10$, $h=0.01$, $r=0.05$ and $\sigma=0.2$, its coefficients are $-0.0175$, $1.0405$ and $-0.0225$. Their sum is $1.0005=1+rh$. This is a quick check because a constant value has zero slope and curvature. The solver stores these three diagonals and replaces exercise rows by the known payoff.


\newpage

## How to find an unknown boundary

Use stock spacing $s$ and time step $h$. At node $i$, approximate $V_S$ by $(V_{i+1}-V_{i-1})/(2s)$ and $V_{SS}$ by $(V_{i+1}-2V_i+V_{i-1})/s^2$. Substitute $S_i=is$. An implicit step evaluates the derivatives at the new time level, giving a system $Av=b$ with $A=I-hL$ and $b$ the previous values adjusted for the two boundaries. Only neighboring prices interact.

Start by solving for continuation everywhere. Compare the exercise gap $v-g$ with the continuation residual $Av-b$. Wherever exercise is more binding and the payoff positive, replace that row by $v_i=g_i$. Solve again until the chosen rows stabilize. This projects the selected nodes onto the payoff. The last positive exercise node estimates the boundary to grid precision.

With spot and strike 100, one year, rate 5% and volatility 20%, use equal numbers of time and stock intervals on $[0,200]$.

Intervals      American put       Boundary at one year
---------      ------------       --------------------
100            @price100@         @edge100@
200            @price200@         @edge200@
400            @price400@         @edge400@
800            @price800@         @edge800@

![](results/exercise.png){width=80%}

**Checks.** A 3,000-step American tree gives @tree@. With the exercise choice disabled the fine grid gives @euro@ against @benchmark@ from put-call parity, $P=C-S+Ke^{-rT}$. This follows by subtracting the two payoffs at expiry. Extending the upper endpoint to 300 at fixed spacing gives @wider@ for the American put.

**Boundary resolution.** The staircase reflects discrete stock levels. Near the boundary, exercise and waiting have nearly equal values. Refining the grid from 400 to 800 intervals changes the put price by roughly 0.0023 while moving the estimated one-year exercise threshold by 0.25.

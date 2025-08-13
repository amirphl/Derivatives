---
title: How Much Information Does an Option Price Require?
subtitle: Five computational studies in mathematical finance
geometry: margin=0.85in
fontsize: 11pt
colorlinks: true
header-includes:
  - \usepackage{microtype}
  - \usepackage{xcolor}
  - \definecolor{ink}{HTML}{153D52}
  - \usepackage{sectsty}
  - \allsectionsfont{\color{ink}}
---

## Abstract

One share and a bank account suffice to reproduce a call in a two-state
market. But even knowing two complete price distributions can leave a
forward-start option with a range of possible values. The difference is
what the observations determine about future paths. Three intervening
experiments examine how early exercise, sampling error and historical
variance forecasts affect the interpretation of a computed price.

## Reading guide

1. **Replication.** Derive a price from a pair of cash flows and check its continuous limit.
2. **Optimal stopping.** Compute the stock levels where exercising a put becomes worthwhile.
3. **Monte Carlo.** Use a known expectation to remove simulation noise.
4. **Econometrics.** Test forecasts on unseen returns and trace their effect on a call.
5. **Optimal transport.** Prove sharp bounds by hand and reproduce them numerically.

The chapters assume elementary probability, calculus and linear algebra.
Prices are in currency units per share. Annual rates are continuously
compounded. A model benchmark measures numerical accuracy within its
assumptions. Only the fourth study uses historical observations.

## Selected reading

- Cox, Ross and Rubinstein (1979). *Option Pricing: A Simplified Approach*.
- Black and Scholes (1973). *The Pricing of Options and Corporate Liabilities*.
- Brennan and Schwartz (1977). *The Valuation of American Put Options*.
- Kemna and Vorst (1990). *A Pricing Method for Options Based on Average Asset Values*.
- Bollerslev (1986). *Generalized Autoregressive Conditional Heteroskedasticity*.
- Beiglböck, Henry-Labordère and Penkner (2013). *Model-Independent Bounds for Option Prices: A Mass Transport Approach*.

\newpage

# Before the equations

## What changes hands?

A **derivative** is a contract whose cash flows depend on something else, its **underlying**. Here that underlying is a stock or index. Its price now is the **spot** $S_0$. The **strike** $K$ is the price specified by the contract, and **expiry** $T$ is the last time the right can be used. The buyer pays a **premium** now. The seller receives that premium and must honor the buyer's decision.

Consider a call with strike 100 and premium 6. Ignore interest for a moment. A call lets the holder buy, while a put lets the holder sell. At expiry their cash values are $(S_T-K)^+$ and $(K-S_T)^+$, where $x^+$ means keep the positive part of $x$ and replace a negative value by zero.

| Final stock | Call payoff | Put payoff | Call buyer's profit |
|---:|---:|---:|---:|
| 85 | 0 | 15 | $-6$ |
| 100 | 0 | 0 | $-6$ |
| 103 | 3 | 0 | $-3$ |
| 115 | 15 | 0 | 9 |

At 103 the rational choice is to exercise. The premium has already been paid. Receiving 3 reduces the loss from 6 to 3. This explains why the exercise threshold of 100 differs from the break-even price of 106. A **European** contract permits exercise at expiry, an **American** contract also permits it earlier, and an **Asian** payoff uses an average of observations.

## How can we compare money at different dates?

At a constant continuously compounded rate $r$, a deposit $B$ grows to $Be^{rT}$ in $T$ years. This growth factor comes from splitting each year into $m$ compounding periods and taking the limit of $(1+r/m)^{mT}$. Solve $Be^{rT}=F$ for the amount needed today to fund a future payment $F$:

$$B=Fe^{-rT}.$$

At 5% a guaranteed 100 in one year costs about 95.12 today. At that rate the call buyer's one-year break-even stock price becomes $100+6e^{0.05}\approx106.31$. This comparison includes the interest the buyer could have earned on the premium.

**At the strike.** If the share ends exactly at the strike, the payoff is zero. The buyer loses the entire premium of 6 in today's money.

\newpage

# Reading a pricing equation

## Which probability are we using?

Suppose a future payment $X$ is either 20 or zero. If the probability of 20 is $p$, its **expectation** is the weighted average $20p+0(1-p)$. At $p=0.7$ this equals 14, even though no individual outcome pays 14. We can ask two different questions about the weights.

- Under the **physical law** $\mathbb P$, how often do we expect an outcome in the world we observe? Chapter 4 estimates variability from historical returns.
- Under a **pricing law** $\mathbb Q$, which weights make discounted traded prices consistent with today's prices? Chapter 1 derives the weights from a replicating trade. Chapter 5 finds several possible joint pricing laws.

For a payment at a fixed date $T$ and constant rate $r$, a price consistent with a given pricing law is

$$V_t=e^{-r(T-t)}E_{\mathbb Q}[X\mid\mathcal F_t].$$

Read this from the inside out. $X$ describes what the contract pays. $\mathcal F_t$ represents what is known by time $t$. The vertical bar means to average over the possibilities still open given that information. The factor outside brings the average back to time $t$. At expiry the payment is known and the discount factor equals one, so $V_T=X$.

## How uncertain is an average?

**Variance** averages squared distances from the mean. **Standard deviation** takes the square root to recover the original units. For equally likely payments 0 and 20 the mean is 10, the variance is $(100+100)/2=100$ squared currency units and the standard deviation is 10.

If $n$ draws are independent, their variances add. Dividing their sum by $n$ divides the variance by $n^2$. Consequently the **standard error**, the standard deviation of the sample average, is $10/\sqrt n$ in this example. With 100 draws it is 1. The uncertainty of a single payment is still 10.

**How to read the figures.** Ask what would happen if computation were free. Finer grids can reduce approximation error in Chapters 1 and 2. More draws reduce sampling error in Chapter 3. Neither operation supplies tomorrow's returns in Chapter 4 or the missing relationship between two prices in Chapter 5.



\clearpage

# 1. Why does replication determine a price?

## A trade you can check by hand

A European call gives its owner the right to buy one share at a fixed strike $K$ on a fixed date $T$. Write $z^+=\max(z,0)$. The owner can walk away, so the final cash value is $(S_T-K)^+$, where $S_T$ denotes the share price at expiry.

Take a share worth 100, a strike of 100 and zero interest. Tomorrow the share will be worth either 120 or 80. A portfolio with half a share and a debt of 40 costs 10. Its two possible values are $60-40=20$ and $40-40=0$. These match the call exactly. If the call cost 11, selling it and buying the portfolio would leave 1 today and zero net obligations tomorrow. The reverse trade works below 10. This argument assumes frictionless trading, borrowing and short selling.

## From two equations to a tree

Let $S$ be today's price, $u,d$ the up and down multipliers, and $R=e^{r\Delta t}$ the growth of a bank deposit over $\Delta t$ years at continuous annual rate $r$. To replicate future values $U,D$, hold $\Delta$ shares and deposit $B$ today. Subtract the second equation from the first to eliminate $B$:

$$
\Delta Su+BR=U,\quad \Delta Sd+BR=D,\qquad
\Delta=\frac{U-D}{S(u-d)}.
$$

Substitution into today's cost gives

$$
V=\Delta S+B=\frac{qU+(1-q)D}{R},\qquad q=\frac{R-d}{u-d}.
$$

When $d<R<u$, both weights are positive. Their weighted stock growth is $qu+(1-q)d=R$. We call this the **risk-neutral** probability because it prices the stock like a bank deposit in expectation. Two investors can use different forecasts of an up move and still agree on replication cost.

Divide a year into $N$ pieces. Set $\Delta t=1/N$, $u=e^{\sigma\sqrt{\Delta t}}$ and $d=1/u$, with annual volatility $\sigma$. A rise followed by a fall returns to the same price as a fall followed by a rise. After $j$ rises the final price is $S u^{2j-N}$. Evaluate all final payoffs, then replace each adjacent pair by its discounted weighted average until one number remains.

\newpage

## Work through a second time step

Keep the initial stock and strike at 100. For this hand calculation use $u=1.2$, $d=0.8$ and zero interest in each of two periods. The pricing weight is $(1-0.8)/(1.2-0.8)=1/2$. These convenient multipliers differ from those in the convergence experiment.

| Path | Final stock | Call payoff | Pricing probability |
|:---|---:|---:|---:|
| Up, up | 144 | 44 | 1/4 |
| Up, down | 96 | 0 | 1/4 |
| Down, up | 96 | 0 | 1/4 |
| Down, down | 64 | 0 | 1/4 |

At the first up node the option is worth $(44+0)/2=22$. At the down node it is worth zero. One more backward step gives 11. As a check, the direct average over all paths is $44/4=11$. There are three distinct prices but four paths. Assigning equal weights to the three final prices would overprice the option.

### What changes in the hedge?

The **hedge ratio** $\Delta$ is the number of shares needed per option. Initially it is $(22-0)/(120-80)=0.55$. Buy 0.55 shares for 55 and borrow 44. If the stock rises, this portfolio is worth $0.55(120)-44=22$. Now the two possible final stock prices are 144 and 96. The new ratio is $44/(144-96)=11/12$. The new shares cost 110 in total, financed by the existing wealth of 22 and debt of 88. At expiry the portfolio gives either $132-88=44$ or $88-88=0$. Rebalancing requires no outside cash. This is a **self-financing strategy**.

### Why use a square root of time?

For the numerical tree a one-step log return is either $+\sigma\sqrt{\Delta t}$ or $-\sigma\sqrt{\Delta t}$. Its variance is $4q(1-q)\sigma^2\Delta t$. As the steps shorten, $q$ approaches one half. Adding $N=T/\Delta t$ independent increments then gives limiting variance $\sigma^2T$. Scaling each move by $\Delta t$ instead would drive total variance to zero.

**Code connection.** In the tree module, the two overlapping slices passed to `step` supply neighboring down and up values. Each call shortens the array by one. The two middle paths above explain why the same node is used twice.


\newpage

## An independent limit

For the continuous model take a standard normal random variable $Z$, with mean zero and variance one. Under the pricing law, a stock paying no dividends ends at

$$S_T=S\exp((r-\sigma^2/2)T+\sigma\sqrt{T}Z).$$

The subtraction compensates for exponentiating a normal variable. Since $E[e^{aZ}]=e^{a^2/2}$, the expected final price is $Se^{rT}$. Define $\Phi$ as the standard normal cumulative probability and put

$$d_1=\frac{\log(S/K)+(r+\sigma^2/2)T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T.$$

Exercise occurs when $Z>-d_2$, with probability $\Phi(d_2)$. Split the payoff on that event into a share received and $K$ paid. Multiplying the normal density $\phi(z)$ by $e^{az-a^2/2}$ gives $\phi(z-a)$ by completing the square. With $a=\sigma\sqrt T$, this shifts the share integral's threshold to $-d_1$. Discount both parts to obtain the Black--Scholes call

$$C=S\Phi(d_1)-Ke^{-rT}\Phi(d_2).$$

Use $S=K=100$, $T=1$, $r=0.05$, $\sigma=0.20$. The exact model value is **10.450584**. At 299 and 300 steps the signed errors are 0.005864 and -0.006663.

![](results/tree.png){width=85%}

**Convergence.** At even depths one node lands exactly on the strike, where the payoff changes slope. At odd depths the strike lies between nodes. The two sequences approach the limit from opposite sides in this experiment. Moving from 299 to 300 steps increases the absolute error despite the shorter time step.


\clearpage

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
100            6.065722         80.000000
200            6.080604         81.000000
400            6.086094         81.000000
800            6.088367         80.750000

![](results/exercise.png){width=80%}

**Checks.** A 3,000-step American tree gives 6.090117. With the exercise choice disabled the fine grid gives 5.572209 against 5.573526 from put-call parity, $P=C-S+Ke^{-rT}$. This follows by subtracting the two payoffs at expiry. Extending the upper endpoint to 300 at fixed spacing gives 6.088367 for the American put.

**Boundary resolution.** The staircase reflects discrete stock levels. Near the boundary, exercise and waiting have nearly equal values. Refining the grid from 400 to 800 intervals changes the put price by roughly 0.0023 while moving the estimated one-year exercise threshold by 0.25.


\clearpage

# 3. Can a second option reduce simulation error?

## A payoff with memory

An arithmetic Asian call pays the excess of the average observed price over a strike, floored at zero. With prices 90, 100 and 125 and strike 100, the average is 105. The payoff is 5, while a call using only the final observation pays 25. Two paths ending at the same price can therefore produce different cash flows.

Use spot and strike 100, annual rate $r=0.05$, volatility $\sigma=0.20$, expiry $T=1$ year and $m=12$ equally spaced observations beginning after one month. Assume zero dividends. With $\delta=T/m$ and independent standard normal draws $Z_j$, simulate

$$S_j=S_{j-1}\exp((r-\sigma^2/2)\delta+\sigma\sqrt\delta Z_j).$$

This update samples the exact stock distribution at the contract dates. Set $A=\sum_j S_j/m$ and $G=(\prod_j S_j)^{1/m}$. On each path calculate discounted cash flows $X=e^{-rT}(A-K)^+$ and $Y=e^{-rT}(G-K)^+$. The arithmetic-geometric mean inequality guarantees $X\ge Y$.

## An expectation we can compute

Taking logarithms turns the product into a sum. The first shock affects all $m$ prices, the second affects $m-1$, and the last affects only one. Hence

$$\log G=\log S_0+(r-\sigma^2/2)\delta\frac{m+1}{2}
+\frac{\sigma\sqrt\delta}{m}\sum_{j=1}^m(m-j+1)Z_j.$$

This is normal. Its mean $a$ is the first two terms. Independence lets us add the squared shock weights, giving variance $v=\sigma^2 T(m+1)(2m+1)/(6m^2)$. Integrate the normal density above $\log K$. Completing the square in the term multiplied by $G$ shifts its standardized threshold by $\sqrt v$. With $z=(a-\log K)/\sqrt v$ and standard normal cumulative probability $\Phi$,

$$E[Y]=e^{-rT}\left[e^{a+v/2}\Phi(z+\sqrt v)-K\Phi(z)\right].$$

This gives **5.940200**. For a single observation the formula reduces to an ordinary European call, an independent check.

\newpage

## A two-date calculation you can reproduce

For observations at six months and one year, let $Z_1,Z_2$ be independent standard normal shocks. Write $d=(r-\sigma^2/2)/2$ and $s=\sigma/\sqrt2$. Then

$$\log S_1=\log S_0+d+sZ_1,\qquad
\log S_2=\log S_0+2d+s(Z_1+Z_2).$$

Each observation contains the first shock. Averaging the two log prices gives

$$\log G=\log S_0+\tfrac32 d+sZ_1+\tfrac12sZ_2.$$

The variance is $s^2(1+1/4)=5\sigma^2/8$, equal to 0.025 at 20% volatility. Treating the two log prices as independent would give $(s^2+2s^2)/4=0.015$ because averaging divides the variance of the sum by four. The missing 0.010 comes from the shared first shock. Log returns over disjoint periods are independent in this model.

### Why is the geometric average a useful companion?

For a path with observations 81 and 121, the arithmetic average is 101 and the geometric average is $\sqrt{81\cdot121}=99$. At strike 100 their undiscounted call payoffs are 1 and 0. For a flat path both averages coincide. On many typical paths they are close, but the gap can grow when the observations are far apart.

A **control variate** is a random quantity with a known mean that helps explain fluctuations in the quantity we want. Suppose a small simulation gives $\bar X=6.40$, $\bar Y=6.18$ and a separate pilot gives $b=1.02$ for the correction coefficient. Using the twelve-date benchmark rounded to 5.94, the corrected estimate is

$$6.40-1.02(6.18-5.94)=6.1552.$$

These illustrative numbers show the direction of the adjustment. If $\bar Y$ falls below its known mean, the correction increases the estimate.

### Why simulate both contracts together?

**Covariance** measures whether deviations from two means tend to have the same sign. The same stock paths let both payoffs respond to the same shocks. If the geometric payoff used an independent set of paths, the covariance would be zero. The variance formula on the next page would then be minimized at a correction coefficient of zero. Independence is useful between the pilot and final runs, while sharing paths within each pair is essential.


\newpage

## Subtract the part of the noise we can predict

A bar denotes the average across $n$ paths. Use $\bar X-b(\bar Y-E[Y])$. The correction has expectation zero for a fixed coefficient $b$. The variance of one corrected observation is

$$\operatorname{Var}(X)-2b\operatorname{Cov}(X,Y)+b^2\operatorname{Var}(Y).$$

Differentiating in $b$ gives the minimum at $b=\operatorname{Cov}(X,Y)/\operatorname{Var}(Y)$. Estimate this ratio on 512 independent pilot paths per corrected run. Conditional on the pilot the coefficient is fixed, preserving the expectation. Both options usually move together, so subtracting their shared fluctuation can remove much of the noise.

Use 160 independent batches of 25,000 corrected paths for a reference of **6.156286** with estimated standard error **0.000129**. For each method and sample size, repeat 100 times. Plot the square root of the mean squared difference from the reference against elapsed time, including pilot work. The sample sizes are 500, 2,000, 8,000 and 32,000. Timings depend on hardware.

![](results/asian.png){width=88%}

At 32,000 paths the standard deviations across runs were 0.045419 (plain) and 0.001380 (corrected). Approximate 95% intervals use the estimate plus or minus $1.96s/\sqrt n$, where $s$ is the sample standard deviation of the corresponding path values. They covered the reference in 95 and 94 of 100 trials respectively. The reference itself has sampling error, and 100 repetitions give only a rough coverage check.

**Computational cost.** Halving ordinary Monte Carlo error typically requires four times as many draws because standard error scales as $1/\sqrt n$. The control reduces the variance per draw. At 32,000 paths the standard deviation across runs falls by a factor of about 33, with the pilot included in the timing.


\clearpage

# 4. How much does a volatility forecast matter?

## From daily returns to conditional variance

Use the adjusted close field of the [arch S&P 500 sample](https://github.com/bashtage/arch/tree/main/arch/data/sp500), 5,031 trading days from January 1999 through December 2018. The index's adjusted and closing levels coincide in this file. Use the supplied levels without further dividend adjustments. Define daily returns in percentage points as $R_t=100\log(P_t/P_{t-1})$. A move from 100 to 101 gives about 0.995. Squaring removes direction, so a large loss and an equally large gain both signal high variability.

Write $R_t=\mu+\epsilon_t$, where $\mu$ is a constant mean. Let $h_t$ denote the variance anticipated just before day $t$. The GARCH(1,1) update is

$$h_{t+1}=\omega+\alpha\epsilon_t^2+\beta h_t.$$

For example, with $(\omega,\alpha,\beta)=(0.05,0.10,0.85)$, previous variance 1 and surprise $-3$, tomorrow's variance becomes $0.05+0.9+0.85=1.8$. Its standard deviation is $\sqrt{1.8}=1.34$ percentage points. A large surprise lifts the next forecast even when the previous forecast was modest.

## Fit without looking ahead

At each forecast origin, fit all four parameters using the preceding 1,000 returns. Start variance at their sample second central moment. Under a conditional normal model a day's density is proportional to $h_t^{-1/2}\exp(-\epsilon_t^2/(2h_t))$. Taking negative logarithms and dropping constants gives the objective

$$\frac{1}{2n}\sum_{t=1}^n\left(\log h_t+\frac{(R_t-\mu)^2}{h_t}\right).$$

The first term penalizes inflated variance, the second penalizes surprises relative to predicted variance. Use constrained numerical minimization with $\omega\ge10^{-7}$, $\alpha,\beta\ge0$ and $\rho=\alpha+\beta\le0.9999$. The last condition ensures decay toward a finite long-run variance $h_*=\omega/(1-\rho)$.

Since the expected squared future surprise equals its conditional variance, the next forecast obeys $f_{j+1}=\omega+\rho f_j$. Subtract $h_*$ on both sides to get $f_j-h_*=\rho^{j-1}(h_{t+1}-h_*)$. Sum the geometric series:

$$H_t=21h_*+(h_{t+1}-h_*)\frac{1-\rho^{21}}{1-\rho}.$$

\newpage

## Interpreting a fitted model

**GARCH** stands for generalized autoregressive conditional heteroskedasticity. The long name describes a simple feature of returns. Their spread can change over time, and today's information helps predict tomorrow's spread. The pair $(1,1)$ means the update uses one lagged squared surprise and one lagged variance. The expected return can remain constant throughout a turbulent month.

**Why logarithms?** Log returns add across dates because consecutive price ratios cancel when multiplied. A rise from 100 to 110 followed by a fall back to 100 has log return $\log(1.1)+\log(1/1.1)=0$. Ordinary percentage changes of 10% and about $-9.09\%$ do not sum to zero. For the variance calculation, surprises on different days have zero covariance under the conditional-zero-mean assumption. This lets us add their forecast variances even though their squares can be correlated.

### Follow one shock through a month

Continue the earlier example with $\rho=0.95$. The long-run daily variance solves $h_*=0.05+0.95h_*$, giving $h_*=1$. Tomorrow's forecast is 1.8. The next is $0.05+0.95(1.8)=1.76$. Each additional step retains 95% of the previous excess above 1. The excess halves after $\log(0.5)/\log(0.95)\approx13.5$ trading days.

Summing the 21 daily forecasts gives

$$H_t=21+0.8\frac{1-0.95^{21}}{0.05}\approx26.28.$$

Simply multiplying 1.8 by 21 gives 37.8. That shortcut treats the whole shock as permanent. The corresponding 21-day standard deviation under the fitted recursion is $\sqrt{26.28}\approx5.13$ percentage points.

### Audit the first forecast

The first row of the saved results gives a rolling forecast of 64.764444, a GARCH forecast of 33.769862 and a subsequent squared-return sum of 46.955068. All three are in squared percentage points. The two absolute errors are about 17.81 and 13.19. Only the third number requires observing the future.

After scoring, advance 21 observations, discard the oldest 21 returns and refit. This mimics what could have been known at each origin. Successive training samples still share 979 returns, so disjoint scoring windows alone cannot establish independence of the errors.


\newpage

## Compare the forecasts and price implications

The alternative forecast is 21 times the variance of the last 63 daily returns using divisor 63. Score both against $Q_t=\sum_{j=1}^{21}R_{t+j}^2$, a noisy proxy for future variance that also includes the effect of drift. Average $|H_t-Q_t|$ over 191 complete non-overlapping windows, from the first origin on 12/26/2002 through the last observation on 11/30/2018 (month/day/year). In squared percentage points the errors were **18.282558 for rolling variance** and **16.166403 for GARCH**.

For a hypothetical call with spot and strike 100, annual rate 5%, zero dividends and $T=21/252$ years, insert $\sigma=\sqrt{H_t/T}/100$ into Black--Scholes. Division by 100 converts percentage points to decimals. Compute $d_1=(0.05+\sigma^2/2)\sqrt T/\sigma$, $d_2=d_1-\sigma\sqrt T$ and $C=100[\Phi(d_1)-e^{-0.05T}\Phi(d_2)]$, where $\Phi$ is the standard normal cumulative probability.

![](results/volatility.png){width=92%}

The lower panel subtracts the rolling-input call from the GARCH-input call. The mean absolute gap was **0.366141** currency units. Holding spot and maturity fixed isolates sensitivity to the input. The plot also shows how much the sign varies across windows.

**Scope of the comparison.** Historical forecasts describe fluctuations under the real-world probability law. Option prices can include compensation for volatility risk. A forecast can win on realized variance while producing poor market prices. Testing market pricing accuracy would require contemporaneous option quotes and matched contract terms.


\clearpage

# 5. What can two distributions tell us?

## Two possible histories of the same market

Assume zero rates and zero dividends. At date one, prices 90 and 110 are equally likely. At date two, prices 80, 100 and 120 have probabilities $3/8,2/8,3/8$. Both means are 100. A European option expiring on either date depends only on the distribution for that date. A contract tied to the movement between dates depends on how those outcomes are paired.

Each cell in the following tables is the probability of one path. Read rows in increasing order of the first price and columns in increasing order of the second.

$$
A=\frac18\begin{pmatrix}2&2&0\\1&0&3\end{pmatrix},
\qquad B=\frac18\begin{pmatrix}3&0&1\\0&2&2\end{pmatrix}.
$$

Both have the desired row and column sums. Conditional on the first price being 90, table $A$ gives an average second price of $(2\cdot80+2\cdot100)/4=90$. Table $B$ gives $(3\cdot80+120)/4=90$. The second row likewise averages 110. This property, that the next conditional mean equals the current value, defines a **martingale**.

Try the payoff $|S_2-S_1|$. In either table seven eighths of the probability moves by 10 and one eighth moves by 30. The value is 12.5. Different paths need not imply different prices for every contract.

Now consider a forward-start call. Its strike is set at date one to 110% of that day's price. The payoff $(S_2-1.1S_1)^+$ has the matrix

$$\begin{pmatrix}0&1&21\\0&0&0\end{pmatrix}.$$

At 90 the strike is 99. At 110 the strike is 121, above every possible second price. Multiplying cell by cell and summing gives $2/8=0.25$ under $A$ and $21/8=2.625$ under $B$.

**Why are these the extremes?** Write the top-right cell as $a/8$. The first row must sum to four eighths and average 90. Solving these equations and subtracting from the column totals gives

$$\pi(a)=\frac18\begin{pmatrix}2+a&2-2a&a\\1-a&2a&3-a\end{pmatrix}.$$

Nonnegative entries require $0\le a\le1$. The price $(2+19a)/8$ increases throughout this interval. That proves sharpness by hand.

\newpage

## Which information would narrow the bounds?

A **marginal distribution** is the list of probabilities for one date considered alone. A **coupling** is a joint table with the prescribed marginals. Transport refers to allocating each row's probability mass across the second-date prices. Requiring each row to preserve its conditional mean makes this a martingale coupling. Prices below use zero interest, so discounting has no effect.

### Why another ordinary call may tell us nothing new

A European call with strike 100 at date two pays 20 only in the final column. Every admissible table assigns that column total probability $3/8$. The call must therefore cost $20(3/8)=7.5$. Even a whole list of additional strikes on that same date adds no information once that marginal is known exactly.

In fact, for any payment $f(S_2)$, summing over first-date rows gives

$$\sum_{i,j}f(y_j)\pi_{ij}=\sum_j f(y_j)\underbrace{\sum_i\pi_{ij}}_{q_j}.$$

This identity explains why the unknown cells disappear from the price of every claim depending only on the second date.

### A quote that does reveal the missing information

Consider a second forward-start call paying $(S_2-1.2S_1)^+$. When $S_1=90$ its strike is 108, so only a final price of 120 pays anything. When $S_1=110$ its strike is 132, so the entire second row pays zero. Its price $D$ therefore measures the top-right cell directly:

$$D=12\frac a8=1.5a.$$

Suppose an illustrative quote gives $D=0.75$. Then $a=0.5$ and the original call costs $(2+19\cdot0.5)/8=1.4375$. If we know only $0.60\le D\le0.90$, we have $0.4\le a\le0.6$. Substituting these endpoints narrows the original interval to $[1.20,1.675]$.

**Feasibility.** A second quote of 1.80 would force $a=1.2$, making the top-middle entry negative. In a numerical study a solver reporting infeasibility is reason to check the data and assumptions. The two-row example shows exactly which constraint fails. With more rows and columns, one extra quote may leave many feasible tables.


\newpage

## Scaling up with linear programming

For first prices $x_i$ with probabilities $p_i$ and second prices $y_j$ with probabilities $q_j$, minimize and maximize $\sum_{ij}c_{ij}\pi_{ij}$ for payoff $c_{ij}=(y_j-1.1x_i)^+$ subject to

$$\pi_{ij}\ge0,\quad\sum_j\pi_{ij}=p_i,\quad\sum_i\pi_{ij}=q_j,\quad
\sum_j y_j\pi_{ij}=x_i p_i.$$

The final equality multiplies the conditional-mean equation by the row probability. Every constraint is linear in the unknown entries. This is finite martingale optimal transport. An infeasible constraint set means the supplied distributions cannot arise together under these assumptions. For example, a second price fixed at 100 cannot preserve conditional means of both 90 and 110, even though the overall mean matches.

The solver returns **0.250000 to 2.625000** for the small forward-start problem. For a larger test start at 100 and take eight independent fair moves of plus or minus 5. Observe after four and eight moves. The first four moves give probabilities $(1,4,6,4,1)/16$ by counting ways to choose the up moves. Apply the same increments again to form a known joint table. Supply only its two marginal distributions to the optimization.

![](results/transport.png){width=100%}

The tree price **0.718750** lies between **0.046875 and 1.717448**. Each shaded cell is a joint probability. For the upper bound, more mass reaches sufficiently high second prices from lower first prices. The program checks row sums, column sums and weighted row means for both solutions.

**Price identification.** Replication in the two-state market forced a single price. Here several pricing laws fit the same observations. A quote for another forward-start call adds a linear constraint. Since every remaining table was feasible before adding the quote, the minimum can only rise or stay constant and the maximum can only fall or stay constant.

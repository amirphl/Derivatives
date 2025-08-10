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

Use $S=K=100$, $T=1$, $r=0.05$, $\sigma=0.20$. The exact model value is **@exact@**. At 299 and 300 steps the signed errors are @odd@ and @even@.

![](results/tree.png){width=85%}

**Convergence.** At even depths one node lands exactly on the strike, where the payoff changes slope. At odd depths the strike lies between nodes. The two sequences approach the limit from opposite sides in this experiment. Moving from 299 to 300 steps increases the absolute error despite the shorter time step.

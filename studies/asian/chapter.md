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

This gives **@geo@**. For a single observation the formula reduces to an ordinary European call, an independent check.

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

Use 160 independent batches of 25,000 corrected paths for a reference of **@reference@** with estimated standard error **@se@**. For each method and sample size, repeat 100 times. Plot the square root of the mean squared difference from the reference against elapsed time, including pilot work. The sample sizes are 500, 2,000, 8,000 and 32,000. Timings depend on hardware.

![](results/asian.png){width=88%}

At 32,000 paths the standard deviations across runs were @Plain32000.2@ (plain) and @Corrected32000.2@ (corrected). Approximate 95% intervals use the estimate plus or minus $1.96s/\sqrt n$, where $s$ is the sample standard deviation of the corresponding path values. They covered the reference in @Plain32000.3@ and @Corrected32000.3@ of 100 trials respectively. The reference itself has sampling error, and 100 repetitions give only a rough coverage check.

**Computational cost.** Halving ordinary Monte Carlo error typically requires four times as many draws because standard error scales as $1/\sqrt n$. The control reduces the variance per draw. At 32,000 paths the standard deviation across runs falls by a factor of about 33, with the pilot included in the timing.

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

The first row of the saved results gives a rolling forecast of @windows.0.0@, a GARCH forecast of @windows.0.1@ and a subsequent squared-return sum of @windows.0.2@. All three are in squared percentage points. The two absolute errors are about 17.81 and 13.19. Only the third number requires observing the future.

After scoring, advance 21 observations, discard the oldest 21 returns and refit. This mimics what could have been known at each origin. Successive training samples still share 979 returns, so disjoint scoring windows alone cannot establish independence of the errors.


\newpage

## Compare the forecasts and price implications

The alternative forecast is 21 times the variance of the last 63 daily returns using divisor 63. Score both against $Q_t=\sum_{j=1}^{21}R_{t+j}^2$, a noisy proxy for future variance that also includes the effect of drift. Average $|H_t-Q_t|$ over @count@ complete non-overlapping windows, from the first origin on @first@ through the last observation on @last@ (month/day/year). In squared percentage points the errors were **@rolling@ for rolling variance** and **@garch@ for GARCH**.

For a hypothetical call with spot and strike 100, annual rate 5%, zero dividends and $T=21/252$ years, insert $\sigma=\sqrt{H_t/T}/100$ into Black--Scholes. Division by 100 converts percentage points to decimals. Compute $d_1=(0.05+\sigma^2/2)\sqrt T/\sigma$, $d_2=d_1-\sigma\sqrt T$ and $C=100[\Phi(d_1)-e^{-0.05T}\Phi(d_2)]$, where $\Phi$ is the standard normal cumulative probability.

![](results/volatility.png){width=92%}

The lower panel subtracts the rolling-input call from the GARCH-input call. The mean absolute gap was **@gap@** currency units. Holding spot and maturity fixed isolates sensitivity to the input. The plot also shows how much the sign varies across windows.

**Scope of the comparison.** Historical forecasts describe fluctuations under the real-world probability law. Option prices can include compensation for volatility risk. A forecast can win on realized variance while producing poor market prices. Testing market pricing accuracy would require contemporaneous option quotes and matched contract terms.

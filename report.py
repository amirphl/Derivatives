"""Insert measured results into the chapter sources and typeset with Pandoc."""
import json
from pathlib import Path
import re
import subprocess

order = ["tree", "exercise", "asian", "volatility", "transport"]


def chapter(name):
    data = json.loads(Path(f"results/{name}.json").read_text())

    def measured(match):
        value = data
        for key in match[1].split("."):
            value = value[int(key)] if key.isdigit() else value[key]
        return f"{value:.6f}" if isinstance(value, float) else str(value)

    source = Path(f"studies/{name}/chapter.md").read_text()
    return re.sub(r"@([\w.]+)@", measured, source)


intro = r"""---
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

"""
document = "\n\n\\clearpage\n\n".join([intro] + [chapter(name) for name in order])
Path("report.md").write_text(document)
subprocess.run(["pandoc", "report.md", "-o", "report.pdf"], check=True)

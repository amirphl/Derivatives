# How Much Information Does an Option Price Require?

Five computational studies explore when an option has a unique price and how accurately that price can be estimated. The first study replicates a call using shares and cash. The final study constructs two markets that agree on price distributions at both dates yet assign different values to the same forward-start call.

[Technical report (PDF)](report.pdf) · [Markdown edition](report.md)

| Study | Code | Output |
|---|---|---|
| Replication and convergence | [tree](studies/tree/__init__.py) | [Signed error](results/tree.png) |
| American put | [exercise](studies/exercise/__init__.py) | [Exercise boundary](results/exercise.png) |
| Asian call | [asian](studies/asian/__init__.py) | [Error versus time](results/asian.png) |
| GARCH forecasts | [volatility](studies/volatility/__init__.py) | [Forecasts and price gaps](results/volatility.png) |
| Martingale transport | [transport](studies/transport/__init__.py) | [Extremal joint probabilities](results/transport.png) |

## A first calculation

Imagine buying a **call**, the right to buy one share for a fixed **strike** of 100 tomorrow. If the share ends at 120, the right is worth 20. If it ends at 80, you let it expire. With zero interest you can produce exactly these two payments by buying half a share today and borrowing 40.

| Position | Today | Tomorrow at 80 | Tomorrow at 120 |
|---|---:|---:|---:|
| Half a share | 50 | 40 | 60 |
| Debt | −40 | −40 | −40 |
| Net value | 10 | 0 | 20 |

This is **replication**. The portfolio and the option have identical future payments. If the option sold for 12, you could sell it, buy the portfolio for 10 and keep 2 after covering every future obligation. The absence of such a risk-free gain is the **no-arbitrage** principle. Chapter 1 turns this small table into an algorithm.

## Interpreting the results

| Study | Finding |
|---|---|
| Replication | Odd and even trees approach the analytic price from opposite sides because the strike falls differently on their grids. |
| American put | The 800-interval grid gives 6.0884, close to the tree estimate of 6.0901. The exercise boundary still moves by one fine-grid interval between the two finest grids. |
| Asian call | At 32,000 paths, the geometric control reduced the standard deviation across runs from 0.0454 to 0.00138. |
| Volatility | Across 191 windows, GARCH reduced mean absolute variance forecast error from 18.28 to 16.17 squared percentage points. |
| Transport | The same two marginal distributions allow forward-start call prices from 0.25 to 2.625. Both bounds are attainable. |

Each study has a chapter source and a Python implementation. Read the rendered report for the measured values. The chapter templates contain placeholders that the report builder fills from [saved results](results/). Use [the tests](test_studies.py) to see which independent calculations check the implementation.

## Reproduce

From the repository root with Python 3.12 or 3.13 and uv, run

```sh
uv venv --python 3.12
uv pip install -r requirements.txt
.venv/bin/python -m unittest
.venv/bin/python run.py
.venv/bin/python run.py transport
.venv/bin/python report.py
```

The last command rebuilds both report editions from saved results and requires Pandoc and a LaTeX installation with pdflatex. The experiments work offline after dependency installation. Use `run.py --help` for individual names. Each run replaces the selected PNG and JSON files. Rebuild the report after changing experiments. Review the interpretation when changing parameters.

The Asian study uses seed 2026. Its JSON arrays contain milliseconds per estimate, root mean squared error, sample standard deviation and coverage count in that order. Timing varies. The volatility arrays contain rolling forecast, GARCH forecast and realized sum of squares in squared percentage points. The [input](studies/volatility/sp500.csv) preserves Date and Adj Close from [arch's historical CSV](https://github.com/bashtage/arch/blob/main/arch/data/sp500/sp500.csv.gz). SLSQP may clip trial steps to parameter bounds during optimization. Failed fits stop the experiment.

## Add a small study

Create `studies/my_question/__init__.py` with a function `run(fig)` that draws on the supplied Matplotlib figure and returns a dictionary of JSON-compatible measurements. Run `run.py my_question`. Add a numerical check in `test_studies.py`. To include it in the report, add `chapter.md` in the same directory and append the directory name to `order` in `report.py`. Use `@price@` for a returned price or `@bounds.0@` for a list element. Link the plot as `![](results/my_question.png)`.

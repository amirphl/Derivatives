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

The solver returns **@small.0@ to @small.1@** for the small forward-start problem. For a larger test start at 100 and take eight independent fair moves of plus or minus 5. Observe after four and eight moves. The first four moves give probabilities $(1,4,6,4,1)/16$ by counting ways to choose the up moves. Apply the same increments again to form a known joint table. Supply only its two marginal distributions to the optimization.

![](results/transport.png){width=100%}

The tree price **@known@** lies between **@bounds.0@ and @bounds.1@**. Each shaded cell is a joint probability. For the upper bound, more mass reaches sufficiently high second prices from lower first prices. The program checks row sums, column sums and weighted row means for both solutions.

**Price identification.** Replication in the two-state market forced a single price. Here several pricing laws fit the same observations. A quote for another forward-start call adds a linear constraint. Since every remaining table was feasible before adding the quote, the minimum can only rise or stay constant and the maximum can only fall or stay constant.

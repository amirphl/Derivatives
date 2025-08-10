"""Implicit stepping with projected active-set iteration."""
import numpy as np
from scipy.linalg import solve_banded
from studies.tree import call, price


def solve(nodes, steps, american=True, cap=200):
    ds = cap / nodes
    i = np.arange(1, nodes, dtype=float)
    spot = ds * i
    payoff = np.maximum(100 - spot, 0)
    value = payoff.copy()
    lower = -(.04*i**2 - .05*i)/(2*steps)
    upper = -(.04*i**2 + .05*i)/(2*steps)
    diagonal = 1 + (.04*i**2 + .05)/steps
    boundary = []
    for k in range(1, steps + 1):
        rhs = value.copy()
        rhs[0] -= lower[0] * (100 if american else 100*np.exp(-.05*k/steps))
        active = np.zeros(len(i), dtype=bool)
        for _ in range(nodes):
            bands = np.array([np.r_[0, np.where(active, 0, upper)[:-1]],
                              np.where(active, 1, diagonal),
                              np.r_[np.where(active, 0, lower)[1:], 0]])
            value = solve_banded((1, 1), bands, np.where(active, payoff, rhs))
            if not american:
                break
            residual = diagonal*value - rhs
            residual[1:] += lower[1:]*value[:-1]
            residual[:-1] += upper[:-1]*value[1:]
            updated = (payoff > 0) & (value - payoff <= residual + 1e-11)
            if np.array_equal(active, updated):
                if np.min(np.minimum(value-payoff, residual)) < -1e-8:
                    raise ArithmeticError("Obstacle violation")
                boundary.append(spot[active].max(initial=0))
                break
            active = updated
        else:
            raise ArithmeticError("Exercise set failed to stabilize")
    return np.interp(100, spot, value), np.array(boundary)


def run(fig):
    ax = fig.subplots()
    results = {}
    for n in (100, 200, 400, 800):
        value, edge = solve(n, n)
        ax.plot(np.arange(1, n+1)/n, edge, label=f"{n} intervals")
        results[f"price{n}"] = value
        results[f"edge{n}"] = edge[-1]
    ax.set(xlabel="Years remaining", ylabel="Highest exercise price of stock")
    ax.legend()
    results["tree"] = price(3000, put=True)
    results["euro"] = solve(800, 800, False)[0]
    results["benchmark"] = call(.2) - 100 + 100*np.exp(-.05)
    results["wider"] = solve(1200, 800, cap=300)[0]
    return results

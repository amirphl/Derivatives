import numpy as np
from scipy.optimize import linprog


def example():
    return np.array([90, 110]), np.array([80, 100, 120]), np.array([.5, .5]), np.array([3, 2, 3])/8


def optimize(x, y, p, q, cost):
    rows = np.kron(np.eye(len(x)), np.ones(len(y)))
    columns = np.tile(np.eye(len(y)), len(x))
    constraints = np.vstack([rows, columns, rows*np.tile(y, len(x))])
    targets = np.r_[p, q, x*p]
    prices, plans = [], []
    for sign in (1, -1):
        fit = linprog(sign*cost.ravel(), A_eq=constraints, b_eq=targets, method="highs")
        if not fit.success:
            raise ValueError(fit.message)
        np.testing.assert_allclose(constraints @ fit.x, targets, atol=1e-8, rtol=0)
        if fit.x.min() < -1e-9:
            raise ArithmeticError("Negative probability")
        prices.append(sign*fit.fun)
        plans.append(fit.x.reshape(cost.shape))
    return prices, plans


def run(fig):
    x, y, p, q = example()
    small, _ = optimize(x, y, p, q, np.maximum(y-1.1*x[:, None], 0))
    absolute, _ = optimize(x, y, p, q, abs(y-x[:, None]))
    # Four fair moves of size five, followed by four more.
    x = np.arange(80, 121, 10)
    y = np.arange(60, 141, 10)
    p = np.array([1, 4, 6, 4, 1])/16
    joint = np.array([np.pad(w*p, (i, 4-i)) for i, w in enumerate(p)])
    cost = np.maximum(y-1.1*x[:, None], 0)
    bounds, plans = optimize(x, y, p, joint.sum(axis=0), cost)
    known = np.sum(cost*joint)
    assert bounds[0]-1e-9 <= known <= bounds[1]+1e-9
    axes = fig.subplots(1, 2)
    for ax, plan, title in zip(axes, plans, ["Minimum", "Maximum"]):
        im = ax.imshow(plan, vmin=0, vmax=np.max(plans), cmap="Blues")
        ax.set_xticks(range(len(y)), y, rotation=45)
        ax.set_yticks(range(len(x)), x)
        ax.set(title=title, xlabel="Second price", ylabel="First price")
    fig.colorbar(im, ax=axes, shrink=.65, label="Probability")
    return dict(small=small, absolute=absolute, bounds=bounds, known=known,
                plans=[a.tolist() for a in plans])

"""One-year, non-dividend-paying benchmark with spot and strike 100."""
import numpy as np
from scipy.special import ndtr


def step(up, down, u, d, growth):
    if not d < growth < u:
        raise ValueError("Risk-free growth must lie between stock multipliers")
    q = (growth - d) / (u - d)
    return (q * up + (1 - q) * down) / growth


def call(sigma, maturity=1):
    width = sigma * np.sqrt(maturity)
    d1 = .05 * maturity / width + width / 2
    return 100 * (ndtr(d1) - np.exp(-.05 * maturity) * ndtr(d1 - width))


def price(n, put=False):
    """European call or American put on the same recombining tree."""
    u = np.exp(.2 / np.sqrt(n))
    growth = np.exp(.05 / n)
    stock = 100 * u ** (2 * np.arange(n + 1) - n)
    values = np.maximum(100 - stock if put else stock - 100, 0)
    for _ in range(n):
        values = step(values[1:], values[:-1], u, 1/u, growth)
        if put:
            stock = stock[:-1] * u
            values = np.maximum(values, 100 - stock)
    return values[0]


def run(fig):
    ax = fig.subplots()
    n = np.arange(1, 301)
    errors = np.array([price(k) for k in n]) - call(.2)
    for parity, label in enumerate(["Even", "Odd"]):
        mask = n % 2 == parity
        ax.plot(n[mask], errors[mask], label=label)
    ax.set(xscale="log", xlabel="Steps", ylabel="Tree minus exact price")
    ax.axhline(0, color="gray", lw=.7)
    ax.legend()
    return dict(exact=call(.2), even=errors[-1], odd=errors[-2],
                worst=int(np.argmax(np.diff(abs(errors))) + 1))

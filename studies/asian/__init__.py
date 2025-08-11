from time import perf_counter

import numpy as np
from scipy.special import ndtr


def exact(m=12):
    mean = np.log(100) + .03*(m+1)/(2*m)
    variance = .04*(m+1)*(2*m+1)/(6*m*m)
    width = np.sqrt(variance)
    z = (mean - np.log(100))/width
    return np.exp(-.05)*(np.exp(mean + variance/2)*ndtr(z+width) - 100*ndtr(z))


def sample(rng, n, control=True, m=12):
    logs = np.cumsum(.03/m + .2/np.sqrt(m)*rng.standard_normal((n, m)), axis=1)
    arithmetic = np.exp(logs).mean(axis=1)
    x = 100*np.exp(-.05)*np.maximum(arithmetic-1, 0)
    if not control:
        return x
    geometric = np.exp(logs.mean(axis=1))
    return x, 100*np.exp(-.05)*np.maximum(geometric-1, 0)


def estimate(rng, n, control):
    if control:
        px, py = sample(rng, 512)
        slope = np.cov(px, py)[0, 1]/py.var(ddof=1)
        x, y = sample(rng, n)
        values = x - slope*(y-exact())
    else:
        values = sample(rng, n, False)
    return values.mean(), values.std(ddof=1)/np.sqrt(n)


def run(fig):
    rng = np.random.default_rng(2026)
    batches = np.array([estimate(rng, 25000, True)[0] for _ in range(160)])
    ref = batches.mean()
    results = dict(reference=ref, se=batches.std(ddof=1)/np.sqrt(len(batches)), geo=exact())
    ax = fig.subplots()
    for control, name in [(False, "Plain"), (True, "Corrected")]:
        times, errors = [], []
        for n in (500, 2000, 8000, 32000):
            start = perf_counter()
            means, se = np.array([estimate(rng, n, control) for _ in range(100)]).T
            elapsed = (perf_counter()-start)*10  # milliseconds per run
            times.append(elapsed)
            errors.append(np.sqrt(np.mean((means-ref)**2)))
            results[f"{name}{n}"] = [elapsed, errors[-1], means.std(ddof=1),
                                     int(np.sum(abs(means-ref) <= 1.96*se))]
        ax.loglog(times, errors, "o-", label=name)
    ax.set(xlabel="Mean milliseconds per estimate", ylabel="Root mean squared error")
    ax.legend()
    return results

from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.signal import lfilter
from studies.tree import call


def total(first, omega, alpha, beta):
    persistence = alpha + beta
    long_run = omega/(1-persistence)
    return 21*long_run + (first-long_run)*(1-persistence**21)/(1-persistence)


def forecast(history):
    initial = history.var()

    def variances(params):
        mu, omega, alpha, beta = params
        shocks = (history-mu)**2
        following = lfilter([1], [1, -beta], omega+alpha*shocks, zi=[beta*initial])[0]
        return shocks, np.r_[initial, following]

    def loss(params):
        shocks, h = variances(params)
        return .5*np.mean(np.log(h[:-1])+shocks/h[:-1])

    fit = minimize(loss, [history.mean(), .05*initial, .1, .85], method="SLSQP",
                   bounds=[(None, None), (1e-7, None), (0, .9999), (0, .9999)],
                   constraints={"type": "ineq", "fun": lambda v: .9999-v[2]-v[3]},
                   options={"ftol": 1e-10, "maxiter": 300})
    if not fit.success:
        raise ArithmeticError(fit.message)
    return total(variances(fit.x)[1][-1], *fit.x[1:])


def run(fig):
    data = np.loadtxt(Path(__file__).with_name("sp500.csv"), delimiter=",", skiprows=1, dtype=str)
    returns = 100*np.diff(np.log(data[:, 1].astype(float)))
    rows = []
    for t in range(1000, len(returns)-20, 21):
        history = returns[t-1000:t]
        rows.append([21*history[-63:].var(), forecast(history), sum(returns[t:t+21]**2)])
    rolling, garch, realized = np.array(rows).T
    ax, price_ax = fig.subplots(2, 1, sharex=True)
    for series, name in [(realized, "Realized"), (rolling, "Rolling"), (garch, "GARCH")]:
        ax.plot(np.sqrt(series*12), label=name, lw=1)
    ax.legend(ncol=3)
    ax.set_ylabel("Annualized %")
    gap = call(np.sqrt(garch*12)/100, 1/12)-call(np.sqrt(rolling*12)/100, 1/12)
    price_ax.plot(gap, color="#ae4710")
    price_ax.axhline(0, color="gray", lw=.6)
    price_ax.set(xlabel="Non-overlapping 21-day window", ylabel="Call price gap")
    return dict(count=len(rows), first=data[1000, 0], last=data[1000+21*len(rows), 0],
                rolling=np.mean(abs(rolling-realized)), garch=np.mean(abs(garch-realized)),
                gap=np.mean(abs(gap)), windows=rows)

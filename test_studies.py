import unittest

import numpy as np
from studies import tree, exercise, asian, volatility, transport


class Checks(unittest.TestCase):
    def test_replication(self):
        self.assertAlmostEqual(tree.step(20, 0, 1.2, .8, 1), 10)
        with self.assertRaises(ValueError):
            tree.step(20, 0, 1.2, .8, 1.3)

    def test_limit(self):
        self.assertAlmostEqual(tree.call(.2), 10.450584, places=5)
        self.assertAlmostEqual(tree.price(1000), tree.call(.2), delta=.003)

    def test_obstacle(self):
        european = exercise.solve(200, 200, american=False)[0]
        self.assertAlmostEqual(european, tree.call(.2) - 100 + 100*np.exp(-.05), delta=.03)
        value, boundary = exercise.solve(200, 200)
        self.assertAlmostEqual(value, tree.price(1000, put=True), delta=.04)
        self.assertTrue(np.all((boundary > 70) & (boundary <= 100)))

    def test_geometric(self):
        self.assertAlmostEqual(asian.exact(1), tree.call(.2))
        x, y = asian.sample(np.random.default_rng(42), 20000)
        self.assertTrue(np.all(x >= y - 1e-10))
        self.assertLess(abs(y.mean()-asian.exact()), 4*y.std()/np.sqrt(len(y)))

    def test_forecast(self):
        self.assertAlmostEqual(volatility.total(.2, .1, .1, .8), 21-.8*(1-.9**21)/.1)

    def test_bounds(self):
        x, y, p, q = transport.example()
        for strike, expected in [(1.1, (.25, 2.625)), (1, (6.25, 6.25))]:
            cost = np.maximum(y - strike*x[:, None], 0)
            bounds, _ = transport.optimize(x, y, p, q, cost)
            np.testing.assert_allclose(bounds, expected)
        with self.assertRaises(ValueError):
            transport.optimize(x, y, p, q[::-1] + [.1, 0, -.1], cost)

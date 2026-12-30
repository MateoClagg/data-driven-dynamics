import unittest
import numpy as np
from extension.forecast import forecast


class DelayTests(unittest.TestCase):
    def test_phase_and_horizon(self):
        x = np.sin(np.arange(150) * 0.21)
        np.testing.assert_allclose(forecast(x[:100], 12, 2, 50), x[100:], atol=1e-10)

    def test_constant(self):
        np.testing.assert_allclose(forecast(np.ones(30), 5, 1, 4), np.ones(4))

    def test_singular(self):
        with self.assertRaises(ValueError):
            forecast(np.ones(30), 5, 2, 4)

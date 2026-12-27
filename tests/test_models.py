import unittest
import numpy as np
import numpy as np
from bonds import *

def test_par():
    np.testing.assert_allclose(price(100, 0.04, 10, 0.04), 100, rtol=1e-06, atol=1e-12)

def test_ytm():
    np.testing.assert_allclose(ytm(price(100, 0.06, 5, 0.035), 100, 0.06, 5), 0.035, rtol=1e-06, atol=1e-12)

def test_zero_coupon():
    np.testing.assert_allclose(price(100, 0, 2, 0.05, 1), 100 / 1.05 ** 2, rtol=1e-06, atol=1e-12)

def test_duration():
    d = sensitivities(100, 0.04, 10, 0.05)
    p0 = price(100, 0.04, 10, 0.05)
    h = 1e-05
    p1 = price(100, 0.04, 10, 0.05 + h)
    pm = price(100, 0.04, 10, 0.05 - h)
    np.testing.assert_allclose(d['modified_years'], (pm - p1) / (2 * h * p0), rtol=1e-06, atol=1e-12)
    np.testing.assert_allclose(d['convexity'], (p1 + pm - 2 * p0) / (h * h * p0), rtol=1e-05, atol=1e-12)

def test_bootstrap_reprices():
    par = [0.03, 0.04, 0.045]
    z = bootstrap_par(par)
    for n, y in enumerate(par, 1):
        cf = np.full(n, y * 100)
        cf[-1] += 100
        np.testing.assert_allclose(spot_price(np.arange(1, n + 1), cf, z[:n]), 100, rtol=1e-06, atol=1e-12)

def test_curve_fit():
    t = np.array([0.25, 0.5, 1, 2, 3, 5, 10, 30])
    y = nelson_siegel(t, 0.04, -0.02, 0.015, 2)
    assert fit_curve(t, y)['rmse'] < 1e-06

def test_invalid():
    with unittest.TestCase().assertRaises(ValueError):
        cashflows(100, 0.04, 1.1)

def load_tests(loader, tests, pattern):
    return unittest.TestSuite(unittest.FunctionTestCase(f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f))

def test_treasury_study():
    from treasury_study import run
    r=run()
    assert len(r["observations"])==4
    np.testing.assert_allclose(r["observations"][-1]["10y_minus_2y_bps"],33,atol=1e-8)

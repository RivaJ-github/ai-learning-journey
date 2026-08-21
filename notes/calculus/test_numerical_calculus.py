import math
from typing import Callable

import numpy as np
import pytest

from numerical_calculus import (
    _nth_central_difference,
    central_difference,
    composite_trapezoidal_rule,
    taylor_polynomial,
)


# ── 1. Central difference on x² ≈ 2x ──────────────────────────────────────

def test_central_difference_quadratic():
    f = lambda x: x ** 2
    for x in [0.0, 1.0, 2.0, -3.0, 5.5]:
        approx = central_difference(f, x, h=1e-5)
        assert math.isclose(approx, 2 * x, rel_tol=1e-6)


# ── 2. Central difference on sin(x) at 0 ≈ 1 ─────────────────────────────

def test_central_difference_sin_at_zero():
    approx = central_difference(np.sin, 0.0, h=1e-5)
    assert math.isclose(approx, 1.0, rel_tol=1e-6)


# ── 3. Halving step size reduces central-difference error by ~1/4 ────────

def test_central_difference_convergence():
    """For a C² function the central-difference error is O(h²);
    halving h should reduce the error by roughly a factor of 4."""
    f = np.sin
    x = 1.0
    h1 = 1e-2
    h2 = 5e-3
    err1 = abs(central_difference(f, x, h1) - np.cos(x))
    err2 = abs(central_difference(f, x, h2) - np.cos(x))
    ratio = err1 / err2
    assert 3.5 <= ratio <= 4.5, f"Expected ratio ≈ 4, got {ratio}"


# ── 4. Invalid h and x raise ValueError ──────────────────────────────────

@pytest.mark.parametrize("h", [0.0, -1.0, float("nan"), float("inf"), float("-inf")])
def test_central_difference_invalid_h(h):
    with pytest.raises(ValueError, match="h must be a positive finite number"):
        central_difference(lambda x: x ** 2, 1.0, h)


@pytest.mark.parametrize("x", [float("nan"), float("inf"), float("-inf")])
def test_central_difference_invalid_x(x):
    with pytest.raises(ValueError, match="x must be finite"):
        central_difference(lambda x: x ** 2, x, h=1e-5)


# ── 5. Trapezoidal rule on constant function is exact ────────────────────

def test_trapezoidal_constant():
    f = lambda x: np.ones_like(x) * 3.0
    x, F = composite_trapezoidal_rule(f, n=100, start=0.0, end=2.0)
    assert math.isclose(F[-1], 6.0, rel_tol=1e-12)


# ── 6. Trapezoidal rule on linear function is exact ──────────────────────

def test_trapezoidal_linear():
    f = lambda x: 2.0 * x + 1.0
    x, F = composite_trapezoidal_rule(f, n=100, start=0.0, end=3.0)
    exact = 2.0 * (3.0 ** 2) / 2 + 1.0 * 3.0  # ∫₀³(2x+1)dx = 12
    assert math.isclose(F[-1], exact, rel_tol=1e-12)


# ── 7. Trapezoidal rule on x² gives ∫₀¹ x² dx = 1/3 ─────────────────────

def test_trapezoidal_x_squared():
    f = lambda x: x ** 2
    x, F = composite_trapezoidal_rule(f, n=10000, start=0.0, end=1.0)
    assert math.isclose(F[-1], 1.0 / 3.0, rel_tol=1e-6)


# ── 8. Halving step size reduces trapezoidal error by ~1/4 ───────────────

def test_trapezoidal_convergence():
    f = np.sin
    x1, F1 = composite_trapezoidal_rule(f, n=100, start=0.0, end=math.pi)
    x2, F2 = composite_trapezoidal_rule(f, n=200, start=0.0, end=math.pi)
    exact = 2.0
    err1 = abs(F1[-1] - exact)
    err2 = abs(F2[-1] - exact)
    ratio = err1 / err2
    assert 3.5 <= ratio <= 4.5, f"Expected ratio ≈ 4, got {ratio}"


# ── 9. Invalid trapezoidal inputs raise ValueError ───────────────────────

@pytest.mark.parametrize("n", [0, -1, -10])
def test_trapezoidal_invalid_n(n):
    with pytest.raises(ValueError, match="n must be a positive integer"):
        composite_trapezoidal_rule(lambda x: x, n, start=0.0, end=1.0)


def test_trapezoidal_invalid_n_nan():
    with pytest.raises((ValueError, TypeError)):
        composite_trapezoidal_rule(lambda x: x, float("nan"), start=0.0, end=1.0)


@pytest.mark.parametrize("start,end", [(1.0, 0.0), (float("inf"), 0.0), (0.0, float("nan"))])
def test_trapezoidal_invalid_bounds(start, end):
    with pytest.raises(ValueError, match="start and end must be finite"):
        composite_trapezoidal_rule(lambda x: x, n=10, start=start, end=end)


def test_trapezoidal_bad_output_shape():
    with pytest.raises(ValueError, match="f must return one value for each grid point"):
        composite_trapezoidal_rule(lambda x: np.zeros(3), n=10, start=0.0, end=1.0)


# ── 10. Taylor polynomial exactly reconstructs polynomials of degree ≤ n ─

def test_taylor_reconstructs_quadratic():
    """p(x) = 2 - 3x + 4x² expanded about c = 1.
    p(1)=3, p'(1)=5, p''(1)=8."""
    derivs = [3.0, 5.0, 8.0]
    # Exact at the expansion point
    assert math.isclose(taylor_polynomial(derivs, 1.0, center=1.0), 3.0)
    # Exact at a distant point
    assert math.isclose(taylor_polynomial(derivs, 0.0, center=1.0), 2.0)
    assert math.isclose(taylor_polynomial(derivs, 2.0, center=1.0), 12.0)
    assert math.isclose(taylor_polynomial(derivs, 3.0, center=1.0), 29.0)


def test_taylor_reconstructs_linear():
    # p(x) = 7 - 2(x-3), so p(3)=7, p'(3)=-2
    derivs = [7.0, -2.0]
    assert math.isclose(taylor_polynomial(derivs, 5.0, center=3.0), 3.0)
    assert math.isclose(taylor_polynomial(derivs, -1.0, center=3.0), 15.0)


def test_taylor_reconstructs_cubic():
    """p(x) = x³ expanded about c = 2.
    p(2)=8, p'(2)=12, p''(2)=12, p'''(2)=6."""
    derivs = [8.0, 12.0, 12.0, 6.0]
    for x in [0.0, 1.0, 2.0, 3.0, 5.0]:
        assert math.isclose(taylor_polynomial(derivs, x, center=2.0), x ** 3)


# ── 11. exp(x) fifth-order Taylor error within Lagrange bound ────────────

def test_taylor_exp_lagrange_bound():
    """For f(x)=e^x, f^(5)(ξ)=e^ξ ≤ e^1 for ξ∈[0,1].
    Lagrange bound: |R₅| ≤ e¹·|x|⁶ / 6!."""
    derivs = [1.0] * 6  # all derivatives of e^x at 0 are 1
    x = 1.0
    approx = taylor_polynomial(derivs, x, center=0.0)
    exact = math.exp(1)
    error = abs(approx - exact)
    lagrange_bound = math.exp(1) * (1.0 ** 6) / math.factorial(6)
    assert error <= lagrange_bound, f"Error {error} exceeds Lagrange bound {lagrange_bound}"


# ── 12. sin(x) fifth-order Taylor error within Lagrange bound ────────────

def test_taylor_sin_lagrange_bound():
    """For f(x)=sin(x), f^(6)(ξ)=±sin(ξ), |f^(6)(ξ)|≤1 for ξ∈[0,1].
    Lagrange bound: |R₅| ≤ 1·|x|⁶ / 6!."""
    # Derivatives of sin at 0: sin(0)=0, cos(0)=1, -sin(0)=0, -cos(0)=-1, sin(0)=0, cos(0)=1
    derivs = [0.0, 1.0, 0.0, -1.0, 0.0, 1.0]
    x = 1.0
    approx = taylor_polynomial(derivs, x, center=0.0)
    exact = math.sin(1.0)
    error = abs(approx - exact)
    lagrange_bound = 1.0 * (1.0 ** 6) / math.factorial(6)
    assert error <= lagrange_bound, f"Error {error} exceeds Lagrange bound {lagrange_bound}"


# ── Extra: taylor_polynomial validation ───────────────────────────────────

def test_taylor_polynomial_empty_derivatives():
    with pytest.raises(ValueError, match="derivatives must contain at least one element"):
        taylor_polynomial([], x=1.0)


def test_taylor_polynomial_non_finite_derivative():
    with pytest.raises(ValueError, match="all derivative values must be finite"):
        taylor_polynomial([1.0, float("nan")], x=1.0)


def test_taylor_polynomial_non_finite_center():
    with pytest.raises(ValueError, match="center must be finite"):
        taylor_polynomial([1.0, 1.0], x=1.0, center=float("inf"))


def test_taylor_polynomial_non_finite_x():
    with pytest.raises(ValueError, match="x must be finite"):
        taylor_polynomial([1.0, 1.0], x=float("nan"), center=0.0)


# ── Extra: _nth_central_difference validation ────────────────────────────

def test_nth_central_difference_negative_n():
    with pytest.raises(ValueError, match="n must be a non-negative integer"):
        _nth_central_difference(lambda x: x ** 2, 1.0, 1e-5, n=-1)


def test_nth_central_difference_invalid_h():
    with pytest.raises(ValueError, match="h must be a positive finite number"):
        _nth_central_difference(lambda x: x ** 2, 1.0, h=0.0, n=1)


def test_nth_central_difference_zero_returns_f():
    result = _nth_central_difference(lambda x: x ** 2, 3.0, h=1e-5, n=0)
    assert math.isclose(result, 9.0)
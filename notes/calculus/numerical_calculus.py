from typing import Callable, Sequence, Union

import numpy as np


def central_difference(f: Callable[[float], float], x: float, h: float) -> float:
    """Numerically approximate the derivative of f at x using the central difference formula.

    The central difference formula is:
        f'(x) ≈ (f(x + h) - f(x - h)) / (2h)

    Args:
        f: A scalar function of a scalar variable, e.g. ``lambda x: x**2``.
        x: The point at which to approximate the derivative.
        h: The step size. Smaller ``h`` gives a more accurate approximation
            but risks floating-point round-off when ``h`` is too small.

    Returns:
        An approximation of ``f'(x)``.

    Raises:
        ValueError: If ``h`` is not a positive finite number, or if ``x`` is not finite.
    """
    if not np.isfinite(h) or h <= 0:
        raise ValueError("h must be a positive finite number")
    if not np.isfinite(x):
        raise ValueError("x must be finite")
    return (f(x + h) - f(x - h)) / (2 * h)


def taylor_polynomial(
    derivatives: Sequence[float],
    x: Union[float, np.ndarray],
    center: float = 0.0,
) -> Union[float, np.ndarray]:
    """Evaluate the Taylor polynomial using explicit derivative values at the center.

    The degree-*n* Taylor polynomial is:

    .. math::
        P_n(x) = \\sum_{k=0}^{n} \\frac{f^{(k)}(c)}{k!}\\, (x - c)^k

    where ``derivatives[k]`` is the *k*-th derivative ``f^{(k)}(c)`` evaluated
    at ``center``.

    This function assumes the caller provides analytically correct derivative
    values, so the result reflects the Taylor polynomial itself rather than
    numerical-differentiation error.

    Args:
        derivatives: A sequence of derivative values
            ``[f(c), f'(c), f''(c), …]``.
        x: The point at which to evaluate the polynomial.
        center: The expansion point *c* (default ``0``).

    Returns:
        The value of the Taylor polynomial at ``x``.

    Raises:
        ValueError: If any entry in ``derivatives`` is not finite, or
            if ``center`` or ``x`` is not finite.
    """
    n_derivs = len(derivatives)
    if n_derivs == 0:
        raise ValueError("derivatives must contain at least one element")
    if not all(np.isfinite(d) for d in derivatives):
        raise ValueError("all derivative values must be finite")
    if not np.isfinite(center):
        raise ValueError("center must be finite")
    if not np.all(np.isfinite(x)):
        raise ValueError("x must be finite")

    result = derivatives[0]  # k = 0 term: f(c) * (x-c)^0 / 0!
    dx = x - center
    dx_power = 1.0
    factorial = 1
    for k in range(1, n_derivs):
        dx_power *= dx
        factorial *= k
        result += derivatives[k] * dx_power / factorial
    return result


def _nth_central_difference(
    f: Callable[[float], float], x: float, h: float, n: int
) -> float:
    """Return the *n*-th derivative of *f* at *x* using repeated central differences.

    Each call to :func:`central_difference` is applied recursively *n* times.
    Note that the step size ``h`` is reused at every level; for high *n* a smaller
    ``h`` is generally advisable to control truncation error.

    Args:
        f: Scalar function.
        x: Point at which to evaluate the derivative.
        h: Step size passed to each ``central_difference`` call.
        n: Order of the derivative. ``0`` returns ``f(x)``.

    Returns:
        The *n*-th derivative ``f^{(n)}(x)``.

    Raises:
        ValueError: If ``n`` is negative or ``h`` is not a positive finite number.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if not np.isfinite(h) or h <= 0:
        raise ValueError("h must be a positive finite number")
    if n == 0:
        return f(x)
    inner = lambda x: central_difference(f, x, h)
    for _ in range(n - 1):
        inner = lambda x, fn=inner: central_difference(fn, x, h)
    return inner(x)


def composite_trapezoidal_rule(
    f: Callable[[np.ndarray], np.ndarray],
    n: int,
    start: float = 0.0,
    end: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Approximate the cumulative integral of *f* on ``[start, end]`` using the composite trapezoidal rule.

    The interval ``[start, end]`` is divided into ``n`` equal sub-intervals of width
    ``h = (end - start) / n``.  For each sub-interval ``[x_i, x_{i+1}]`` the trapezoidal
    rule gives an area of ``0.5 * (f(x_i) + f(x_{i+1})) * h``.  These areas are then
    cumsum'd to produce an array ``F_num`` such that ``F_num[i] ≈ ∫_start^{x_i} f(t) dt``.

    Args:
        f: A vectorised function that accepts an ``np.ndarray`` and returns an
           ``np.ndarray`` of the same shape, e.g. ``lambda x: np.sin(x)``.
        n: Number of sub-intervals.  Must be a positive integer.
        start: Left endpoint of the integration interval.
        end: Right endpoint of the integration interval.

    Returns:
        A pair ``(x, F_num)`` where:
        - ``x`` is an ``np.ndarray`` of ``n+1`` grid points from ``start`` to ``end``.
        - ``F_num`` is an ``np.ndarray`` of the same length containing the cumulative
          trapezoidal approximation to ``∫_start^{t} f(s) ds`` at each grid point.
          ``F_num[0]`` is always ``0.0``.

    Raises:
        ValueError: If ``n`` is not a positive integer, or if ``start`` / ``end``
            are non-finite or ``start >= end``.
        ValueError: If ``f`` does not return an array of the same shape as its input.

    Example:
        >>> import numpy as np
        >>> x, F = composite_trapezoidal_rule(np.sin, n=10000, start=0.0, end=np.pi)
        >>> bool(np.isclose(F[-1], 2.0, atol=1e-7))  # ≈ ∫_0^π sin(t) dt = 2
        True
    """
    if isinstance(n, bool) or not isinstance(n, (int, np.integer)) or n <= 0:
        raise ValueError("n must be a positive integer")
    if not np.isfinite(start) or not np.isfinite(end) or start >= end:
        raise ValueError("start and end must be finite and satisfy start < end")

    # n 个子区间需要 n + 1 个端点；linspace 保证最后一个点恰好是 end。
    x = np.linspace(start, end, n + 1, dtype=float)
    h = (end - start) / n
    y = np.asarray(f(x), dtype=float)
    if y.shape != x.shape:
        raise ValueError("f must return one value for each grid point")

    # 每一项都是一个子区间上的梯形面积。
    segment_areas = 0.5 * (y[:-1] + y[1:]) * h

    # 累加局部面积即可得到 F_num(x_i) = int_start^{x_i} f(t) dt 的近似。
    cumulative_integral = np.empty_like(x)
    cumulative_integral[0] = 0.0
    cumulative_integral[1:] = np.cumsum(segment_areas)

    return x, cumulative_integral
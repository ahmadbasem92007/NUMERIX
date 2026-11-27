import sympy as sp
import math


def bisection(function, a, b, tolerance=0.0001, max_iterations=100):

    # Validate inputs
    try:
        a = float(a)
        b = float(b)
        tolerance = float(tolerance)

    except (ValueError, TypeError):
        raise ValueError("Invalid numerical inputs.")

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Interval values must be finite.")

    if a >= b:
        raise ValueError("a must be smaller than b.")

    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive and finite.")

    if (
        isinstance(max_iterations, bool)
        or not isinstance(max_iterations, int)
        or max_iterations <= 0
    ):
        raise ValueError("Maximum iterations must be a positive integer.")

    # Parse function
    x = sp.Symbol("x")

    try:
        f = sp.sympify(function)

        if not f.has(x) and not f.is_number:
            raise ValueError()

        if f.free_symbols - {x}:
            raise ValueError()

        f_numeric = sp.lambdify(x, f, "math")

    except Exception:
        raise ValueError("Invalid mathematical function.")

    # Evaluate function safely
    def evaluate(value):

        try:
            result = float(f_numeric(value))

            if not math.isfinite(result):
                raise ValueError()

            return result

        except Exception:
            raise ValueError(
                "Function cannot be evaluated in the selected interval."
            )

    fa = evaluate(a)
    fb = evaluate(b)

    # Check endpoint roots
    if fa == 0:
        return [{
            "iteration": 0,
            "a": a,
            "b": b,
            "c": a,
            "f(c)": fa,
            "error": 0.0
        }]

    if fb == 0:
        return [{
            "iteration": 0,
            "a": a,
            "b": b,
            "c": b,
            "f(c)": fb,
            "error": 0.0
        }]

    # Check sign change
    if fa * fb > 0:
        raise ValueError(
            "f(a) and f(b) must have opposite signs."
        )

    history = []

    # Bisection iterations
    for iteration in range(1, max_iterations + 1):

        c = (a + b) / 2
        fc = evaluate(c)

        error = abs(b - a) / 2

        history.append({
            "iteration": iteration,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "error": error
        })

        # Convergence condition
        if abs(fc) < tolerance or error < tolerance:
            break

        # Update interval
        if fa * fc < 0:
            b = c
            fb = fc

        else:
            a = c
            fa = fc

    return history
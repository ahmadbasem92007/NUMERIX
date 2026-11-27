import sympy as sp
import numpy as np


def false_position(function, a, b, tolerance=0.0001, max_iterations=100):

    # Validate numeric inputs
    try:
        a = float(a)
        b = float(b)
        tolerance = float(tolerance)
    except (ValueError, TypeError):
        raise ValueError("Interval and tolerance must be numeric.")

    if not np.isfinite(a) or not np.isfinite(b):
        raise ValueError("Interval values must be finite.")

    if a >= b:
        raise ValueError("a must be smaller than b.")

    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be a positive finite number.")

    if (
        not isinstance(max_iterations, (int, np.integer))
        or isinstance(max_iterations, (bool, np.bool_))
        or max_iterations <= 0
    ):
        raise ValueError("Maximum iterations must be a positive integer.")

    # Parse mathematical function
    x = sp.Symbol("x")

    try:
        f = sp.sympify(function)

        if f.free_symbols - {x}:
            raise ValueError("Function must contain only the variable x.")

        f_numeric = sp.lambdify(x, f, "numpy")

    except Exception as exc:
        raise ValueError("Invalid mathematical function.") from exc

    def evaluate(value):
        try:
            result = float(f_numeric(value))
        except Exception as exc:
            raise ValueError("Function cannot be evaluated at this point.") from exc

        if not np.isfinite(result):
            raise ValueError("Function returned an invalid numerical value.")

        return result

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
        raise ValueError("f(a) and f(b) must have opposite signs.")

    history = []
    previous_c = None

    # False Position Iteration
    for iteration in range(1, max_iterations + 1):

        denominator = fb - fa

        if abs(denominator) < 1e-12:
            raise ValueError("Division by zero in False Position method.")

        c = (a * fb - b * fa) / denominator
        fc = evaluate(c)

        if not np.isfinite(c):
            raise ValueError("Invalid numerical approximation.")

        error = (
            None if previous_c is None
            else abs(c - previous_c)
        )

        history.append({
            "iteration": iteration,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "error": error
        })

        # Convergence condition
        if abs(fc) < tolerance:
            break

        if error is not None and error < tolerance:
            break

        # Update interval
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

        previous_c = c

    return history
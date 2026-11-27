import numpy as np


# ==========================================
# MATRIX VALIDATION
# ==========================================

def validate_matrix(A, b):

    try:
        A = np.array(A, dtype=float)
        b = np.array(b, dtype=float)

    except (ValueError, TypeError):
        raise ValueError(
            "Matrix and vector must contain valid numbers."
        )

    if A.ndim != 2:
        raise ValueError("Matrix A must be two-dimensional.")

    if A.shape[0] != A.shape[1]:
        raise ValueError("Matrix A must be square.")

    if A.shape[0] == 0:
        raise ValueError("Matrix cannot be empty.")

    if b.ndim != 1:
        raise ValueError("Vector b must be one-dimensional.")

    if b.shape[0] != A.shape[0]:
        raise ValueError(
            "Vector b size must match matrix A."
        )

    if not np.all(np.isfinite(A)):
        raise ValueError(
            "Matrix A contains invalid values."
        )

    if not np.all(np.isfinite(b)):
        raise ValueError(
            "Vector b contains invalid values."
        )

    return A, b


# ==========================================
# INITIAL GUESS VALIDATION
# ==========================================

def validate_initial_guess(x0, n):

    try:
        x0 = np.array(x0, dtype=float)

    except (ValueError, TypeError):
        raise ValueError(
            "Initial guess must contain valid numbers."
        )

    if x0.ndim != 1 or x0.shape[0] != n:
        raise ValueError(
            f"Initial guess must contain exactly {n} values."
        )

    if not np.all(np.isfinite(x0)):
        raise ValueError(
            "Initial guess contains invalid values."
        )

    return x0


# ==========================================
# ITERATION VALIDATION
# ==========================================

def validate_iterations(tolerance, max_iterations):

    try:
        tolerance = float(tolerance)

    except (ValueError, TypeError):
        raise ValueError(
            "Tolerance must be a valid number."
        )

    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError(
            "Tolerance must be greater than zero."
        )

    if isinstance(max_iterations, bool):
        raise ValueError(
            "Maximum iterations must be a positive integer."
        )

    try:
        converted_iterations = int(max_iterations)

    except (ValueError, TypeError, OverflowError):
        raise ValueError(
            "Maximum iterations must be a positive integer."
        )

    if str(max_iterations).strip() != str(converted_iterations):
        raise ValueError(
            "Maximum iterations must be a whole number."
        )

    if converted_iterations <= 0:
        raise ValueError(
            "Maximum iterations must be greater than zero."
        )

    return tolerance, converted_iterations


# ==========================================
# INTERVAL VALIDATION
# ==========================================

def validate_interval(a, b):

    try:
        a = float(a)
        b = float(b)

    except (ValueError, TypeError):
        raise ValueError(
            "Interval bounds must be valid numbers."
        )

    if not np.isfinite(a) or not np.isfinite(b):
        raise ValueError(
            "Interval bounds must be finite."
        )

    if a >= b:
        raise ValueError(
            "Lower bound a must be smaller than upper bound b."
        )

    return a, b


# ==========================================
# DIAGONAL VALIDATION
# ==========================================

def validate_diagonal(A):

    A = np.array(A, dtype=float)

    if np.any(np.abs(np.diag(A)) < 1e-12):
        raise ValueError(
            "Diagonal elements cannot be zero."
        )

    return True


# ==========================================
# CONVERGENCE ANALYSIS
# ==========================================

def check_diagonal_dominance(A):

    A = np.array(A, dtype=float)

    diagonal = np.abs(np.diag(A))

    off_diagonal = np.sum(
        np.abs(A),
        axis=1
    ) - diagonal

    strictly_dominant = np.all(
        diagonal > off_diagonal
    )

    weakly_dominant = np.all(
        diagonal >= off_diagonal
    )

    if strictly_dominant:
        return {
            "status": "Strictly Diagonally Dominant",
            "likely_convergence": True,
            "message": (
                "The matrix is strictly diagonally dominant. "
                "This is a sufficient condition for convergence "
                "of Jacobi and Gauss-Seidel methods."
            )
        }

    if weakly_dominant:
        return {
            "status": "Weakly Diagonally Dominant",
            "likely_convergence": None,
            "message": (
                "The matrix is weakly diagonally dominant. "
                "Convergence is not guaranteed by this test alone."
            )
        }

    return {
        "status": "Not Diagonally Dominant",
        "likely_convergence": None,
        "message": (
            "Diagonal dominance is not satisfied. "
            "Convergence is not guaranteed by this test."
        )
    }


# ==========================================
# ROOT FUNCTION VALIDATION
# ==========================================

def validate_function_values(function, a, b):

    import sympy as sp
    import math

    x = sp.Symbol("x")

    try:
        expression = sp.sympify(function)

        f = sp.lambdify(
            x,
            expression,
            modules=["math"]
        )

        fa = float(f(a))
        fb = float(f(b))

    except Exception:
        raise ValueError(
            "Invalid function or undefined function value."
        )

    if not math.isfinite(fa) or not math.isfinite(fb):
        raise ValueError(
            "Function values must be finite."
        )

    if fa * fb > 0:
        raise ValueError(
            "f(a) and f(b) must have opposite signs."
        )

    return fa, fb
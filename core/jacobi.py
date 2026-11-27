import numpy as np


def jacobi(A, b, x0, tolerance=0.0001, max_iterations=100):

    # Convert inputs
    try:
        A = np.array(A, dtype=float)
        b = np.array(b, dtype=float)
        x = np.array(x0, dtype=float)

    except (ValueError, TypeError):
        raise ValueError("All inputs must be numeric.")

    # Validate dimensions
    if A.ndim != 2:
        raise ValueError("A must be a two-dimensional matrix.")

    if b.ndim != 1 or x.ndim != 1:
        raise ValueError("b and x0 must be one-dimensional vectors.")

    n = len(b)

    if n == 0:
        raise ValueError("Matrix cannot be empty.")

    if A.shape != (n, n) or x.shape != (n,):
        raise ValueError("Invalid matrix or vector dimensions.")

    # Validate finite values
    if not np.all(np.isfinite(A)):
        raise ValueError("Matrix contains invalid values.")

    if not np.all(np.isfinite(b)):
        raise ValueError("Vector b contains invalid values.")

    if not np.all(np.isfinite(x)):
        raise ValueError("Initial guess contains invalid values.")

    # Validate parameters
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be positive and finite.")

    if (
        isinstance(max_iterations, bool)
        or not isinstance(max_iterations, (int, np.integer))
        or max_iterations <= 0
    ):
        raise ValueError("Maximum iterations must be a positive integer.")

    # Check diagonal elements
    if np.any(np.abs(np.diag(A)) < 1e-12):
        raise ValueError("Diagonal elements cannot be zero.")

    # Initialize history
    history = []

    # Jacobi Iteration
    for iteration in range(1, max_iterations + 1):

        x_new = np.zeros(n)

        for i in range(n):

            summation = sum(
                A[i, j] * x[j]
                for j in range(n)
                if j != i
            )

            x_new[i] = (
                b[i] - summation
            ) / A[i, i]

        # Calculate absolute error
        error = np.max(np.abs(x_new - x))

        history.append({
            "iteration": iteration,
            "solution": x_new.copy(),
            "error": float(error)
        })

        x = x_new.copy()

        # Check convergence
        if error < tolerance:

            return (
                x,
                iteration,
                float(error),
                True,
                history
            )

    # Maximum iterations reached
    return (
        x,
        max_iterations,
        float(error),
        False,
        history
    )
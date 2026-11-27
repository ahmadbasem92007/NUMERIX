import numpy as np


def gauss_seidel(A, b, x0, tolerance=0.0001, max_iterations=100):

    # Convert inputs to NumPy arrays
    try:
        A = np.asarray(A, dtype=float)
        b = np.asarray(b, dtype=float)
        x = np.asarray(x0, dtype=float)
    except (ValueError, TypeError):
        raise ValueError("Inputs must contain valid numeric values.")

    # Validate dimensions
    if A.ndim != 2 or b.ndim != 1 or x.ndim != 1:
        raise ValueError("Invalid input dimensions.")

    n = len(b)

    if n == 0:
        raise ValueError("Matrix cannot be empty.")

    if A.shape != (n, n) or x.shape != (n,):
        raise ValueError("Invalid matrix or vector dimensions.")

    # Validate finite values
    if not (
        np.all(np.isfinite(A))
        and np.all(np.isfinite(b))
        and np.all(np.isfinite(x))
    ):
        raise ValueError("Inputs must contain finite values.")

    # Validate tolerance
    if not np.isscalar(tolerance) or not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Tolerance must be a positive finite number.")

    # Validate maximum iterations
    if (
        not isinstance(max_iterations, (int, np.integer))
        or isinstance(max_iterations, (bool, np.bool_))
        or max_iterations <= 0
    ):
        raise ValueError("Maximum iterations must be a positive integer.")

    # Check diagonal elements
    if np.any(np.abs(np.diag(A)) < 1e-12):
        raise ValueError("Diagonal elements cannot be zero.")

    history = []

    # Gauss-Seidel Iteration
    for iteration in range(1, max_iterations + 1):

        x_old = x.copy()

        for i in range(n):

            summation = sum(
                A[i, j] * x[j]
                for j in range(n)
                if j != i
            )

            x[i] = (b[i] - summation) / A[i, i]

        # Calculate error
        error = np.max(np.abs(x - x_old))

        if not np.isfinite(error) or not np.all(np.isfinite(x)):
            raise ValueError("Numerical instability detected.")

        # Save iteration
        history.append({
            "iteration": iteration,
            "solution": x.copy(),
            "error": error
        })

        # Check convergence
        if error < tolerance:
            return x, iteration, error, True, history

    return x, max_iterations, error, False, history
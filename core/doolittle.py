import numpy as np


def doolittle(A, b):

    # Convert inputs to NumPy arrays
    try:
        A = np.array(A, dtype=float)
        b = np.array(b, dtype=float)

    except (ValueError, TypeError):
        raise ValueError(
            "Matrix and vector must contain valid numeric values."
        )

    # Validate dimensions
    if A.ndim != 2:
        raise ValueError("A must be a two-dimensional matrix.")

    if b.ndim != 1:
        raise ValueError("b must be a one-dimensional vector.")

    n = len(b)

    if n == 0:
        raise ValueError("Matrix cannot be empty.")

    if A.shape != (n, n):
        raise ValueError(
            "Matrix must be square and match the vector size."
        )

    # Validate finite values
    if not np.all(np.isfinite(A)):
        raise ValueError("Matrix contains invalid values.")

    if not np.all(np.isfinite(b)):
        raise ValueError("Vector contains invalid values.")

    # Initialize L and U
    L = np.eye(n)
    U = np.zeros((n, n))

    # LU Decomposition
    for i in range(n):

        # Calculate U
        for k in range(i, n):

            U[i, k] = A[i, k] - sum(
                L[i, j] * U[j, k]
                for j in range(i)
            )

        # Check pivot
        if abs(U[i, i]) < 1e-12:
            raise ValueError(
                "Zero or near-zero pivot encountered. "
                "This implementation does not use pivoting."
            )

        # Calculate L
        for k in range(i + 1, n):

            L[k, i] = (
                A[k, i] - sum(
                    L[k, j] * U[j, i]
                    for j in range(i)
                )
            ) / U[i, i]

    # Forward Substitution: Ly = b
    y = np.zeros(n)

    for i in range(n):

        y[i] = b[i] - sum(
            L[i, j] * y[j]
            for j in range(i)
        )

    # Backward Substitution: Ux = y
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):

        x[i] = (
            y[i] - sum(
                U[i, j] * x[j]
                for j in range(i + 1, n)
            )
        ) / U[i, i]

    return L, U, x

import numpy as np


def calculate_residual(A, b, x):
    """
    Calculate residual error for a linear system Ax = b.
    """

    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    x = np.array(x, dtype=float)

    # Validate dimensions
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("Matrix A must be square.")

    n = A.shape[0]

    if b.shape != (n,) or x.shape != (n,):
        raise ValueError("Invalid dimensions for b or x.")

    # Validate numerical values
    if not (
        np.all(np.isfinite(A))
        and np.all(np.isfinite(b))
        and np.all(np.isfinite(x))
    ):
        raise ValueError("All values must be finite numbers.")

    # Calculate residual vector
    residual_vector = b - (A @ x)

    # Absolute residual using infinity norm
    absolute_residual = float(np.linalg.norm(residual_vector, ord=np.inf))

    # Calculate relative residual
    denominator = (
        np.linalg.norm(A, ord=np.inf) * np.linalg.norm(x, ord=np.inf)
        + np.linalg.norm(b, ord=np.inf)
    )

    if denominator == 0:
        relative_residual = absolute_residual
    else:
        relative_residual = absolute_residual / denominator

    # Evaluate numerical quality
    if relative_residual <= 1e-10:
        quality = "Excellent"
    elif relative_residual <= 1e-6:
        quality = "Very Good"
    elif relative_residual <= 1e-3:
        quality = "Acceptable"
    else:
        quality = "High Residual Error"

    return {
        "residual_vector": residual_vector.tolist(),
        "absolute_residual": absolute_residual,
        "relative_residual": float(relative_residual),
        "quality": quality
    }
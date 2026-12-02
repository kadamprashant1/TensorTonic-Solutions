import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    x_arr = np.asarray(X, dtype=float)
    mean = np.mean(x_arr, axis=axis, keepdims=True)
    std = np.std(x_arr, axis=axis, keepdims=True)
    z_score = (x_arr - mean)/np.maximum(std, eps)
    return z_score

    ''' • axis: Chooses which way to calculate (0 = down each column, 1 = across each row, None = the whole table at once).
        • keepdims=True: Keeps the calculated result in the same grid layout as the original data so Python can subtract and divide numbers cleanly without size mismatch errors.
        • eps (Epsilon): A tiny backup number (like 0.000000000001) used when a column has identical numbers, preventing the code from dividing by zero and producing broken NaN results.'''
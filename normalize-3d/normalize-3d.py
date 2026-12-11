import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    v_ = np.asarray(v)
    v_sum = np.sum(v_ ** 2, axis=-1, keepdims=True)
    v_sqr = np.sqrt(v_sum)
    ans = np.where(v_sqr == 0, 0.0, v_ / v_sqr)
    return ans
'''
    optimized
    v_ = np.asarray(v, dtype=float)
    norm = np.linalg.norm(v_)  # Equivalent to np.sqrt(np.sum(v_ ** 2))
    if norm == 0:
        return v_
    return v_ / norm
'''
    
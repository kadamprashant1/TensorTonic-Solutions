import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    if not y_train:
        return np.array([])
    
    values, first_indices, counts = np.unique(
      y_train, return_index=True, return_counts=True
    )
    # Sort by highest count first, then lowest first_index to break ties
    best_idx = np.lexsort((first_indices, -counts))[0]
    
    return np.full(shape=len(X_test), fill_value=values[best_idx], dtype=int)
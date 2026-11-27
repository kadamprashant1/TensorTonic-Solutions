def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    if k <= 0:
        return [0.0, 0.0]
    
    # Take the top k recommendations and deduplicate while preserving uniqueness
    top_k = set(recommended[:k])
    relevant_set = set(relevant)
    
    # Count how many unique top-k items are in the relevant set
    hits = len(top_k & relevant_set)
    
    precision = hits / k
    recall = hits / len(relevant_set) if relevant_set else 0.0
    
    return [float(precision), float(recall)]
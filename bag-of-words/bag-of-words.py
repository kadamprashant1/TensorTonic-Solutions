import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    dic = {}
    for i in tokens:
        if i in dic:
            dic[i] += 1
        else:
            dic[i] = 1
    ans = []
    for i in vocab:
        ans.append(dic.get(i, 0))
    return np.asarray(ans, dtype=int)

''' better:
    counts = Counter(tokens)
    return np.array([counts[word] for word in vocab], dtype=int)
'''
''' fast
    if not vocab:
        return np.array([], dtype=int)
    
    vocab_arr = np.asarray(vocab)
    sorter = np.argsort(vocab_arr)
    sorted_vocab = vocab_arr[sorter]
    
    # Find where each token belongs in the sorted vocabulary
    idx = np.searchsorted(sorted_vocab, tokens)
    
    # Filter out tokens that are not in vocab
    valid = (idx < len(sorted_vocab)) & (sorted_vocab[idx] == np.asarray(tokens))
    
    # Count occurrences and map back to original vocab order
    sorted_counts = np.bincount(idx[valid], minlength=len(vocab))
    counts = np.empty_like(sorted_counts)
    counts[sorter] = sorted_counts
    return counts
'''
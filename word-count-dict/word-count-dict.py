def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    dic = {}
    for li in sentences:
        for i in li:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] += 1
    return dic
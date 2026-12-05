def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    dic = {}
    for i in values:
        if i in dic:
            dic[i] += 1
        else:
            dic[i] =1
    ans = []
    size = len(values)
    for i in values:
        ans.append(dic[i] / size)
    return ans
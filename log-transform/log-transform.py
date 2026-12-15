import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    ans = []
    for i in values:
        ans.append(math.log(1 + i))
    return ans
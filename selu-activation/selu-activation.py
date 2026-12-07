import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    scale = 1.0507
    alpha = 1.6733

    result = []
    for v in x:
        if v > 0:
            result.append(round(scale * v, 4))
        else:
            result.append(round(scale * alpha * (math.exp(v) - 1), 4))
    return result
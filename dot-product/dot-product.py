import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    ''' optimal way is
        return float(np.dot(x,y))
    '''
    x_ = np.asarray(x)
    y_ = np.asarray(y)
    ans= np.sum( x_ * y_)
    return float(ans)
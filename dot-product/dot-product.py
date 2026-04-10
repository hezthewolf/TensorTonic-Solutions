import numpy as np

def dot_product(x, y):
    """
    Compute the dot product of two 1D arrays x and y.
    Must return a float.
    """
    # Write code here
    if len(x) != len(y):
        raise ValueError(f"The arrays have mismatched lengths!")
        
    my_x = np.array(x)
    my_y = np.array(y)

    return np.dot(my_x, my_y)
    pass
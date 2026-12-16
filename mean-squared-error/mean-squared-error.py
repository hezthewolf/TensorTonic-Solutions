import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    m = len(y_pred)
    error = 0
    for i in range(m):
        error += (y_pred[i] - y_true[i]) ** 2
        
    total_error = 1 / (m) * error

    return total_error
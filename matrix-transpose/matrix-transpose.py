import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    cols = len(A[0])
    rows = len(A)
    new_arr = []

    for i in range(cols):
        sub_arr = []
        for j in range(rows):
            sub_arr.append(A[j][i])
        new_arr.append(sub_arr)

    result = np.array(new_arr)
    return result
    
    pass

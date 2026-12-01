import numpy as np

def matrix_dot_vector(a,b):
    a = np.array(a)
    b = np.array(b)

    if a.shape[1] != len(b):
        return -1
    
    return np.dot(a,b).tolist()
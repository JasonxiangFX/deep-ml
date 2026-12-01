import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    if mode == 'column':
        axis = 0
    if mode == 'row':
        axis = 1

    return np.mean(matrix, axis = axis)
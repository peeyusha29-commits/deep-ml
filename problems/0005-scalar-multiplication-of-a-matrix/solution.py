 

import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:

    k = []

    for i, data in enumerate(matrix):
        data = scalar * np.array(data)
        k.append(data.tolist())

    return k

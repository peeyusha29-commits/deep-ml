import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    

    k = (new_shape[0]*new_shape[1])
    count = sum(len(row)for row in a)
    m = []
    if(k == count):

        reshaped_matrix = np.reshape(a,(new_shape[0],new_shape[1]))
        return reshaped_matrix
    else:
        return m    
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    
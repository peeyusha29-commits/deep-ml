import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    matrix = np.array(X)
   
    m,n = matrix.shape
    k = np.transpose(matrix)
    m = np.linalg.inv(np.dot(k,matrix))
    l = np.dot(m,k)
    theta = np.dot(l,y)


    return theta
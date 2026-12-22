import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """
    #y = y.reshape(-1,1)
    m,n = X.shape
    y1 = np.empty((m,))

    for i in range(n_iter):
            j = i%m
            x_1 = X[j:j+1]
            y_1 = y[j:j+1]
    
            y1 = np.dot(x_1,weights)
            error = y1 - y_1
            loss_gradient = (2*np.dot(np.transpose(x_1),error))

            weights = (weights - learning_rate*loss_gradient)
    result = weights.flatten().tolist()
   
   

    return result

    pass








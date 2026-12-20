import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
    m, n = X.shape
    y = y.reshape(-1, 1)  # Ensure y is a column vector
    theta = np.zeros((n, 1)) 
    y1 = np.empty((m,1))
     # Initialize weights to zeros
    for i in range(iterations):
        y1 = np.dot(X,theta) 
        # define loss fx:
        loss = y1 -y

        loss_gradient = (1/m)*np.dot(np.transpose(X),loss)

        theta = theta - alpha*(loss_gradient)

    return theta.flatten()  

    # Your code here: implement gradient descent

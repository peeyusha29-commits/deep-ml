import numpy as np

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
    """
    Implements binary classification prediction using Logistic Regression.

    Args:
        X: Input feature matrix (shape: N x D)
        weights: Model weights (shape: D)
        bias: Model bias

    Returns:
        Binary predictions (0 or 1)
    """
    answer= []
    for i , data in enumerate(X):
        z = np.dot(data,weights)+bias
        sigmoid = 1/(1+ np.exp(-z))
        if(sigmoid>=0.5):
            answer.append(1)
        else:
            answer.append(0) 

    return answer           






    # Your code here
    pass
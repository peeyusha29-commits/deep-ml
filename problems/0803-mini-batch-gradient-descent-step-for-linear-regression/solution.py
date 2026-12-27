import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray,
                       bias: float, batch_indices: list, lr: float) -> np.ndarray:

    # Select mini-batch
    X_batch = X[batch_indices]
    y_batch = y[batch_indices]

    m = len(batch_indices)

    # Predictions
    y_pred = np.dot(X_batch, weights) + bias

    # Calculate error
    error = y_pred - y_batch

    # Calculate gradients
    dw = (2/m) * np.dot(X_batch.T, error)
    db = (2/m) * np.sum(error)

    # Update weights and bias
    updated_weights = weights - lr * dw
    updated_bias = bias - lr * db

    # Return weights followed by bias
    return np.append(updated_weights, updated_bias)
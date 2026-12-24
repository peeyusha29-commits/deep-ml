
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    SSE = np.sum(np.square(y_true - y_pred))
    mean = np.mean(y_true)
    SST = np.sum(np.square(y_true - mean))
    r_squared = 1 - (SSE/SST)

    return r_squared
    pass

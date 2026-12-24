import numpy as np

def rmse(y_true, y_pred):

    if(y_true.shape == y_pred.shape and y_pred.size !=0 ):
        o = y_true.size
        rmse_res1 = (np.sum(np.square(y_true - y_pred)))/o
        rmse_res = np.sqrt(rmse_res1)
        return round(rmse_res,3)

    else:
        raise ValueError
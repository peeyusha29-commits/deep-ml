import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    
    if(norm_type == "l1"):
        arr = arr.flatten()
        l1_res = 0
        for i in arr:
            if(i<0):
                i = -i
            l1_res = l1_res+i
        return l1_res

    elif(norm_type == "l2"):
        arr = arr.flatten()
        l2_res = 0
        for i in arr:
            l2_res = l2_res+ np.square(i)
        return np.sqrt(l2_res)

    elif(norm_type == "linf"):
        arr = arr.flatten()
        k = np.max(np.abs(arr))  
        return k

    elif(norm_type == "frobenius"): 
        if(arr.ndim ==2):
            return np.sqrt(np.sum(np.square(arr)))
        else:
            raise ValueError("not a 2d array") 


    # Your code here
    pass

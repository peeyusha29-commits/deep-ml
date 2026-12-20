import numpy as np
def min_max(x: list[float]) -> list[float]:

    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    x1 = np.array(x)
    liist = []
    for data in x:
        dataz = (data - np.min(x1))/(np.max(x1)-np.min(x1))
        liist.append(dataz)
    return liist


    
    # Your code here
    pass
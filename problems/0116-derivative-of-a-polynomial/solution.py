import numpy as np
def poly_term_derivative(c: float, x: float, n: float) -> float:
    p = np.power(x,n-1)
    m = c*n
    return float(p*m)
    # Your code here
    pass
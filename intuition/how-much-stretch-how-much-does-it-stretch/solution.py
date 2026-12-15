import numpy as np
def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
     r = np.linalg.det(matrix)
     if np.isclose(r,1):
        return r
     else:
        p = r
        return p



     

pass

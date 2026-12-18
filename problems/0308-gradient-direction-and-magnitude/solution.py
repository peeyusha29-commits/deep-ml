import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    magnitude = np.sqrt(np.sum(np.square(gradient)))
    k = []
    for i in gradient:
        l = i/magnitude
        k.append(l)
    m = []
    for j in k:
        o = -j
        m.append(o)

    if (magnitude == 0):
        return {
        "magnitude": 0.0,
        "direction": [0.0]*len(gradient),
        "descent_direction": [0.0]*len(gradient)
        } 




    return {
        "magnitude": float(magnitude),
        "direction": k,
        "descent_direction": m
        }
    pass
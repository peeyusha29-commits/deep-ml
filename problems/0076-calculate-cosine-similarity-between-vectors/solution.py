import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    dot = np.dot(v1,v2)
    v1_mag = np.sqrt(np.sum(np.square(v1)))
    v2_mag = np.sqrt(np.sum(np.square(v2)))
    cosine_answer = dot/(v1_mag*v2_mag)
    return cosine_answer
pass
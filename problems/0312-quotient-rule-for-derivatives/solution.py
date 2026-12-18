import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    l1 = len(g_coeffs)
    g = 0
    
    for i,coeffs in enumerate( g_coeffs):
        g+= (coeffs*(np.power(x,l1-1-i)))

    l2 = len(h_coeffs)
    h = 0
    for j,coeffs in enumerate(h_coeffs):
        h+= coeffs*(np.power(x,l2-1-j))

    g_dash = np.polyval(np.polyder(g_coeffs),x)      
    h_dash = np.polyval(np.polyder(h_coeffs),x)
    
    answer = g_dash*h - h_dash*g
    fin_ans = answer/np.square(h)

    return fin_ans

    # Your code here
    pass
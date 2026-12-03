def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    
    for _ in range(steps):
        gd = 2*a *x0 + b 
        x0 = x0- gd*lr

    return float(x0)
    
import numpy as np

def robust_values(x):
    mean = np.mean(x)
    std = np.std(x,ddof=0)
    boolean_mask = (mean - std <= x) & (x <= mean + std)
    return x[boolean_mask]
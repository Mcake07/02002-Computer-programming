import numpy as np

def weighted_average(x):
    mu = 1/(len(x)) * sum(x)
    sigma = 0
    for i in range(len(x)): sigma += (x[i] - mu)**2
    sigma = (1/len(x) * sigma) ** (1/2)
    w = []
    for i in range(len(x)): w.append(np.exp((-(x[i] - mu)**2) / (2*sigma**2)))
    a1, a2 = 0,0
    for i in range(len(x)): 
        a1 += w[i] * x[i]
        a2 += w[i]
    a = a1/a2
    return a
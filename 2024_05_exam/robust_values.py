import numpy as np

def robust_values(x):
    mu = 1/len(x) * sum(x)
    temp = 0
    for i in range(len(x)):
        temp += (x[i] - mu)**2
    sigma = (1/len(x) * temp) ** (1/2)
    output = []
    for i in range(len(x)):
        if mu - sigma <= x[i] and x[i] <= mu + sigma: output.append(x[i])
    return output
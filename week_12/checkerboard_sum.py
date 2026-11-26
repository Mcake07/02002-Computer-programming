import numpy as np

def checkerboard_sum(A):
    a = A[0::2,0::2]
    b = A[1::2,1::2]
    return np.sum(a) + np.sum(b)

# A = np.array([[ 1.42,  4.0,  55.56, 63.0],
#               [ 2.22,  2.22, 33.73, 40.11],
#               [12.1,  17.24, 18.0,  33.5],
#               [21.15, 14.76, 17.3,  22.1],
#               [ 5.34,  6.0,   9.8,   8.18]])

# print(checkerboard_sum(A))
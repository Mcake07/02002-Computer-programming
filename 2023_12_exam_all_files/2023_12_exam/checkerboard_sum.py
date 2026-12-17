import numpy as np

def checkerboard_sum(A):
    temp1, temp2 = A[::2,::2], A[1::2,1::2]
    return temp1.sum() + temp2.sum()
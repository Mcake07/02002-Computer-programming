import numpy as np

def cpr_check(array):
    control_number = np.array([4,3,2,7,6,5,4,3,2,1])
    product = array * control_number
    theSum = sum(product)
    return  theSum % 11 == 0

print(cpr_check(np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1])))
print(cpr_check(np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 8])))
print(cpr_check(np.array([1, 0, 0, 9, 7, 8, 5, 2, 4, 4])))
print(cpr_check(np.array([1, 2, 1, 2, 0, 2, 3, 7, 1, 0])))
print(cpr_check(np.array([0, 2, 0, 3, 9, 9, 3, 2, 1, 8])))
print(cpr_check(np.array([3, 1, 0, 5, 0, 6, 5, 2, 8, 0])))
print(cpr_check(np.array([1, 1, 1, 1, 1, 1, 1, 1, 5, 0])))
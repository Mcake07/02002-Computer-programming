import numpy as np

def count_number(array, integer):
    bool_array = array == integer
    return np.sum(bool_array)
def array_frequencies(array):
    output = np.zeros(10, dtype=int)
    for i in range(10):
        temp = array == i
        output[i] = count_number(array=array, integer=i)
    return output


array = np.array([3, 5, 2, 3, 3, 5, 6, 9])
print(array_frequencies(array=array))
import math
from sequence_difference import sequence_difference

a = [1.2, 2.4, 3.6]
b = [4.2, 0.2, 6.6]
returned = sequence_difference(a, b)
expected = 8.2

if not math.isclose(returned, expected):
    print('Test for task 4 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 4 passed')

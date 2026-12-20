import math
from hour_point_distance import hour_point_distance

returned = hour_point_distance(7, 3)
expected = 1.7320508075688772

if not math.isclose(returned, expected):
    print('Test for task 5 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 5 passed')

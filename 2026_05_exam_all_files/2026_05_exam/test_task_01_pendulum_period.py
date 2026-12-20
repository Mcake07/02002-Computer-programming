import math
from pendulum_period import pendulum_period

returned = pendulum_period(1.5)
expected = 2.456919878869914

if not math.isclose(returned, expected):
    print('Test for task 1 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 1 passed')

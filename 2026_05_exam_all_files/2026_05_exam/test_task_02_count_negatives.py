from count_negatives import count_negatives

returned = count_negatives([3, 8, -2, 0, -10, 17, -1, -1, -2])
expected = 5

if returned != expected:
    print('Test for task 2 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 2 passed')

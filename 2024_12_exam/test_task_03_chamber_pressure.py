from chamber_pressure import chamber_pressure

returned = chamber_pressure(20.0, 120.0, 105.0, 0.1)
expected = 19

if returned != expected:
    print('Test for task 3 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 3 passed')

from password_analysis import password_analysis

returned = password_analysis("PASS123word")
expected = (8, 3)

if returned != expected:
    print('Test for task 7 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 7 passed')

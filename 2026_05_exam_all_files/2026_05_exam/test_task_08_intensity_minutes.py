import os

path = 'files/activities_1.txt'
if not os.path.isfile(path):
    print('Test for task 8 failed because path could not be found.')
    print('This does not indicate anything about the correctness of your code.')
    print('Please open the correct folder in VSCode (as described under `Solving Exam Tasks` in the pdf), or modify the path above.')
    exit(1)

from intensity_minutes import intensity_minutes

returned = intensity_minutes(path)
expected = 86

if returned != expected:
    print('Test for task 8 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 8 passed')

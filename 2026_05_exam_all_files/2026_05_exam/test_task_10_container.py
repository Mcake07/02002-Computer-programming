from container import Container

container = Container(10)
returned1 = str(container)
expected1 = 'Container: 0/10'
returned2 = container.fill(7)
expected2 = 7
returned3 = str(container)
expected3 = 'Container: 7/10'
returned4 = container.fill(5)
expected4 = 3
returned5 = str(container)
expected5 = 'Container: 10/10'
returned6 = container.remove(14)
expected6 = 10
returned7 = str(container)
expected7 = 'Container: 0/10'

if returned1 != expected1:
    print('Test for task 10 failed because returned1 was:')
    print(repr(returned1))
    print('instead of:')
    print(repr(expected1))
elif returned2 != expected2:
    print('Test for task 10 failed because returned2 was:')
    print(repr(returned2))
    print('instead of:')
    print(repr(expected2))
elif returned3 != expected3:
    print('Test for task 10 failed because returned3 was:')
    print(repr(returned3))
    print('instead of:')
    print(repr(expected3))
elif returned4 != expected4:
    print('Test for task 10 failed because returned4 was:')
    print(repr(returned4))
    print('instead of:')
    print(repr(expected4))
elif returned5 != expected5:
    print('Test for task 10 failed because returned5 was:')
    print(repr(returned5))
    print('instead of:')
    print(repr(expected5))
elif returned6 != expected6:
    print('Test for task 10 failed because returned6 was:')
    print(repr(returned6))
    print('instead of:')
    print(repr(expected6))
elif returned7 != expected7:
    print('Test for task 10 failed because returned7 was:')
    print(repr(returned7))
    print('instead of:')
    print(repr(expected7))
else:
    print('Test for task 10 passed')

from card_player import CardPlayer

player = CardPlayer([42, 30, 50])
returned1 = player.play(35)
expected1 = 77
returned2 = player.play(61)
expected2 = 77
returned3 = player.play(10)
expected3 = 137

if returned1 != expected1:
    print('Test for task 9 failed because returned1 was:')
    print(repr(returned1))
    print('instead of:')
    print(repr(expected1))
elif returned2 != expected2:
    print('Test for task 9 failed because returned2 was:')
    print(repr(returned2))
    print('instead of:')
    print(repr(expected2))
elif returned3 != expected3:
    print('Test for task 9 failed because returned3 was:')
    print(repr(returned3))
    print('instead of:')
    print(repr(expected3))
else:
    print('Test for task 9 passed')

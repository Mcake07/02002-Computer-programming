from most_vowels import most_vowels

returned = most_vowels("Programming requires patience and dedication.")
expected = "dedication."

if returned != expected:
    print('Test for Most Vowels failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for Most Vowels passed')
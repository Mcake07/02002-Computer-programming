from phonebook_merge import phonebook_merge

phonebook = {'Liv': ['55511112', '18777890'],
             'Mads': ['27274445', '48533336'],
             'Steve': ['45455555', '25455525']}
second_phonebook = {'Anna': ['89577772'],
                    'Steve': ['25257755', '25455525'],
                    'Mads': ['48533336', '27274445']}
phonebook_merge(phonebook, second_phonebook)
expected = {'Liv': ['55511112', '18777890'],
            'Mads': ['27274445', '48533336'],
            'Steve': ['45455555', '25455525', '25257755'],
            'Anna': ['89577772']}

if phonebook != expected:
    print('Test for Phonebook Merge failed because phonebook was:')
    print(repr(phonebook))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for Phonebook Merge passed')
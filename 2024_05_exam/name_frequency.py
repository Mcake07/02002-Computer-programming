def name_frequency(names):
    counter = {}
    for fullName in names:
        temp = fullName.split(' ')
        firstName = temp[0]
        if firstName in counter: counter[firstName] += 1
        else: counter[firstName] = 1
    return counter
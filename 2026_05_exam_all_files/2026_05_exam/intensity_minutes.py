def intensity_minutes(filename):
    with open(filename) as f:
        content = f.read().splitlines()
    numbers = []
    for i in range(len(content)):
        temp1 = content[i].split()
        temp2 = []
        for j in range(len(temp1)):
            temp2.append(int(temp1[j]))
        numbers.append(temp2)
    out = 0
    for line in numbers:
        if line[1] == 1: continue
        elif line[1] == 2: out += line[0]
        elif line[1] == 3: out += line[0] * 2
    return out
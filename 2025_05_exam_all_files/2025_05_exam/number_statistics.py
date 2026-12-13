def number_statistics(filename, number):
    with open(filename) as f:
        lines = f.read()
    lines = lines.splitlines()
    counter = []
    for i in range(len(lines)):
        line = lines[i]
        temp = line.split(' ')
        temp_count = 0
        for j in range(len(temp)):
            temp[j] = int(temp[j])
            if temp[j] == number: temp_count += 1
        counter.append(temp_count)
    return counter
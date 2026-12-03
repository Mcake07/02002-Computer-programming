def lines_containing(filename, target):
    with open(filename) as f:
        content = f.read()
    count = 0
    for line in content:
        # count += target in line # 0 eller 1 - bool
        if target in line:
            count += 1
    return count
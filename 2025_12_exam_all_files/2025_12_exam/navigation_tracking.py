def navigation_tracking(instructions):
    visited = []
    output = [instructions[0]]
    i = instructions[0]

    while not i in visited:
        visited.append(i)
        output.append(instructions[i])

        i += instructions[i]
        i %= len(instructions)

    return output
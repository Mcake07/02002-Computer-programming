def sequence_difference(a, b):
    d = 0
    for i in range(len(a)):
        d += abs(a[i] - b[i])
    return d
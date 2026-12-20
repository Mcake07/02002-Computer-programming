def count_negatives(values):
    n = 0
    for value in values:
        if value < 0: n += 1
    return n
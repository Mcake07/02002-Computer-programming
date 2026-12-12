def parallel_resistors(resistances):
    R1 = 0
    for i in range(len(resistances)):
        R1 += 1 / resistances[i]
    return 1/R1
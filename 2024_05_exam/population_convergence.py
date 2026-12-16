def population_convergence(N0, r):
    Nt, K, t = N0, 10, 0
    while not (Nt > 9.9 and Nt < 10.1):
        t += 1
        Nt += r * (1 - Nt/K)*Nt
    return t
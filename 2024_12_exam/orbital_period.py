import math

def orbital_period(a, M):
    G = 6.6743E-11
    T2 = (4 * math.pi**2) / (G * M) * (a**3)
    return math.sqrt(T2)
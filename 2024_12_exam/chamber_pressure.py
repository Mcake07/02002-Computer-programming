def chamber_pressure(P0, Pmax, Pcrit, k):
    P = P0
    hour = 0
    while P < Pcrit:
        P += k * (Pmax - P)
        hour += 1
    return hour
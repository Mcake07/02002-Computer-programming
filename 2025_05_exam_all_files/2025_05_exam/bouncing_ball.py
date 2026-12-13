def bouncing_ball(h0):
    h = h0
    i = 0
    while h >= 1:
        h = 2/3 * h
        i += 1
    return i
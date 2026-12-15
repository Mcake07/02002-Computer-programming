def reservoir_levels(levels):
    lows = []
    for i in range(len(levels)):
        if i == 0: continue
        if levels[i-1] - levels[i] > 150: lows.append(i)
    return lows
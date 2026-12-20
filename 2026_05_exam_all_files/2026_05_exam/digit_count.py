def digit_count(N, d):
    row = range(1,N+1)
    counter = 0
    if d > 9 or d < 0: raise ValueError(f'Value {d} is not within program parameters (more than one digit or negative)')
    d = str(d)
    for n in row:
        n = str(n)
        if len(n) > 1:
            for i in range(len(n)):
                if n[i] == d: counter += 1
        else:
            if n == d: counter += 1
    return counter
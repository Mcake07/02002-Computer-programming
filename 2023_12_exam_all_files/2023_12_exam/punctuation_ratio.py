def punctuation_ratio(text):
    temp = text.split()
    n_with, n_without = 0,0
    for i in range(len(temp)):
        if i == 0: continue
        word = temp[i]
        if word == 'and':
            if temp[i-1][-1] == ',': n_with += 1
            else: n_without += 1
    if n_with == 0 or n_without == 0: return 0
    else: return n_with/n_without
def special_occurrence(sequence):
    if len(sequence) <= 1: return -1
    for i in range(len(sequence)):
        if i == len(sequence) or i == 1-len(sequence): return -1
        if sequence[i] == 5:
            if (sequence[i+1] != 7 and sequence[i+2] == 7) or (sequence[i+1] == 7 and sequence[i+2] != 7):
                return i
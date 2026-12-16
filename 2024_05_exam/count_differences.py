def count_differences(filename1, filename2):
    with open(filename1) as f:
        c1 = f.read()
    with open(filename2) as g:
        c2 = g.read()
    experiment_1, experiment_2 = c1.split(', '), c2.split(', ')
    if len(experiment_1) != len(experiment_2): return -1
    counter = 0
    for i in range(len(experiment_1)):
        experiment_1[i], experiment_2[i] = int(experiment_1[i]), int(experiment_2[i])
        if experiment_1[i] != experiment_2[i]: counter += 1
    return counter
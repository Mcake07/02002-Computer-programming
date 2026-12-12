import numpy as np

def odd_means(M):
    mean_list = []
    for cols_odd in range(0,np.shape(M)[1],2): mean_list.append(np.mean(M[:,cols_odd]))
    return np.array(mean_list)
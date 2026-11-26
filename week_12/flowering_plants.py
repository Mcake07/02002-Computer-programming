import numpy as np

def flowering_plants(G, m):
    return sum(((G[:,0] <= m) & (G[:,1] >= m)) | ((G[:,0] > G[:,1]) & ((m >= G[:,0]) | (m <= G[:,1]))) | ((G[:,0] == 0) & (G[:,0] == 0)))

print(flowering_plants(np.array([[5,9],[9,11],[12,6],[0,0]]),6))
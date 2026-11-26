import numpy as np
import matplotlib.pyplot as plt

def smooth_curve(P, alpha):
    n = np.shape(P)[1]
    s_1 = P*(1-alpha)
    indexes = np.arange(n)
    print(P)
    s_2 = P[:,(indexes+1)%n]
    s_3 = P[:,(indexes-1)%n]
    print(s_2)
    S = s_1 + alpha*(s_2+s_3)/2
    return S
P = np.array([
        [24, 40, 36, 44, 28, 18, 12, 0,  8,  4],
        [12, 16,  8,  4,  0,  4,  0, 4, 12, 16]
    ])

n = len(P[0,:]) #de to N er ens

n = np.shape(P)[1] #2,10

alpha = 0.7 #smoothness

indexes = np.arange(n+1)%n

S=smooth_curve(P,alpha=alpha)


plt.plot(P[0,indexes],P[1,indexes], label='Original curve')
plt.plot(S[0,indexes],S[1,indexes], label='Smoothed curve')
plt.legend(loc='upper left')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Original curve vs smoothed curve')
plt.show()
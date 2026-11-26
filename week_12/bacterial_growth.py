import numpy as np
import matplotlib.pyplot as plt

data = np.load(r'week_12\bacteria.npy')

time = np.linspace(0,120,np.shape(data)[1])

mean = np.zeros(np.shape(data[1,:]))
std = np.zeros(np.shape(data[1,:]))
r_lower = np.zeros(np.shape(data[1,:]))
r_upper = np.zeros(np.shape(data[1,:]))

for i in range(np.shape(data)[1]):
    mean[i] = np.mean(data[:,i])
    std[i] = np.std(data[:,i])
    r_lower[i] = mean[i] - 2 * std[i]
    r_upper[i] = mean[i] + 2 * std[i]

for i in range(np.shape(data)[0]):
    plt.plot(time, data[i])

plt.plot(time,mean, 'k-', label='Mean')
plt.plot(time,r_lower, 'b--', label='Lower range')
plt.plot(time,r_upper, 'r--', label='Upper range')
plt.xlabel('Time in minutes')
plt.legend()
plt.show()
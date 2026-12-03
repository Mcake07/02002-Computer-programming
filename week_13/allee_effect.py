import matplotlib.pyplot as plt
import numpy as np

class AlleeEffect:

    def __init__(self, r, K, A):
        self.r, self.K, self.A = r, K, A

    def __str__(self):
        return f'r:{self.r}, K:{self.K}, A:{self.A}'

    def update(self, N, dt):
        diff = self.r * N * (1 - N / self.K) * (N / self.A - 1)

        return N + diff * dt

    def evolve(self, N, T, dt):
        N_values = []
        time = []
        for i in np.linspace(0, T+dt, int(T/dt)):
            time.append(i)
            N = self.update(N, dt)
            N_values.append(N)
        self.N_values = N_values
        return time, N_values

    def plot_evolutions(self, N, T, dt):
        for i in range(len(N)):
            time, N_values = self.evolve(N[i], T, dt)
            plt.plot(time, N_values)

        plt.xlabel('Time')
        plt.ylabel('Population')
        plt.title(f'r:{self.r}, K:{self.K}, A:{self.A}, dt:{dt}')
        plt.show()
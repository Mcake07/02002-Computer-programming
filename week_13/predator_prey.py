import matplotlib.pyplot as plt

class PredatorPrey:

    def __init__(self, r, K, a, D, s, m):
        self.r, self.K, self.a, self.D, self.s, self.m = r, K, a, D, s, m

    def __str__(self):
        return f'r:{self.r}, K:{self.K}, a:{self.D}, s:{self.s}, m:{self.s}'

    def update(self, N, P):
        delta_N = self.r * N * (1 - (N / self.K)) - self.a * P * N /(N + self.D)
        delta_P = self.s * P * (1 - (self.m * P) / N)
        return N + delta_N, P + delta_P

    def plot_evolution(self, N, P, iterations):
        week = [0]
        N_values, P_values = [N], [P]

        for i in range(1, iterations + 1):
            week.append(i)
            N,P = self.update(N, P)
            N_values.append(N)
            P_values.append(P)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        ax1.plot(N_values, P_values)
        ax2.plot(week, N_values)
        ax2.plot(week, P_values)

        ax1.set(xlabel='Kaniner (Tusinde)', ylabel='Ræve (Tusinde)')
        ax2.set(xlabel='Uger', ylabel='Antal dyr (tusinde)')

        ax2.legend(['Kaniner', 'Ræve'])

        plt.show()
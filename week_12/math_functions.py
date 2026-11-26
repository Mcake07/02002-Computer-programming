import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return np.abs(0.5-x**3) - np.sqrt(np.sin(x)+np.exp(x))

n = 100
x = np.linspace(0,1,n)

y = f(x)

plt.plot(x,y)
plt.show()
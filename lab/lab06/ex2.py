import numpy as np
import matplotlib.pyplot as plt

N = 100

x = np.random.rand(N)

fig, axs = plt.subplots(4, 1, figsize=(8, 12))

axs[0].plot(x)

for i in range(1, 4):
    x = np.convolve(x, x)

    axs[i].plot(x)

plt.tight_layout()
plt.savefig("ex2_a.pdf")
plt.show()

x = np.zeros(N)
x[40:60] = 1

fig, axs = plt.subplots(4, 1, figsize=(8, 12))

axs[0].plot(x)

for i in range(1, 4):
    x = np.convolve(x, x)

    axs[i].plot(x)

plt.tight_layout()
plt.savefig("ex2_b.pdf")
plt.show()
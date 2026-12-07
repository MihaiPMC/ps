import numpy as np
import matplotlib.pyplot as plt


def rectangular(N):
    return np.ones(N)


def hanning(N):
    n = np.arange(N)
    return 0.5 * (1 - np.cos(2 * np.pi * n / N))


f = 100
A = 1
phi = 0

fs = 1000
Nw = 200

t = np.arange(Nw) / fs
x = A * np.sin(2 * np.pi * f * t + phi)

x_rect = x * rectangular(Nw)
x_hann = x * hanning(Nw)

fig, axs = plt.subplots(3, 1, figsize=(10, 8))

axs[0].plot(t, x)
axs[0].set_title("Semnal original")

axs[1].plot(t, x_rect)
axs[1].set_title("Dreptunghiulara")

axs[2].plot(t, x_hann)
axs[2].set_title("Hanning")


plt.tight_layout()
plt.savefig("ex5.pdf")
plt.show()
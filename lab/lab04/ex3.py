import numpy as np
import matplotlib.pyplot as plt

f1 = 10  # semnalul nostru
f2 = 5
f3 = 25

fs = 60

t_desen = np.linspace(0, 1, 1000)
t_esantionare = np.arange(0, 1, 1 / fs)

freq = [f1, f2, f3]

fig, axs = plt.subplots(3, 1, figsize=(10, 8))

for ax, f in zip(axs, freq):
    x_desen = np.cos(2 * np.pi * f * t_desen)
    samples = np.cos(2 * np.pi * f * t_esantionare)

    ax.plot(t_desen, x_desen)
    ax.scatter(t_esantionare, samples, color="orange", zorder=2)

    ax.set_title(f"Semnal cu frecventa {f} Hz")
    ax.grid(True)

plt.tight_layout()
plt.savefig("ex3.pdf")
plt.show()
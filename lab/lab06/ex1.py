from hmac import digest_size

import numpy as np
import matplotlib.pyplot as plt

B = 1

t = np.linspace(-3, 3, 1000)
x = np.sinc(B * t) ** 2

plt.plot(t, x)
plt.grid()
plt.show()

freq = [1, 1.5, 2, 4]

fig, axs = plt.subplots(2, 2, figsize=(12, 8))
for ax, fs in zip(axs.flat, freq):
    Ts = 1 / fs

    n = np.arange((-3 * fs), (3 * fs) + 1)
    tn = n * Ts

    xn = np.sinc(B * tn) ** 2
    x_recon = np.zeros(len(t))

    for i in range(len(tn)):
        x_recon += xn[i] * np.sinc((t - tn[i]) / Ts)

    ax.plot(t, x)
    ax.stem(tn, xn, linefmt="orange", markerfmt="o", basefmt=" ")
    ax.plot(t, x_recon, color="blue", linestyle="--")

    ax.set_title(f"fs = {fs} Hz")
    ax.set_xlabel("t [s]")
    ax.set_ylabel("Amplitude")

    ax.grid()

plt.tight_layout()
plt.savefig("ex1.pdf")
plt.show()
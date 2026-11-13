import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

fs, x = wavfile.read("ex6_vocale.wav")

N = len(x)

lungime = int(0.01 * N)
pas = lungime // 2

coloane = []
timpi = []

for start in range(0, N - lungime + 1, pas):
    grup = x[start:start + lungime]

    X = np.fft.rfft(grup)

    coloane.append(np.abs(X))
    timpi.append((start + lungime / 2) / fs)

M = np.array(coloane).T
frecvente = np.fft.rfftfreq(lungime, d=1 / fs)

plt.figure(figsize=(12, 6))

plt.pcolormesh(
    timpi,
    frecvente,
    M,
    shading="auto",
    cmap="magma"
)

plt.xlabel("Timp (s)")
plt.ylabel("Frecventa (Hz)")
plt.title("Spectrograma vocalelor")
plt.colorbar(label="Magnitudine")
plt.ylim(0, min(5000, fs / 2))

plt.tight_layout()
plt.savefig("ex6.pdf")
plt.show()
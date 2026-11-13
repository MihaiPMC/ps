import numpy as np
import matplotlib.pyplot as plt
import time


def DFT(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)

    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N)

    return X


def FFT(x):
    N = len(x)

    if N == 1:
        return x

    par= FFT(x[::2])
    impar = FFT(x[1::2])

    X = np.zeros(N, dtype=complex)

    for k in range(N // 2):
        w = np.exp(-2j * np.pi * k / N)

        X[k] = par[k] + w * impar[k]
        X[k + N // 2] = par[k] - w * impar[k]

    return X


N_values = [128, 256, 512, 1024, 2048, 4096, 8192]

dft_times = []
fft_times = []
numpy_times = []

for N in N_values:
    x = np.random.random(N)

    start = time.perf_counter()
    X_dft = DFT(x)
    dft_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    X_fft = FFT(x)
    fft_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    X_numpy = np.fft.fft(x)
    numpy_times.append(time.perf_counter() - start)

    print(f"N = {N}")
    print(f"DFT: {dft_times[-1]:.6f} s")
    print(f"FFT: {fft_times[-1]:.6f} s")
    print(f"NumPy FFT: {numpy_times[-1]:.6f} s")
    print(f"Rezultate corecte: {np.allclose(X_dft, X_fft) and np.allclose(X_fft, X_numpy)}")
    print()


plt.figure(figsize=(10, 6))

plt.plot(N_values, dft_times, marker="o", label="DFT")
plt.plot(N_values, fft_times, marker="o", label="FFT")
plt.plot(N_values, numpy_times, marker="o", label="NumPy FFT")

plt.yscale("log")

plt.xlabel("Dimensiunea vectorului (N)")
plt.ylabel("Timp (secunde)")
plt.title("Comparatie DFT vs FFT vs NumPy FFT")

plt.xticks(N_values)
plt.grid(True)
plt.legend()

plt.savefig("ex1.pdf")
plt.show()
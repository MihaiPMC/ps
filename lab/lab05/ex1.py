import numpy as np
import matplotlib.pyplot as plt

#a
fs = 1 / 3600

#b
N = 18288
T = N / fs

print("secunde: ", T)
print("zile: ", T / 3600 / 24)

#c
f_max = fs / 2
print("frecv maxima: ", f_max, " Hz")


#d
x = np.genfromtxt("Train.csv", delimiter=",", skip_header=1, usecols=2)

X = np.fft.fft(x)
X = np.abs(X / N)

X = X[:N // 2]
f = np.arange(N // 2) * fs / N

plt.plot(f, X)
plt.xlabel("Frecv")
plt.ylabel("Modulul transformatei Fourier")
plt.tight_layout()

plt.savefig("ex1_d.pdf")
plt.show()

#e
print("Componenta continua: ", np.mean(x))

x_fara_medie = x - np.mean(x)

X_fara_medie = np.fft.fft(x_fara_medie)
X_fara_medie = np.abs(X_fara_medie / N)
X_fara_medie = X_fara_medie[:N // 2]

plt.plot(f, X_fara_medie)
plt.xlabel("Frecv ")
plt.ylabel("Modulul transformatei Fourier")
plt.tight_layout()

plt.savefig("ex1_e.pdf")
plt.show()

#f
indici = np.argsort(X_fara_medie)[-4:][::-1]

for i in indici:
    print("Frecventa:", f[i], "Hz, Amplitudine:", X_fara_medie[i])
    print("Perioada:", 1 / f[i] / 3600, "ore")
    print()

# 18288 ore = 762 zile
# 9144 ore = 381 zile  periodicitatea anuala
# 24 ore = 1 zi  periodicitatea zilnica
# 6096 ore = 254 zile


#g
start = 1056
sfarsit = start + 30 * 24

plt.plot(np.arange(start, sfarsit), x[start:sfarsit])
plt.xlabel("Esantioane")
plt.ylabel("Numar masini")
plt.tight_layout()

plt.savefig("ex1_g.pdf")
plt.show()

#h
# Identificam weekendurile dupa zilele cu trafic redus si folosim si sarbatorile
# legale pentru a estima data

#i
#i
X = np.fft.fft(x)
f = np.fft.fftfreq(N, d=1/fs)

f_limita = 1 / (12 * 3600)

X[np.abs(f) > f_limita] = 0

x_filtrat = np.fft.ifft(X).real

plt.plot(x[:1000], label="Semnal original")
plt.plot(x_filtrat[:1000], label="Semnal filtrat")
plt.xlabel("Esantioane")
plt.ylabel("Numar masini")
plt.legend()
plt.tight_layout()

plt.savefig("ex1_i.pdf")
plt.show()


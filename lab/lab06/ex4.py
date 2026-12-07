import numpy as np
import matplotlib.pyplot as plt

N = 20
x = np.random.rand(N)

d = 5
y = np.roll(x, d)

X = np.fft.fft(x)
Y = np.fft.fft(y)

# Prima metoda
r1 = np.fft.ifft(X * Y).real

# A doua metoda
r2 = np.fft.ifft(Y / X).real

print("Deplasarea initiala:", d)
print("Metoda inmultirii:", np.argmax(r1))
print("Metoda impartirii:", np.argmax(r2))

fig, axs = plt.subplots(4, 1, figsize=(10, 8))

axs[0].stem(x)
axs[0].set_title("Semnal original")

axs[1].stem(y)
axs[1].set_title("Semnal deplasat")

axs[2].stem(r1)
axs[2].set_title("Metoda inmultirii")

axs[3].stem(r2)
axs[3].set_title("Metoda impartirii")

plt.tight_layout()
plt.savefig("ex4.pdf")
plt.show()

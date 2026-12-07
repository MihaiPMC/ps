import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

x = np.genfromtxt("Train.csv", delimiter=",", skip_header=1, usecols=2)

x = x[:72]
plt.plot(x)
plt.show()

#b
plt.plot(x, label = "Initial")
for w in [5, 9, 13, 17]:
    x_filtrat = np.convolve(x, np.ones(w), mode='valid') / w

    t = np.arange(len(x_filtrat)) + w // 2

    plt.plot(t, x_filtrat, label=f"w={w}")

plt.legend()
plt.show()

# c

fs = 1 / 3600
f_nyquist = fs / 2

fc = 1 / (24 * 3600)
Wn = fc / f_nyquist

print("frecv taiere:" , fc)
print("frecv normalizata:" , Wn)

#d
b_butter, a_butter = signal.butter(5, Wn, btype='low')

b_cheby, a_cheby = signal.cheby1(5, 5, Wn, btype='low')


#e
x_butter = signal.filtfilt(b_butter, a_butter, x)
x_cheby = signal.filtfilt(b_cheby, a_cheby, x)

plt.plot(x, label="Original")
plt.plot(x_butter, label="Butterworth")
plt.plot(x_cheby, label="Chebyshev")

plt.legend()
plt.grid()
plt.show()


#f
plt.plot(x, label="Original")

for order in [3, 5, 7]:
    b, a = signal.butter(order, Wn, btype='low')
    x_filtrat = signal.filtfilt(b, a, x)

    plt.plot(x_filtrat, label=f"Butterworth N={order}")

plt.legend()
plt.grid()
plt.show()

plt.plot(x, label="Original")

for order in [3, 5, 7]:
    b, a = signal.cheby1(order, 5, Wn, btype='low')
    x_filtrat = signal.filtfilt(b, a, x)

    plt.plot(x_filtrat, label=f"Chebyshev N={order}")

plt.legend()
plt.grid()
plt.show()

plt.plot(x, label="Original")

for rp in [1, 3, 5, 7]:
    b, a = signal.cheby1(5, rp, Wn, btype='low')
    x_filtrat = signal.filtfilt(b, a, x)

    plt.plot(x_filtrat, label=f"Chebyshev rp={rp}")

plt.legend()
plt.grid()
plt.show()
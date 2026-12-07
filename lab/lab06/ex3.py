import numpy as np

N = 5

p = np.random.randint(1, 10, N + 1)
q = np.random.randint(1, 10, N + 1)

M = len(p) + len(q) - 1

#direct
r = np.zeros(M)
for i in range(len(p)):
    for j in range(len(q)):
        r[i + j] += p[i] * q[j]

print(r)

#fft
P = np.fft.fft(p, n = M)
Q = np.fft.fft(q, n = M)

r_fft = np.fft.ifft(P * Q).real
print (r_fft)

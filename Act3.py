import numpy as np
import matplotlib.pyplot as plt

def h(t):  return 80 + 64*t - 16*t**2
def h1(t): return 64 - 32*t
def h2(t): return -32*np.ones_like(t)

t = np.linspace(0, 4, 400)
tcrit = 2.0

# 1) h(t)
plt.figure()
plt.title("h(t) = 80 + 64t - 16t^2")
plt.plot(t, h(t))
plt.scatter([tcrit], [h(tcrit)], zorder=3)  # máximo
plt.xlabel("t (s)"); plt.ylabel("h(t) (m)"); plt.grid(True)

# 2) h'(t)
plt.figure()
plt.title("h'(t)")
plt.plot(t, h1(t)); plt.axhline(0, ls="--")
plt.scatter([tcrit], [0], zorder=3)
plt.xlabel("t (s)"); plt.ylabel("h'(t)"); plt.grid(True)

# 3) h''(t)
plt.figure()
plt.title("h''(t)")
plt.plot(t, h2(t)); plt.axhline(0, ls="--")
plt.xlabel("t (s)"); plt.ylabel("h''(t)"); plt.grid(True)

plt.show()

print("Altura del edificio:", h(0), "m")
print("Instante del máximo:", tcrit, "s")
print("Altura máxima:", h(tcrit), "m")

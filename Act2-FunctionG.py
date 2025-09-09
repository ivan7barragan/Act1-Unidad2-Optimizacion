import numpy as np
import matplotlib.pyplot as plt

def g(x):  return -(30 - x)**3 + 15*(30 - x)**2 + 30
def g1(x): return 3*(30 - x)**2 - 30*(30 - x)
def g2(x): return -6*(30 - x) + 30

x = np.linspace(15, 35, 400)

# Puntos críticos: g'(x)=0
xc = [20.0, 30.0]

# 1) g(x)
plt.figure()
plt.title("g(x) = -(30-x)^3 + 15(30-x)^2 + 30  (15 ≤ x ≤ 35)")
plt.plot(x, g(x))
plt.scatter(xc, [g(t) for t in xc], zorder=3)
plt.xlabel("x"); plt.ylabel("g(x)"); plt.grid(True)

# 2) g'(x)
plt.figure()
plt.title("g'(x)")
plt.plot(x, g1(x)); plt.axhline(0, ls="--")
plt.scatter(xc, [0,0], zorder=3)
plt.xlabel("x"); plt.ylabel("g'(x)"); plt.grid(True)

# 3) g''(x)
plt.figure()
plt.title("g''(x)")
plt.plot(x, g2(x)); plt.axhline(0, ls="--")
plt.xlabel("x"); plt.ylabel("g''(x)"); plt.grid(True)

print("Críticos g:", xc, "  g(20) =", g(20), "  g(30) =", g(30))
plt.show()

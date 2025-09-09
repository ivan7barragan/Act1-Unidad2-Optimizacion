import numpy as np
import matplotlib.pyplot as plt

def f(x):  return 32*x - 2*x**2
def f1(x): return 32 - 4*x
def f2(x): return -4*np.ones_like(x)

x = np.linspace(0, 15, 400, endpoint=False)

xc = 8.0

# 1) f(x)
plt.figure()
plt.title("f(x) = 32x - 2x^2  (0 ≤ x < 15)")
plt.plot(x, f(x))
plt.scatter([xc], [f(xc)], zorder=3)
plt.xlabel("x"); plt.ylabel("f(x)"); plt.grid(True)

# 2) f'(x)
plt.figure()
plt.title("f'(x)")
plt.plot(x, f1(x)); plt.axhline(0, ls="--")
plt.scatter([xc], [0], zorder=3)
plt.xlabel("x"); plt.ylabel("f'(x)"); plt.grid(True)

# 3) f''(x)
plt.figure()
plt.title("f''(x)")
plt.plot(x, f2(x)); plt.axhline(0, ls="--")
plt.xlabel("x"); plt.ylabel("f''(x)"); plt.grid(True)

print("Crítico f:", xc, "  f(xc) =", f(xc))
plt.show()

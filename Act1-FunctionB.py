# FUNCION b) f(x) = 3x^3 + 40x^2 - 5x + 0.5
import numpy as np
import matplotlib.pyplot as plt

def g(x):   return 3*x**3 + 40*x**2 - 5*x + 0.5
def gp(x):  return 9*x**2 + 80*x - 5
def gpp(x): return 18*x + 80
roots = np.roots([9.0, 80.0, -5.0])  # devuelve [-8.9509..., 0.06206...]
xc1, xc2 = np.sort(roots)            # ordenar: xc1 < xc2
yc1, yc2 = g(xc1), g(xc2)
xs = np.linspace(-12, 2, 1200)

plt.figure()
plt.plot(xs, g(xs), label='f(x)')
for xc, yc in [(xc1, yc1), (xc2, yc2)]:
    plt.axvline(x=xc, linestyle='--', linewidth=1)
    plt.scatter([xc], [yc], s=50)
plt.title('Función f(x) = 3x^3 + 40x^2 - 5x + 0.5')
plt.xlabel('x'); plt.ylabel('y'); plt.grid(True); plt.legend()
plt.annotate('máximo local', (xc1, yc1), xytext=(xc1+1, yc1-400),
             arrowprops=dict(arrowstyle='->'))
plt.annotate('mínimo local', (xc2, yc2), xytext=(xc2+0.8, yc2+120),
             arrowprops=dict(arrowstyle='->'))

plt.figure()
plt.plot(xs, gp(xs), label="f'(x)")
plt.axhline(0, linestyle=':', linewidth=1)
for xc in [xc1, xc2]:
    plt.axvline(x=xc, linestyle='--', linewidth=1)
    plt.scatter([xc], [0], s=50)
plt.title("Primera derivada f'(x) = 9x^2 + 80x - 5")
plt.xlabel('x'); plt.ylabel("f'(x)"); plt.grid(True); plt.legend()

plt.figure()
plt.plot(xs, gpp(xs), label="f''(x)")
for xc in [xc1, xc2]:
    plt.axvline(x=xc, linestyle='--', linewidth=1)
    plt.scatter([xc], [gpp(xc)], s=50)
plt.title("Segunda derivada f''(x) = 18x + 80")
plt.xlabel('x'); plt.ylabel("f''(x)"); plt.grid(True); plt.legend()
plt.annotate("f''<0 ⇒ máximo", (xc1, gpp(xc1)), xytext=(xc1+1, gpp(xc1)-40),
             arrowprops=dict(arrowstyle='->'))
plt.annotate("f''>0 ⇒ mínimo", (xc2, gpp(xc2)), xytext=(xc2+0.8, gpp(xc2)+20),
             arrowprops=dict(arrowstyle='->'))

plt.show()

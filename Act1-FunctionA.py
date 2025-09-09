# FUNCION a) f(x) = -10x^2 + 0.1x - 200
import numpy as np
import matplotlib.pyplot as plt

def f(x):   return -10*x**2 + 0.1*x - 200
def fp(x):  return -20*x + 0.1
def fpp(x): return -20 + 0*x  # constante para vectorizar
xc = 0.1 / 20.0
yc = f(xc)
xs = np.linspace(-10, 10, 1000)

# 1) f(x)
plt.figure()
plt.plot(xs, f(xs), label='f(x)')
plt.axvline(x=xc, linestyle='--', linewidth=1)
plt.scatter([xc], [yc], s=50)
plt.title('Función f(x) = -10x^2 + 0.1x - 200')
plt.xlabel('x'); plt.ylabel('y'); plt.grid(True); plt.legend()
plt.annotate('máximo', (xc, yc), xytext=(xc+1, yc+200),
             arrowprops=dict(arrowstyle='->'))

# 2) f\'(x)
plt.figure()
plt.plot(xs, fp(xs), label="f'(x)")
plt.axhline(0, linestyle=':', linewidth=1)
plt.axvline(x=xc, linestyle='--', linewidth=1)
plt.scatter([xc], [0], s=50)
plt.title("Primera derivada f'(x) = -20x + 0.1")
plt.xlabel('x'); plt.ylabel("f'(x)"); plt.grid(True); plt.legend()
plt.annotate("crítico: f'(xc)=0", (xc, 0), xytext=(xc+1, 10),
             arrowprops=dict(arrowstyle='->'))

# 3) f\'\'(x)
plt.figure()
plt.plot(xs, fpp(xs), label="f''(x)")
plt.axvline(x=xc, linestyle='--', linewidth=1)
plt.scatter([xc], [fpp(xc)], s=50)
plt.title("Segunda derivada f''(x) = -20")
plt.xlabel('x'); plt.ylabel("f''(x)"); plt.grid(True); plt.legend()
plt.annotate("f''(xc)<0 ⇒ máximo", (xc, fpp(xc)), xytext=(xc+1, fpp(xc)+10),
             arrowprops=dict(arrowstyle='->'))

plt.show()

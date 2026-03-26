import matplotlib.pyplot as plt
import numpy as np

xmin,xmax=-2,4
puntosgraf=100
x=np.linspace(xmin,xmax,puntosgraf)
def funcion(x):
    f=x**2-3*x+np.exp(x)-2
    return f

y=funcion(x)
y2 = np.zeros_like(x)

plt.plot(x,y2,color='black')
plt.plot(x,y, label=r'$y=x^2-3x+e^{x}-2$',color='red')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Grafica función: y='r'$x^2-3x+e^{x}-2$')
plt.legend()
plt.show()
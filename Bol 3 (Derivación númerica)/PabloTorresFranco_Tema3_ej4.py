#Ejercicio 4(Entregable)
import numpy as np
import matplotlib.pyplot as plt
h=0.15
x0=np.array([-2.5,-2.0,-1.5,-1.0])
def f(x):
    f=x*np.sqrt(9-x**2)+9*np.arcsin(x/3)
    return f
def derivadaf(a,b):
    r=(f(a+b)-f(a))/b
    return r
a=np.zeros(len(x0))
print('Derivada hacia alante en h=0.15')
for i in range(len(x0)):
    a[i]+=derivadaf(x0[i],h)
    print(f'en x_0={x0[i]:.1f} : {a[i]:.5f}')
x=np.linspace(-2.75,2.75,1000)
y=2*np.sqrt(9-x**2) #Está es la derivada simplificada.
plt.plot(x, y, label='Función')
for i in range(len(x0)):
    plt.scatter(x0[i], a[i], label=f'en x_0={x0[i]:.1f} : {a[i]:.5f}')
plt.grid(True)
plt.legend()
plt.xlabel('x')
plt.ylabel('df/dx')
plt.show()
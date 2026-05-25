import numpy as np
a=0
b=0.8
def f(q):
    f=400*q**5-900*q**4+675*q**3-200*q**2+25*q+0.2
    return f
print(f'Integral entre {a = :.5f} y {b = :.5f}')
x=np.linspace(a,b,4)
l=len(x)
h=(b-a)/(l-1)
Integ=(3*h/8)*(f(a)+f(b)+3*(f(x[1])+f(x[2])))
print(f'Regla de Simpson 3/8:  {Integ:.5f}')
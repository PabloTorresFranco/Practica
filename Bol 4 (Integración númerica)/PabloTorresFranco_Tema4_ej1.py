import numpy as np
a=0
b=0.8
def f(q):
    f=400*q**5-900*q**4+675*q**3-200*q**2+25*q+0.2
    return f
print(f'Integral entre {a = :.5f} y {b = :.5f}')
#%%Regla trapecio simple:
h=b-a
integ=(h/2)*(f(b)+f(a))
print(f'Regla del Trapecio:    {integ:.5f}')
#%%Regla Simpson 1/3 simple:
h=(b-a)/2
integ=(h/3)*(f(b)+f(a)+4*f(h))
print(f'Regla de Simpson 1/3:  {integ:.5f}')
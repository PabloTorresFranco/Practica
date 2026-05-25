#Ejercicio 1
import numpy as np
import cmath as cmath
a=1
b=0
c=-15
delta=b**2-4*a*c
if delta>0:
    x1=(-b+np.sqrt(delta))/(2*a)
    x2=(-b-np.sqrt(delta))/(2*a)
    print(f'x1, x2 = ({x1:.2f}, {x2:.2f})')
elif delta==0:
    x=-b/(2*a)
    print('La ecuación tiene una sola solución de multiplicidad 2')
    print(f'x={x:.2f}')
else:
    x1=(-b+cmath.sqrt(delta))/(2*a)
    x2=(-b-cmath.sqrt(delta))/(2*a)
    print('La ecuación tiene 2 raíces conjugadas complejas')
    print(f'x1, x2 = ({x1:.2f}, {x2:.2f})')
    
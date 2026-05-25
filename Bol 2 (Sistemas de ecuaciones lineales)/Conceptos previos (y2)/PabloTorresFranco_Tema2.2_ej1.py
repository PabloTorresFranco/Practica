#Ejercicio 1

from scipy import linalg
import numpy as np

A=np.array([[1,1,1,1],[2,-1,3,1],[-1,4,-1,2],[3,1,2,-1]])
A2=np.array([[10],[5],[7],[4]])
matrizampliada=np.concatenate((A, A2),axis=1)

print('La matriz de coeficientes es:')
print(A)

print('La matriz ampliada es:')
print(matrizampliada)


det=linalg.det(A)
print('El determinante de la matriz es:',det)

solucion=linalg.solve(A, A2)
print('La solución al sistema de ecuaciones es:')
print(solucion)

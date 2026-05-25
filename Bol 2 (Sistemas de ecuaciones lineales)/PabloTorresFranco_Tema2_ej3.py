#Ejercicio 3
import numpy as np
MC=np.array([[2,-1,1],[-1,1,2],[1,2,-1]],dtype=float)
MS=np.array([[3],[7],[2]],dtype=float)
MA=np.concatenate((MC,MS), axis=1)
print(MA)
n=len(MA)
print(n)
print('vamos a tener que hacer',n-1,'pasos')
for i in range(0,n-1):
    print('paso',i)
    for j in range(i+1,n):
        MA[j]=MA[j]-(MA[j,i]/MA[i,i])*MA[i]
    print(MA)
x=np.zeros(n)
print('Tenemos que hacer', n-1,'pasos')
for i in range(1,n):
    print('Paso', i)
    for j in range(i,n):
        MA[j]=MA[j]-(MA[j,i-1]/MA[i-1,i-1])*MA[i-1]
    print(MA)

for i in range(n-1,-1,-1):  
    suma=0
    for j in range(i+1,n):
        suma+=MA[i,j]*x[j]
    x[i] = (MA[i,n]-suma)/MA[i, i]
    
print('Las soluciones calculadas mediante sustitución regresiva son:')
for i in range(n):
    print(f'x{i+1} = {x[i]:.2f}')
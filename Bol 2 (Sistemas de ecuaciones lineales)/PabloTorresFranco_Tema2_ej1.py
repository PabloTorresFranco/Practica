import numpy as np
MC=np.array([[6,-2,2,4],[12,-8,6,10],[3,-13,9,5],[-6,4,1,-2]])
MS=np.array([[12],[18],[-30],[-9]])
MA=np.concatenate((MC,MS),axis=1)
print('La matriz ampliada es:')
print(MA)
n=len(MA)
x=np.zeros(n)
for k in range(n):
    for i in range(k + 1, n):
        MA[i] = MA[i] - (MA[i, k] / MA[k, k]) * MA[k]

print("Matriz tras la eliminación:")
print(MA)
#Solución por el método de sustitucion regresiva
for i in range(n-1,-1,-1):  
    suma=0
    for j in range(i+1,n):
        suma+=MA[i,j]*x[j]
    x[i] = (MA[i,n]-suma)/MA[i, i]
    
print('Las soluciones calculadas mediante sustitución regresiva son:')
for i in range(n):
    print(f'x{i+1} = {x[i]:.2f}')


    

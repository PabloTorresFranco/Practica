import numpy as np
M=np.array([[1,1,1,1,1,10],[2,2,2,2,2,20],[3,3,3,3,3,30],[4,5,6,7,8,90]])
print(M)
#%%
#Ejercicio 5
#a)
fc=M.shape
print('La matriz M tiene ',fc[0], 'filas y', fc[1],'columnas')

#b)
fc2=(len(M),len(M.T))
print('La matriz M tiene ',fc2[0], 'filas y', fc2[1],'columnas')

#c)



#%%
#Ejercicio 6
R=sum(M[-1])
print('La suma de los elementos de la ultima fila es:' ,R)

#%%
#Ejercicio 7
m=M[0,3]
M[0,3]=M[3,5]
M[3,5]=m
print('La matriz con los elementos cambiados es:')
print(M)
#%%
#Ejercicio 8





#%%
#Ejercicio 9

I=np.identity(4)
Q=np.concatenate((M, I), axis=1)
print('La matriz M concatenada con la identidad es:')
print(Q)

















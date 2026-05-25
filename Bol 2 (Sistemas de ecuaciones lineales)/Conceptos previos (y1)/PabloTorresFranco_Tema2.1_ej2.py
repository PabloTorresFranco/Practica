#Ejercicio 2
def c(k):
    return 1/k
condicion=False
Convergencia=0.005
k=1
suma=0
while condicion==False:
    k+=1
    if c(k)-c(k+1)<=Convergencia:
        condicion=True
        for i in range(1,k+1):
            suma+=c(i)
            
        
print('El menor valor de k=',k)
print('El valor de c(k)=',c(k))
print('El valor de c(k+1)=',c(k+1))
print('El valor de |c(k+1)-c(k)|=',c(k)-c(k+1))
print('La suma de todos los c(k) es:',suma)
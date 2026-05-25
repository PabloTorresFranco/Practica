#Ejercicio 3

r=3
s=4
def f(a,b):
    suma=a+b
    producto=a*b
    sucuad=a**2+b**2
    return suma,producto,sucuad

print('La suma, producto y suma de cuadrados de',r,'y',s,'son(respectivamente):',f(r,s))
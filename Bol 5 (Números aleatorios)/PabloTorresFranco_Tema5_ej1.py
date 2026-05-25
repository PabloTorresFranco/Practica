import numpy as np
from tabulate import tabulate
def y(a):
    return (1-a**2)**1.5
N=[100,1000,10000,100000,1000000,10000000,100000000]
#------------------------
#'Hecho con Numpy (np.random) comentado con Diego el Viernes 20 de Marzo a las 10:00 A.M'
#------------------------
resultados = np.zeros((len(N),3))
for j in range(len(N)):
    n = N[j]
    x = np.random.uniform(0,1,n)
    sumf=0
    sumf2=0
    for i in range(n):
        sumf += y(x[i])  
    for i in range(n):
        sumf2 += y(x[i])**2
    errf = (1/n)*sumf
    errf2 = (1/n)*sumf2
    errt = np.sqrt((errf2 - errf**2)/n)
    resultados[j] = [n, errf, errt]
print(tabulate(resultados,
               headers=["N","Integral","Error"],
               floatfmt=(".0f",".12f",".2e"),
               tablefmt="pipe"))

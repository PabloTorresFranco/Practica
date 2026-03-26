import numpy as np
import matplotlib.pyplot as plt
from scipy import linalg

datos=np.loadtxt('Regresiónparabolica.txt')

x=datos[:,0]
y=datos[:,1]
n=len(x)

sx4=0;sx3=0;sx2=0;sx=0;sy=0;syx=0;syx2=0
for i in range(n):
    i
    sx+=x[i]
    sy+=y[i]
    syx+=x[i]*y[i]
    syx2+=y[i]*(x[i])**2
    sx2+=x[i]**2
    sx3+=x[i]**3
    sx4+=x[i]**4

A=np.array([[sx4,sx3,sx2],[sx3,sx2,sx],[sx2,sx,n]])
B=np.array([[syx2],[syx],[sy]])
C=linalg.inv(A).dot(B)

print(A)

yy=C[0]*(x**2)+C[1]*x+C[2]
plt.figure(1)
plt.plot(x,y,'*')
plt.plot(x,yy,'-')
plt.show()


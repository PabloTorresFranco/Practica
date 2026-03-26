import numpy as np
import matplotlib.pyplot as plt

datos=np.loadtxt('Regresiónlineal.txt')

x=datos[:,0]
y=datos[:,1]
n=len(x)

sx=0;sy=0;sx2=0;sxy=0;
for i in range(n):
    i
    sx+=x[i]
    sy+=y[i]
    sxy+=x[i]*y[i]
    sx2+=x[i]*x[i]

delta=sx2*n-sx*sx
a=(sxy*n-sy*sx)/delta
b=(sx2*sy-sxy*sx)/delta

print('a=', a ,'b=',b)

yy=a*x+b
plt.figure(1)
plt.plot(x,y,'*')
plt.plot(x,yy,'-')
plt.show()


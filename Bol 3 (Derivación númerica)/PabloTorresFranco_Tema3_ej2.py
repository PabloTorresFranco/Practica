#Ejercicio 2
x0=0.5
h=0.25
def f(x):
    f=-0.1*x**4-0.15*x**3-0.5*x**2-0.25*x+1.2
    return f
#%% #Ecuación 5 de los apuntes (Tema 3)

ec5=(f(x0+h)-f(x0))/h
print(f'ec5 : {ec5:.4f}')
#%% #Ecuación 8 de los apuntes (Tema 3)

ec8=(f(x0)-f(x0-h))/h
print(f'ec8 : {ec8:.4f}')

#%% #Ecuación 10 de los apuntes (Tema 3)

ec10=(f(x0+h)-f(x0-h))/(2*h)
print(f'ec10 : {ec10:.4f}')

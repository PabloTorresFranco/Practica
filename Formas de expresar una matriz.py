#Forma de poner la matriz
import numpy as np
MC=np.array([[6,-2,2,4],[12,0,6,10],[3,13,9,5],[-6,4,1,-2]])

output=''

for fila in MC:
    for element in fila:
        if element==0:
            n_decimales=0
        else:
            n_decimales= 4
        output+=f'{element:10.{n_decimales}f}'
    output+='\n'
        
        
print(output)
#si ponemos output+=f'{element:>10.{n_decimales}f}'imprime el cero a la derecha, es decir donde va la ultima cifra decimal y si ponemos output+=f'{element:<10.{n_decimales}f},lo imprime a la izquierda, es decir donde va el número entero'
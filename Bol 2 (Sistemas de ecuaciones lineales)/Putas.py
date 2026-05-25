import pandas as pd

try:
    df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
    print("¡Funciona perfectamente!")
    print(df)
except AttributeError:
    print("Sigue fallando: Revisa si tienes un archivo llamado pandas.py en la carpeta.")
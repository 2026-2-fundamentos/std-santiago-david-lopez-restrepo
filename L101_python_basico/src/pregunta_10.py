# def pregunta_10():
#     """
#     Para cada registro del archivo, en el mismo orden en que aparecen,
#     retorne una tupla con la letra de la primera columna (`letter`), la
#     cantidad de elementos de la cuarta columna (`codes`) y la cantidad de
#     pares de la quinta columna (`metrics`). El resultado es una lista con una
#     tupla por registro.

#     Ejemplo del formato de la respuesta:

#         [("E", 3, 5), ("A", 3, 4), ("B", 4, 4), ...]
#     """

#     raise NotImplementedError


import pandas as pd

def pregunta_10():
    df = pd.read_csv("data/data.csv.gz")
    
    resultado = []

    for _, fila in df.iterrows():
        letra = fila["letter"]
        cantidad_codes = len(fila["codes"].split(","))
        cantidad_metrics = len(fila["metrics"].split(","))

        resultado.append((letra, cantidad_codes, cantidad_metrics))

    return resultado

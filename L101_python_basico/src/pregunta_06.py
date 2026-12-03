# def pregunta_06():
#     """
#     La quinta columna (`metrics`) contiene pares `clave:valor` separados por
#     comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
#     aparecen en todo el archivo. Retorne una lista de tuplas
#     `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

#     Observe que el orden es mínimo y luego máximo, al contrario de la
#     pregunta 5.

#     Ejemplo del formato de la respuesta:

#         [("aaa", 1, 9), ("bbb", 1, 9), ...]
#     """

#     raise NotImplementedError


import pandas as pd

def pregunta_06():
    df = pd.read_csv("data/data.csv.gz")
    
    metricas = []

    for registro in df["metrics"]:
        pares = registro.split(",")
        for par in pares:
            clave, valor = par.split(":")
            metricas.append((clave, int(valor)))

    datos = pd.DataFrame(metricas, columns=["clave", "valor"])
    
    resultado = datos.groupby("clave")["valor"].agg(["min", "max"]).sort_index()
    
    return [(clave, fila["min"], fila["max"]) for clave, fila in resultado.iterrows()]

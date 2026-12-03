# def pregunta_12():
#     """
#     Para cada letra de la primera columna (`letter`), sume todos los valores
#     numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
#     Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

#     Ejemplo del formato de la respuesta:

#         {"A": 177, "B": 187, "C": 114, ...}
#     """

#     raise NotImplementedError


import pandas as pd

def pregunta_12():
    df = pd.read_csv("data/data.csv.gz")

    resultado = {}

    for _, fila in df.iterrows():
        letra = fila["letter"]
        pares = fila["metrics"].split(",")

        for par in pares:
            clave, valor = par.split(":")
            resultado[letra] = resultado.get(letra, 0) + int(valor)

    return dict(sorted(resultado.items()))

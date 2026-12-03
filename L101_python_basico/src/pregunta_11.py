# def pregunta_11():
#     """
#     La cuarta columna (`codes`) contiene letras minúsculas separadas por
#     comas. Para cada una de esas letras, sume los valores de la segunda
#     columna (`value`) de los registros en los que aparece. Retorne un
#     diccionario `{letra: suma}` con las letras en orden alfabético.

#     Ejemplo del formato de la respuesta:

#         {"a": 122, "b": 49, "c": 91, ...}
#     """

#     raise NotImplementedError


import pandas as pd

def pregunta_11():
    df = pd.read_csv("data/data.csv.gz")
    
    resultado = {}

    for _, fila in df.iterrows():
        letras = fila["codes"].split(",")
        valor = fila["value"]

        for letra in letras:
            resultado[letra] = resultado.get(letra, 0) + valor

    return dict(sorted(resultado.items()))

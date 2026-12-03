# def pregunta_08():
#     """
#     Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
#     letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
#     tuplas `(valor, letras)` ordenada por el valor.

#     Ejemplo del formato de la respuesta:

#         [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
#     """

#     raise NotImplementedError


import pandas as pd

def pregunta_08():
    df = pd.read_csv("data/data.csv.gz")
    
    resultado = df.groupby("value")["letter"].apply(lambda letras: sorted(set(letras)))
    
    return list(resultado.items())

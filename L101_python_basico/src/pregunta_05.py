#def pregunta_05():
#    """
#    Para cada letra de la primera columna (`letter`), encuentre el valor
#    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
#    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.
#
#    Ejemplo del formato de la respuesta:
#
#        [("A", 9, 2), ("B", 9, 1), ...]
#    """
#
#    raise NotImplementedError


import pandas as pd

def pregunta_05():
    df = pd.read_csv("data/data.csv.gz")
    resultado = df.groupby("letter")["value"].agg(["max", "min"]).sort_index()
    return [(letra, fila["max"], fila["min"]) for letra, fila in resultado.iterrows()]

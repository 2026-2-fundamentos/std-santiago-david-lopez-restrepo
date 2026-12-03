#def pregunta_04():
#    """
#    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
#    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
#    una lista de tuplas `(mes, cantidad)` ordenada por el mes.
#
#    Ejemplo del formato de la respuesta:
#
#        [("01", 3), ("02", 4), ("03", 2), ...]
#    """
#
#    raise NotImplementedError


import pandas as pd

def pregunta_04():
    df = pd.read_csv("data/data.csv.gz")
    df["date"] = pd.to_datetime(df["date"])
    
    resultado = df["date"].dt.strftime("%m").value_counts().sort_index()
    
    return list(resultado.items())

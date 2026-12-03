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


import csv
import gzip

def pregunta_04():
    conteo_por_mes = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")
        for fila in filas:
            mes = fila[2][5:7]
            conteo_por_mes[mes] = conteo_por_mes.get(mes, 0) + 1

    return sorted(conteo_por_mes.items())

#def pregunta_02():
#    """
#    Cuente cuántos registros hay para cada letra de la primera columna
#    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
#    alfabéticamente por la letra.
#
#    Ejemplo del formato de la respuesta:
#
#        [("A", 8), ("B", 7), ("C", 5), ...]
#    """
#
#    raise NotImplementedError
#


import csv
import gzip

def pregunta_02():
    conteo = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            letra = fila[0]
            conteo[letra] = conteo.get(letra, 0) + 1

    return sorted(conteo.items())

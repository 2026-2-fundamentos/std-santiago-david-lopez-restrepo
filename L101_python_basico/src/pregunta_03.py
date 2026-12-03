#def pregunta_03():
#    """
#    Sume los valores de la segunda columna (`value`) para cada letra de la
#    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
#    ordenada alfabéticamente por la letra.
#
#    Ejemplo del formato de la respuesta:
#
#        [("A", 53), ("B", 36), ("C", 27), ...]
#    """
#
#    raise NotImplementedError



import csv
import gzip

def pregunta_03():
    resultado = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            letra = fila[0]
            valor = int(fila[1])

            resultado[letra] = resultado.get(letra, 0) + valor

    return sorted(resultado.items())

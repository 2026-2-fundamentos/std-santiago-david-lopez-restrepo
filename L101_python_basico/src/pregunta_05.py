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



import csv
import gzip

def pregunta_05():
    resultado = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            letra = fila[0]
            valor = int(fila[1])

            if letra not in resultado:
                resultado[letra] = [valor, valor]
            else:
                resultado[letra][0] = max(resultado[letra][0], valor)
                resultado[letra][1] = min(resultado[letra][1], valor)

    return [
        (letra, valores[0], valores[1])
        for letra, valores in sorted(resultado.items())
    ]

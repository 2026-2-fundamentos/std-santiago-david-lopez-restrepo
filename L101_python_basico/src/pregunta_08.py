# def pregunta_08():
#     """
#     Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
#     letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
#     tuplas `(valor, letras)` ordenada por el valor.

#     Ejemplo del formato de la respuesta:

#         [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
#     """

#     raise NotImplementedError



import csv
import gzip

def pregunta_08():
    resultado = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            valor = int(fila[1])
            letra = fila[0]

            if valor not in resultado:
                resultado[valor] = set()

            resultado[valor].add(letra)

    return [
        (valor, sorted(letras))
        for valor, letras in sorted(resultado.items())
    ]

# def pregunta_06():
#     """
#     La quinta columna (`metrics`) contiene pares `clave:valor` separados por
#     comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
#     aparecen en todo el archivo. Retorne una lista de tuplas
#     `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

#     Observe que el orden es mínimo y luego máximo, al contrario de la
#     pregunta 5.

#     Ejemplo del formato de la respuesta:

#         [("aaa", 1, 9), ("bbb", 1, 9), ...]
#     """

#     raise NotImplementedError



import csv
import gzip

def pregunta_06():
    resultado = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            pares = fila[4].split(",")

            for par in pares:
                clave, valor = par.split(":")
                valor = int(valor)

                if clave not in resultado:
                    resultado[clave] = [valor, valor]
                else:
                    resultado[clave][0] = min(resultado[clave][0], valor)
                    resultado[clave][1] = max(resultado[clave][1], valor)

    return [
        (clave, valores[0], valores[1])
        for clave, valores in sorted(resultado.items())
    ]

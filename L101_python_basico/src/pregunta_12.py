# def pregunta_12():
#     """
#     Para cada letra de la primera columna (`letter`), sume todos los valores
#     numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
#     Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

#     Ejemplo del formato de la respuesta:

#         {"A": 177, "B": 187, "C": 114, ...}
#     """

#     raise NotImplementedError



import csv
import gzip

def pregunta_12():
    resultado = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            letra = fila[0]
            pares = fila[4].split(",")

            for par in pares:
                clave, valor = par.split(":")
                resultado[letra] = resultado.get(letra, 0) + int(valor)

    return dict(sorted(resultado.items()))

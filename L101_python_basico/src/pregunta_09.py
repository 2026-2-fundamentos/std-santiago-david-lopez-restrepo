# def pregunta_09():
#     """
#     Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
#     de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
#     claves en orden alfabético.

#     Ejemplo del formato de la respuesta:

#         {"aaa": 13, "bbb": 16, "ccc": 23, ...}
#     """

#     raise NotImplementedError



import csv
import gzip

def pregunta_09():
    conteo = {}

    with gzip.open("data/data.csv.gz", "rt", newline="") as archivo:
        filas = csv.reader(archivo, delimiter="\t")

        for fila in filas:
            pares = fila[4].split(",")

            for par in pares:
                clave = par.split(":")[0]
                conteo[clave] = conteo.get(clave, 0) + 1

    return dict(sorted(conteo.items()))

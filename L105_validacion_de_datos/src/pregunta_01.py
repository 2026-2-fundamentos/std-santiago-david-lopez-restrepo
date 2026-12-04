# def main():
#     """
#     Antes de limpiar o analizar un conjunto de datos, un analista debe
#     documentar qué problemas tiene. En este laboratorio usted no va a limpiar
#     `data/ventas.csv.gz`: va a construir un reporte de calidad que deje evidencia
#     de sus problemas, tal como están en el archivo.

#     Lea `data/ventas.csv.gz` sin modificar sus valores. Para trabajar con los
#     encabezados, normalícelos: páselos a minúsculas, elimine los espacios al
#     inicio y al final (y cualquier marca BOM) y reemplace los espacios
#     internos por `_`. Las columnas requeridas son `supplier_id`, `supplier`,
#     `country`, `city`, `purchase_date`, `amount`, `discount`, `weight`,
#     `units`, `unit_price` y `contact_email`.

#     Escriba el reporte en `submission/data_quality_report.json` con estas
#     claves:

#     - `row_count`: cantidad de filas de datos.
#     - `column_count`: cantidad de columnas.
#     - `missing_required_columns`: lista ordenada de columnas requeridas que no
#       están en el archivo.
#     - `unexpected_columns`: lista ordenada de columnas del archivo que no son
#       requeridas.
#     - `duplicate_row_count`: cantidad de filas idénticas a una fila anterior.
#     - `duplicate_supplier_id_row_count`: cantidad de filas cuyo `supplier_id`
#       aparece más de una vez (cuente todas esas filas, no solo las
#       repetidas).
#     - `missing_value_count_by_column`: diccionario con la cantidad de valores
#       faltantes de cada columna. Considere faltantes las celdas vacías y las
#       que contienen `N/A`.
#     - `invalid_email_count`: cantidad de valores de `contact_email` que no
#       tienen la forma `usuario@dominio.extension`.
#     - `invalid_unit_count`: cantidad de valores numéricos de `units` que no son
#       enteros positivos. Los valores faltantes no se cuentan aquí.
#     - `country_values`: lista ordenada de los valores distintos de `country`,
#       escritos exactamente como aparecen en el archivo.

#     La función también debe retornar el reporte como un diccionario.

#     Ejemplo del formato del reporte:

#         {
#           "row_count": 103,
#           "column_count": 11,
#           "missing_required_columns": [],
#           ...
#           "country_values": [" Colombia ", "CO", ...]
#         }
#     """

#     raise NotImplementedError

import pandas as pd
import json
import re
from pathlib import Path

def main():
    requeridas = [
        "supplier_id",
        "supplier",
        "country",
        "city",
        "purchase_date",
        "amount",
        "discount",
        "weight",
        "units",
        "unit_price",
        "contact_email"
    ]

    df = pd.read_csv(
        "data/ventas.csv.gz",
        compression="gzip",
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig"
    )

    # Normalizar encabezados
    df.columns = (
        df.columns
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    columnas = set(df.columns)

    # Columnas faltantes e inesperadas
    faltantes = sorted(set(requeridas) - columnas)
    inesperadas = sorted(columnas - set(requeridas))

    # Filas duplicadas
    duplicadas = int(df.duplicated().sum())

    # Supplier IDs duplicados
    if "supplier_id" in df.columns:
        ids = df["supplier_id"]
        ids_validos = ids[ids.str.strip().ne("") & ids.str.upper().ne("N/A")]
        duplicados_id = int(ids_validos.duplicated(keep=False).sum())
    else:
        duplicados_id = 0

    # Valores faltantes por columna
    valores_faltantes = {}

    for columna in df.columns:
        valores = df[columna].str.strip()
        valores_faltantes[columna] = int(
            (valores.eq("") | valores.str.upper().eq("N/A")).sum()
        )

    # Correos inválidos
    if "contact_email" in df.columns:
        patron_email = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        correos = df["contact_email"].str.strip()

        correos_invalidos = int(
            (~correos.str.fullmatch(patron_email) &
             correos.ne("") &
             correos.str.upper().ne("N/A")).sum()
        )
    else:
        correos_invalidos = 0

    # Unidades inválidas
    if "units" in df.columns:
        unidades = df["units"].str.strip()
        numericas = pd.to_numeric(unidades, errors="coerce")

        validas = unidades.ne("") & unidades.str.upper().ne("N/A")
        numericas_validas = numericas.notna() & validas

        unidades_invalidas = int(
            (numericas_validas & (
                (numericas <= 0) | (numericas % 1 != 0)
            )).sum()
        )
    else:
        unidades_invalidas = 0

    # Valores distintos de country
    if "country" in df.columns:
        paises = sorted(df["country"].unique().tolist())
    else:
        paises = []

    # Construir reporte
    reporte = {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "missing_required_columns": faltantes,
        "unexpected_columns": inesperadas,
        "duplicate_row_count": duplicadas,
        "duplicate_supplier_id_row_count": duplicados_id,
        "missing_value_count_by_column": valores_faltantes,
        "invalid_email_count": correos_invalidos,
        "invalid_unit_count": unidades_invalidas,
        "country_values": paises
    }

    # Guardar JSON
    salida = Path("submission")
    salida.mkdir(exist_ok=True)

    with open(salida / "data_quality_report.json", "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, ensure_ascii=False, indent=4)

    return reporte
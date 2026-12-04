# def pregunta_01():
#     """
#     El archivo data/solicitudes_de_credito.csv.gz contiene las solicitudes de
#     un programa de crédito, pero llegó sucio: tiene una columna de índice que
#     no pertenece a los datos, registros duplicados, registros incompletos y
#     valores que representan lo mismo escritos de formas distintas en los
#     campos de texto, las fechas, el estrato y el monto.

#     Su tarea es limpiarlo y guardar el resultado en
#     submission/solicitudes_de_credito.csv, usando punto y coma (;) como
#     separador y sin el índice de Pandas.

#     El archivo limpio debe cumplir lo siguiente:

#     - Contiene solamente las nueve columnas sexo, tipo_de_emprendimiento,
#       idea_negocio, barrio, estrato, comuna_ciudadano,
#       fecha_de_beneficio, monto_del_credito y línea_credito, en ese
#       orden.
#     - Los campos de texto están en minúsculas y sus palabras separadas por
#       espacios.
#     - estrato y monto_del_credito son números enteros, sin símbolos ni
#       separadores de miles.
#     - Todas las fechas de fecha_de_beneficio usan un mismo formato, por
#       ejemplo AAAA-MM-DD.
#     - No hay registros incompletos. La única excepción es
#       comuna_ciudadano: sus valores faltantes son parte de los datos
#       originales y deben conservarse.
#     - No hay registros duplicados.

#     Ejemplo del formato del archivo:

#         sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
#         femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
#         ...
#     """

#     raise NotImplementedError

from pathlib import Path

import pandas as pd


ACTIVITY_DIR = Path(__file__).resolve().parents[1]
COLUMNS = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "estrato",
    "comuna_ciudadano",
    "fecha_de_beneficio",
    "monto_del_credito",
    "línea_credito",
]
TEXT_COLUMNS = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "línea_credito",
]


def pregunta_01():
    data_path = ACTIVITY_DIR / "data" / "solicitudes_de_credito.csv.gz"
    output_path = ACTIVITY_DIR / "submission" / "solicitudes_de_credito.csv"

    df = pd.read_csv(
        data_path,
        sep=";",
        compression="gzip",
        dtype=str,
        keep_default_na=False,
    )
    df = df.iloc[:, 1:].copy()
    df.columns = COLUMNS

    for column in TEXT_COLUMNS:
        df[column] = (
            df[column]
            .str.lower()
            .str.replace("-", " ", regex=False)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
            .replace("", pd.NA)
        )

    df["estrato"] = pd.to_numeric(df["estrato"], errors="coerce").astype("Int64")
    df["comuna_ciudadano"] = pd.to_numeric(
        df["comuna_ciudadano"], errors="coerce"
    ).astype("Int64")

    amounts = (
        df["monto_del_credito"]
        .str.replace(r"[$,\s]", "", regex=True)
        .str.replace(r"\.0+$", "", regex=True)
    )
    df["monto_del_credito"] = pd.to_numeric(amounts, errors="coerce").astype("Int64")

    date_values = df["fecha_de_beneficio"]
    dates = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    for date_format in ("%d/%m/%Y", "%Y-%m-%d", "%Y/%m/%d"):
        dates = dates.fillna(
            pd.to_datetime(date_values, format=date_format, errors="coerce")
        )
    if dates.isna().any():
        raise ValueError("Se encontraron fechas de beneficio con formato inválido.")
    df["fecha_de_beneficio"] = dates.dt.strftime("%Y-%m-%d")

    required_columns = [column for column in COLUMNS if column != "comuna_ciudadano"]
    df = df.dropna(subset=required_columns)
    df = df.drop_duplicates()

    df = df[COLUMNS]
    df.to_csv(output_path, sep=";", index=False)

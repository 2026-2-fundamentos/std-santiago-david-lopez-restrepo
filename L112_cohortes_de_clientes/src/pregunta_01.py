# import pandas as pd


# def build_cohort_analysis() -> pd.DataFrame:
#     """
#     Una tienda quiere saber si sus clientes vuelven a comprar después de su
#     primera compra. Para responder, agrupe a los clientes en cohortes según
#     el mes de su primera compra y mida, mes a mes, qué proporción de cada
#     cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
#     orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

#     Use estas definiciones:

#     - `cohort_month`: el mes de la primera compra del cliente, escrito como
#       `AAAA-MM`.
#     - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
#       mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
#     - `active_customers`: la cantidad de clientes distintos de la cohorte que
#       compraron en ese período.
#     - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
#       clientes activos en el período 0.
#     - `retention_rate`: `active_customers` sobre `cohort_size`.

#     Genere dos archivos en `submission/`:

#     1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
#        `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
#        `retention_rate`, y una fila por cada combinación cohorte–período
#        observada, ordenadas por cohorte y período.

#     2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
#        con una fila por cohorte (eje vertical) y una columna por período
#        (eje horizontal). Muestre los valores como porcentajes. Los períodos
#        que todavía no se pueden observar para una cohorte no significan
#        retención cero: déjelos vacíos en el mapa.

#     La función también debe retornar la tabla de retención.

#     Ejemplo del formato de `cohort_retention.csv`:

#         cohort_month,period_index,active_customers,cohort_size,retention_rate
#         2022-01,0,100,100,1.0
#         2022-01,1,26,100,0.26
#         ...
#     """

#     raise NotImplementedError


import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def build_cohort_analysis() -> pd.DataFrame:

    # Leer datos
    df = pd.read_csv("data/sales.csv.gz", compression="gzip")

    # Convertir fecha a formato datetime
    df["OrderDate"] = pd.to_datetime(df["OrderDate"])

    # Obtener el mes de cada compra
    df["order_month"] = df["OrderDate"].dt.to_period("M")

    # Obtener el mes de primera compra de cada cliente
    first_purchase = (
        df.groupby("CustomerID")["order_month"]
        .min()
        .reset_index()
    )

    first_purchase = first_purchase.rename(
        columns={"order_month": "cohort_month"}
    )

    # Asociar cada compra con la cohorte del cliente
    df = df.merge(first_purchase, on="CustomerID", how="left")

    # Calcular los meses transcurridos desde la primera compra
    df["period_index"] = (
        (df["order_month"].dt.year - df["cohort_month"].dt.year) * 12
        + df["order_month"].dt.month
        - df["cohort_month"].dt.month
    )

    # Contar clientes distintos activos por cohorte y período
    cohort_retention = (
        df.groupby(["cohort_month", "period_index"])
        .agg(active_customers=("CustomerID", "nunique"))
        .reset_index()
    )

    # Obtener tamaño de cada cohorte (clientes del período 0)
    cohort_sizes = (
        cohort_retention[
            cohort_retention["period_index"] == 0
        ][["cohort_month", "active_customers"]]
        .rename(columns={"active_customers": "cohort_size"})
    )

    # Incorporar tamaño y calcular retención
    cohort_retention = cohort_retention.merge(
        cohort_sizes,
        on="cohort_month",
        how="left"
    )

    cohort_retention["retention_rate"] = (
        cohort_retention["active_customers"]
        / cohort_retention["cohort_size"]
    )

    # Formatear mes como AAAA-MM
    cohort_retention["cohort_month"] = (
        cohort_retention["cohort_month"].astype(str)
    )

    # Ordenar y seleccionar columnas
    cohort_retention = (
        cohort_retention
        .sort_values(["cohort_month", "period_index"])
        .reset_index(drop=True)
    )

    cohort_retention = cohort_retention[
        [
            "cohort_month",
            "period_index",
            "active_customers",
            "cohort_size",
            "retention_rate"
        ]
    ]

    # Crear carpeta de salida
    output = Path("submission")
    output.mkdir(exist_ok=True)

    # Guardar CSV
    cohort_retention.to_csv(
        output / "cohort_retention.csv",
        index=False
    )

    # Preparar datos para el mapa de calor
    heatmap_data = cohort_retention.pivot(
        index="cohort_month",
        columns="period_index",
        values="retention_rate"
    )

    # Crear mapa de calor
    fig, ax = plt.subplots(figsize=(14, 10))

    image = ax.imshow(
        heatmap_data,
        aspect="auto",
        cmap="YlGnBu",
        vmin=0,
        vmax=1
    )

    # Etiquetas
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte de primera compra")
    ax.set_title("Retención de clientes por cohorte")

    ax.set_xticks(range(len(heatmap_data.columns)))
    ax.set_xticklabels(heatmap_data.columns)

    ax.set_yticks(range(len(heatmap_data.index)))
    ax.set_yticklabels(heatmap_data.index)

    # Mostrar porcentajes en las celdas observadas
    for i in range(len(heatmap_data.index)):
        for j in range(len(heatmap_data.columns)):
            value = heatmap_data.iloc[i, j]

            if pd.notna(value):
                ax.text(
                    j, i,
                    f"{value:.0%}",
                    ha="center",
                    va="center"
                )

    # Barra de colores
    colorbar = fig.colorbar(image, ax=ax)
    colorbar.set_label("Tasa de retención")
    colorbar.ax.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, _: f"{x:.0%}")
    )

    fig.tight_layout()
    fig.savefig(
        output / "cohort_retention_heatmap.png",
        dpi=150
    )
    plt.close(fig)

    return cohort_retention

import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica las decisiones de limpieza de la auditoría (S4)."""
    df = df.copy()

    # EDUCATION 0, 5 y 6: no documentados o ambiguos -> se agrupan en 4 (others)
    df.loc[df["EDUCATION"].isin([0, 5, 6]), "EDUCATION"] = 4

    # MARRIAGE 0: no documentado -> se agrupa en 3 (others)
    df.loc[df["MARRIAGE"] == 0, "MARRIAGE"] = 3

    # BILL_AMT negativos: se mantienen (saldo a favor, posible señal de buen pagador)

    # PAY -2, -1 y 0: se mantienen (cada código tiene un riesgo distinto)

    return df

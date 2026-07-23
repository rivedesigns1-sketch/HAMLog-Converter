import pandas as pd


def convert_log(data):
    """
    Limpia y normaliza un HAM Log manteniendo
    estructura compatible ADIF.
    """

    required_columns = [
        "CALL",
        "QSO_DATE",
        "TIME_ON",
        "FREQ",
        "BAND",
        "MODE",
        "RST_SNT",
        "RST_RCVD",
        "OPERATOR"
    ]


    missing = []

    for column in required_columns:
        if column not in data.columns:
            missing.append(column)


    if missing:
        raise Exception(
            "Faltan columnas requeridas: "
            + ", ".join(missing)
        )


    converted = data[required_columns].copy()


    converted["CALL"] = (
        converted["CALL"]
        .astype(str)
        .str.upper()
        .str.strip()
    )


    converted["OPERATOR"] = (
        converted["OPERATOR"]
        .astype(str)
        .str.upper()
        .str.strip()
    )


    converted["MODE"] = (
        converted["MODE"]
        .astype(str)
        .str.upper()
        .str.strip()
    )


    converted["TIME_ON"] = (
        converted["TIME_ON"]
        .astype(str)
        .str.zfill(4)
    )


    return converted
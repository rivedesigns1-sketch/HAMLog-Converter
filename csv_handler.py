import pandas as pd


def load_csv(file_path):
    """
    Carga y valida un archivo CSV de registro HAM.
    """

    try:
        log_data = pd.read_csv(file_path)

    except Exception as error:
        raise Exception(
            f"No se pudo cargar el archivo CSV: {error}"
        )


    # Columnas requeridas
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


    # Verificar columnas faltantes
    missing_columns = [
        column for column in required_columns
        if column not in log_data.columns
    ]


    if missing_columns:
        raise Exception(
            "El archivo CSV no contiene las siguientes columnas:\n\n"
            + "\n".join(missing_columns)
        )


    # Verificar celdas vacías
    for column in required_columns:

        empty_rows = log_data[
            log_data[column].isna()
        ].index


        if len(empty_rows) > 0:

            row_number = empty_rows[0] + 2

            raise Exception(
                f"La columna '{column}' está vacía "
                f"en la fila {row_number}."
            )


    # Limpiar espacios
    log_data = log_data.apply(
        lambda column: column.astype(str).str.strip()
    )


    # Normalizar campos de texto
    uppercase_columns = [
        "CALL",
        "BAND",
        "MODE",
        "OPERATOR"
    ]


    for column in uppercase_columns:
        log_data[column] = (
            log_data[column]
            .str.upper()
        )


    return log_data
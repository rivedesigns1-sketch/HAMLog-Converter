from config import (
    PROGRAM_NAME,
    ADIF_VERSION,
)

def write_adif(data, filename):
    """
    Exporta un DataFrame HAM Log al formato ADIF estándar.
    """

    # Columnas obligatorias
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

    # Verificar que existan todas las columnas
    missing = [col for col in required_columns if col not in data.columns]

    if missing:
        raise ValueError(
            "Faltan las siguientes columnas en el CSV:\n\n"
            + "\n".join(missing)
        )

    with open(filename, "w", encoding="utf-8") as file:

        # Encabezado ADIF
        file.write(f"<ADIF_VER:{len(ADIF_VERSION)}>{ADIF_VERSION}\n")
        file.write(f"<PROGRAMID:{len(PROGRAM_NAME)}>{PROGRAM_NAME}\n")
        file.write("<EOH>\n\n")

        # Escribir cada QSO
        for index, row in data.iterrows():

            fields = {
                "CALL": str(row["CALL"]).strip().upper(),
                "QSO_DATE": str(row["QSO_DATE"]).strip(),
                "TIME_ON": str(row["TIME_ON"]).strip(),
                "FREQ": str(row["FREQ"]).strip(),
                "BAND": str(row["BAND"]).strip().upper(),
                "MODE": str(row["MODE"]).strip().upper(),
                "RST_SNT": str(row["RST_SNT"]).strip(),
                "RST_RCVD": str(row["RST_RCVD"]).strip(),
                "OPERATOR": str(row["OPERATOR"]).strip().upper(),
            }

            # Validar campos vacíos
            for campo, valor in fields.items():
                if valor == "":
                    raise ValueError(
                        f"La columna '{campo}' está vacía en la fila {index + 2}."
                    )

            # Escribir ADIF
            for tag, value in fields.items():
                file.write(f"<{tag}:{len(value)}>{value}\n")

            file.write("<EOR>\n\n")
import pandas as pd

from adif_writer import write_adif


data = pd.DataFrame(
    [
        {
            "CALL": "K1ABC",
            "QSO_DATE": "20260718",
            "TIME_ON": "2230",
            "FREQ": "14.250",
            "BAND": "20M",
            "MODE": "SSB",
            "RST_SNT": "59",
            "RST_RCVD": "59",
            "OPERATOR": "WP4TZY"
        }
    ]
)


write_adif(
    data,
    "WP4TZY_test.adi"
)


print(
    "Archivo ADIF creado correctamente"
)
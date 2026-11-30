import pandas as pd

from utils import proyeccion as pr


def test_m3_instruido_vs_sin_instruir_por_mes():
    ts = pd.Timestamp
    planif = pd.DataFrame({
        "so": ["SO-1", "SO-2", "SO-3", "SO-4"], "embarque": [None] * 4,
        "etd": [ts("2026-12-05"), ts("2026-12-20"), ts("2027-01-10"), ts("2027-01-15")],
        "m3": [10.0, 5.0, 7.0, 3.0], "fob_origen": [0.0] * 4, "estructura": [None] * 4,
        "estado_instruccion": ["Instruida", "Pendiente", "Sin clasificar", "Instruida"],
    })
    d = pr.base(None, planif, None)
    assert list(d["instruccion"]) == ["Instruido", "Sin instruir", "Sin instruir", "Instruido"]
    g = pr.por_instruccion(d, ts("2026-12-01")).set_index(["mes", "instruccion"])["m3"]
    assert g[(ts("2026-12-01"), "Instruido")] == 10 and g[(ts("2026-12-01"), "Sin instruir")] == 5
    assert g[(ts("2027-01-01"), "Instruido")] == 3 and g[(ts("2027-01-01"), "Sin instruir")] == 7
    tab = pr.mensual(d, ts("2026-12-01"))
    tot = tab.iloc[-1]
    assert tot["m3_instruido"] == 13 and tot["m3_sin_instruir"] == 12

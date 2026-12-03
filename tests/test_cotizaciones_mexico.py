import pandas as pd

from utils import negociar


def _cot():
    ts = pd.Timestamp
    return pd.DataFrame({
        "forwarder": ["A", "B", "A", "C"], "puerto": ["Ningbo", "Ningbo", "Ningbo", "Ningbo"],
        "tipo_ctnr": ["40 HQ"] * 4, "flete": [1000.0, 900.0, 2500.0, 2300.0],
        "destino": ["Argentina", "Argentina", "México", "México"],
        "validez_desde": [ts("2026-12-01"), ts("2026-12-01"), ts("2026-11-16"), ts("2026-11-16")],
        "validez_hasta": [ts("2026-12-15"), ts("2026-12-15"), ts("2026-11-30"), ts("2026-11-30")],
    })


def _hist():
    ts = pd.Timestamp
    return pd.DataFrame({"etd": [ts("2026-11-20"), ts("2026-11-25")], "tipo_ctnr": ["40 HQ", "40 HQ"],
                         "puerto": ["Ningbo", "Ningbo"], "destino": ["Argentina", "México"],
                         "contenedores": [1, 2], "forwarder": ["A", "C"]})


def test_cotizaciones_separadas_por_destino():
    t = pd.Timestamp("2026-12-03")
    ar, ag_ar = negociar.matriz(_hist(), _cot(), t, "curso", destino="Argentina")
    assert ar["menor"].iloc[0] == 900 and set(ag_ar) == {"A", "B"}
    # México no tiene tarifas vigentes hoy: la última tanda cargada.
    assert negociar.periodo(_cot(), t, "curso", "México").empty
    mx, ag_mx = negociar.matriz(_hist(), _cot(), t, "anterior", destino="México")
    assert mx["menor"].iloc[0] == 2300 and mx["contenedores"].iloc[0] == 2 and set(ag_mx) == {"A", "C"}

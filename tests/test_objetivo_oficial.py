import pandas as pd

from utils import objetivo


def _datos(meses):
    """meses = {mes: [(n, mediana) 2025, (n, mediana) 2026]} → una fila por SO con ese valor exacto."""
    filas = []
    for m, pares in meses.items():
        for y, (n, v) in zip((2025, 2026), pares):
            filas += [{"etd": pd.Timestamp(y, m, 10), "valor": float(v), "estructura": "Consolidado"}] * n
    return pd.DataFrame(filas)


def test_total_oficial_promedio_ponderado_de_medianas():
    d = _datos({1: [(287, 24), (720, 22)], 2: [(188, 32), (803, 27)], 3: [(74, 31.5), (351, 47)]})
    r = objetivo.vs_anio_anterior(d, pd.Timestamp("2026-04-05"), oficial=True)
    t = r["acumulado"].set_index("estructura").loc["Total"]
    assert abs(t["ant"] - (287 * 24 + 188 * 32 + 74 * 31.5) / 549) < 1e-9
    assert abs(t["act"] - (720 * 22 + 803 * 27 + 351 * 47) / 1874) < 1e-9
    assert t["n_ant"] == 549 and t["n_act"] == 1874


def test_sin_oficial_sigue_siendo_mediana_del_tramo():
    d = _datos({1: [(3, 10), (3, 8)], 2: [(5, 30), (1, 20)]})
    r = objetivo.vs_anio_anterior(d, pd.Timestamp("2026-03-05"))
    assert r["acumulado"].set_index("estructura").loc["Total", "ant"] == 30

import math
from src.triangulation.acoustic_tdoa import TdoaPair, solve_tdoa, SPEED_OF_SOUND


def test_tdoa_basic():
    origin_lat, origin_lon = 35.1495, -90.0490
    target_lat, target_lon = 35.1500, -90.0500
    m_lon = 111_320.0 * math.cos(math.radians(origin_lat))
    m_lat = 111_320.0
    sensors = [(35.1480, -90.0520), (35.1530, -90.0480), (35.1490, -90.0450)]
    pairs = []
    def dist(a, b):
        return math.hypot((b[1] - a[1]) * m_lon, (b[0] - a[0]) * m_lat)
    for i in range(len(sensors) - 1):
        a, b = sensors[i], sensors[i + 1]
        d = dist(b, (target_lat, target_lon)) - dist(a, (target_lat, target_lon))
        pairs.append(TdoaPair(a[0], a[1], b[0], b[1], d / SPEED_OF_SOUND * 1000.0))
    lat, lon, resid = solve_tdoa(pairs, origin_lat, origin_lon)
    assert abs(lat - target_lat) < 0.002
    assert abs(lon - target_lon) < 0.002

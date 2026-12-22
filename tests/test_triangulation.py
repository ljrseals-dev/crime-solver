import math
from src.triangulation.multi_view_geo import BearingRay, triangulate_bearings


def test_triangulate_bearings_accuracy():
    target_lat, target_lon = 35.1500, -90.0500
    origin_lat, origin_lon = 35.1495, -90.0490
    rays = []
    for (lat, lon) in [(35.1480, -90.0520), (35.1530, -90.0480), (35.1490, -90.0450)]:
        m_lon = 111_320.0 * math.cos(math.radians(origin_lat))
        dx = (target_lon - lon) * m_lon
        dy = (target_lat - lat) * 111_320.0
        bearing = math.degrees(math.atan2(dx, dy)) % 360
        rays.append(BearingRay(lat, lon, bearing, 1.0))
    fix = triangulate_bearings(rays, origin_lat, origin_lon)
    assert abs(fix.lat - target_lat) < 0.001
    assert abs(fix.lon - target_lon) < 0.001
    assert fix.cep_m < 50

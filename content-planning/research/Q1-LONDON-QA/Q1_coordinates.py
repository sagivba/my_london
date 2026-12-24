"""Reproducible London National Grid references and mapped geometry points."""
import argparse
import json
import re
from math import cos, radians

# EPSG:27700 inverse projection, EPSG:1314 OSGB36 to WGS 84 (6), lon/lat degrees.
# Fixed 2 m operation accuracy, excluding source accuracy. No OSTN15 or fallback.
PIPELINE = """
+proj=pipeline
+step +inv +proj=tmerc +lat_0=49 +lon_0=-2 +k=0.9996012717
+x_0=400000 +y_0=-100000 +ellps=airy
+step +proj=push +v_3
+step +proj=cart +ellps=airy
+step +proj=helmert +x=446.448 +y=-125.157 +z=542.06
+rx=0.15 +ry=0.247 +rz=0.842 +s=-20.489 +convention=position_vector
+step +inv +proj=cart +ellps=WGS84
+step +proj=pop +v_3
+step +proj=unitconvert +xy_in=rad +xy_out=deg
"""

def ngr_to_wgs84(ngr):
    from pyproj import Transformer

    # Only complete 1 m TQ grid references are accepted for this London batch.
    match = re.fullmatch(r"TQ\s?(\d{5})\s?(\d{5})", ngr.strip().upper())
    if not match:
        raise ValueError(f"Expected a full TQ grid reference: {ngr!r}")
    east = 500000 + int(match[1])
    north = 100000 + int(match[2])
    lon, lat = Transformer.from_pipeline(PIPELINE).transform(east, north, errcheck=True)
    return dict(ngr=f"TQ {match[1]} {match[2]}", easting=east, northing=north,
                lat=round(lat, 6), lon=round(lon, 6))

def footprint_point(vertices):
    """Return a representative point from one closed outer ring in London."""
    if len(vertices) < 4 or vertices[0] != vertices[-1]:
        raise ValueError("Expected a complete closed outer ring")
    origin_lat, origin_lon = vertices[0]
    points = [(lon - origin_lon, lat - origin_lat) for lat, lon in vertices]
    edges = list(zip(points, points[1:]))
    weights = [x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in edges]
    area_twice = sum(weights)
    if area_twice == 0:
        raise ValueError("Degenerate footprint")
    x = sum(w * (a[0] + b[0]) for w, (a, b) in zip(weights, edges)) / (3 * area_twice)
    y = sum(w * (a[1] + b[1]) for w, (a, b) in zip(weights, edges)) / (3 * area_twice)
    crossings = sum((y1 > y) != (y2 > y) and
                    x < (x2 - x1) * (y - y1) / (y2 - y1) + x1
                    for (x1, y1), (x2, y2) in edges)
    if crossings % 2:
        return round(y + origin_lat, 7), round(x + origin_lon, 7), "outer-ring centroid"
    lon_scale = cos(radians(origin_lat))
    nearest = min(points[:-1], key=lambda p: ((p[0] - x) * lon_scale)**2 + (p[1] - y)**2)
    return round(nearest[1] + origin_lat, 7), round(nearest[0] + origin_lon, 7), "mapped boundary vertex nearest centroid"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ngr", nargs="+")
    for ngr in parser.parse_args().ngr:
        print(json.dumps(ngr_to_wgs84(ngr)))

if __name__ == "__main__":
    main()

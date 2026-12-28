from pathlib import Path

import osmnx as ox
import pandas as pd

from src.map.download import BBOX

OUTPUT = Path("data/hospitals.csv")


def main():
    if OUTPUT.exists():
        print(OUTPUT, "already exists. Not overwriting your checked list.")
        return

    places = ox.features_from_bbox(BBOX, tags={"amenity": "hospital"})
    rows = []
    for _, place in places.iterrows():
        name = place.get("name:en")
        if pd.isna(name):
            name = place.get("name")
        if pd.isna(name):
            continue
        point = place.geometry.representative_point()
        rows.append({"name": name, "lat": point.y, "lon": point.x, "emergency": ""})

    table = pd.DataFrame(rows).drop_duplicates("name").sort_values("name")
    table.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print("Hospitals saved:", len(table))


if __name__ == "__main__":
    main()
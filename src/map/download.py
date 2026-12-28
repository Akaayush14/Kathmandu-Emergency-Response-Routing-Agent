from pathlib import Path
import osmnx as ox

# (west, south, east, north): main Kathmandu Valley area
BBOX = (85.20, 27.60, 85.48, 27.80)
OUTPUT = Path("data/kathmandu.graphml")


def main():
    print("Downloading roads, please wait...")
    graph = ox.graph_from_bbox(BBOX, network_type="drive")
    ox.save_graphml(graph, OUTPUT)
    print("Junctions:", len(graph.nodes))
    print("Road segments:", len(graph.edges))
    print("Saved to", OUTPUT)


if __name__ == "__main__":
    main()
import osmnx as ox

MAP_FILE = "data/kathmandu.graphml"

# Assumed average speeds in km/h, used where the map has no speed limit
SPEEDS = {
    "trunk": 35,
    "primary": 30,
    "secondary": 25,
    "tertiary": 22,
    "residential": 15,
}


def load_map():
    graph = ox.load_graphml(MAP_FILE)
    # Keep only junctions that can all reach each other
    graph = ox.truncate.largest_component(graph, strongly=True)
    graph = ox.routing.add_edge_speeds(graph, hwy_speeds=SPEEDS, fallback=20)
    return ox.routing.add_edge_travel_times(graph)


if __name__ == "__main__":
    graph = load_map()
    print("Junctions:", len(graph.nodes))
    print("Road segments:", len(graph.edges))
    _, _, road = next(iter(graph.edges(data=True)))
    print("Sample: length (m) =", round(road["length"]),
          "| speed (km/h) =", round(road["speed_kph"]),
          "| time (s) =", round(road["travel_time"], 1))
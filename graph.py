def build_graph(cities):
    graph = {}

    for city in cities:
        graph[city["city"]] = {}

    for city in cities:
        for neighbor in cities:
            if city != neighbor:
                graph[city["city"]][neighbor["city"]] = abs(city["x"] - neighbor["x"]) + abs(city["y"] - neighbor["y"])

    return graph
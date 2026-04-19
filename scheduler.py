from algorithms.dijkstra import dijkstra

def schedule_matches(graph, teams, start_city):
    distances = dijkstra(graph, start_city)

    schedule = []
    for team in teams:
        schedule.append((team["name"], distances.get(team["city"], 0)))

    return sorted(schedule, key=lambda x: x[1])
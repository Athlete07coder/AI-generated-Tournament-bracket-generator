import random

# ✅ FIXTURE GENERATION (till semi-finals)
def generate_fixtures(teams):
    rounds = []
    current_round = teams

    while len(current_round) > 2:
        matches = []
        next_round = []

        for i in range(0, len(current_round), 2):
            t1 = current_round[i]
            t2 = current_round[i + 1]

            match_name = f"{t1['name']} vs {t2['name']}"
            winner_placeholder = f"Winner of ({match_name})"

            matches.append((t1['name'], t2['name'], winner_placeholder))
            next_round.append({"name": winner_placeholder})

        rounds.append(matches)
        current_round = next_round

    return rounds


# ✅ TOURNAMENT SIMULATION
def run_tournament(rounds):
    results = []

    for round_matches in rounds:
        winners = []

        for match in round_matches:
            team1, team2, _ = match  # ✅ fix unpacking
            winner = random.choice([team1, team2])
            winners.append(winner)

        results.append(winners)

    return results
def create_groups(teams, group_size):
    groups = []
    for i in range(0, len(teams), group_size):
        groups.append(teams[i:i+group_size])
    return groups
import streamlit as st
import pandas as pd
import plotly.express as px
import random

from algorithms.sorting import merge_sort
from modules.groups import create_groups
from modules.tournament import run_tournament
from modules.scheduler import schedule_matches
from utils.graph import build_graph
from modules.tournament import generate_fixtures

st.set_page_config(page_title="Tournament AI", layout="wide")

st.title("🏆 AI Tournament System")

# Load Data
teams_df = pd.read_csv("data/teams.csv")
cities_df = pd.read_csv("data/cities.csv")

teams = teams_df.to_dict(orient="records")
cities = cities_df.to_dict(orient="records")

# Sidebar
st.sidebar.header("Controls")
group_size = st.sidebar.slider("Group Size", 2, 4, 2)
start_city = st.sidebar.selectbox("Start City", cities_df["city"])

# Button
if st.button("Run Tournament"):

    # Ranking
    sorted_teams = merge_sort(teams)

    st.subheader("Ranked Teams")
    st.dataframe(sorted_teams)

    # 📊 Strength Analysis
    st.subheader("📊 Team Strength Analysis")

    df_strength = pd.DataFrame(sorted_teams)

    fig = px.bar(
        df_strength,
        x="name",
        y="strength",
        title="Team Strength Comparison"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Groups
    groups = create_groups(sorted_teams, group_size)

    st.subheader("Groups")
    for i, g in enumerate(groups):
        st.write(f"Group {i+1}: {[t['name'] for t in g]}")

    # Graph
    graph = build_graph(cities)

    # Scheduling
    schedule = schedule_matches(graph, sorted_teams, start_city)

    st.subheader("Travel Optimization (Dijkstra)")
    st.dataframe(schedule)

    # Tournament
    rounds = generate_fixtures(sorted_teams)

    st.subheader("🌳 Tournament Bracket (Till Semi-Finals)")

cols = st.columns(len(rounds))

for i, round_matches in enumerate(rounds):
    with cols[i]:
        if i == len(rounds) - 1:
            st.markdown("### 🏁 Semi-Finals")
        else:
            st.markdown(f"### Round {i+1}")

        for match in round_matches:
            st.markdown(
                f"""
                🆚 {match[0]} vs {match[1]}  
                ➡️ {match[2]}
                ---
                """
            )
    
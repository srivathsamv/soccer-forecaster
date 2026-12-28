import streamlit as st
import pandas as pd
import joblib as jl

current_form = pd.read_csv("../web-data/current_form.csv", index_col="team")
current_matches = pd.read_csv("../data/cleaned/current_season.csv")
model = jl.load("../web-data/model.joblib")

PremierLeagueTeams = pd.read_csv("../web-data/PremierLeague 2026-2027 Teams.csv")
PremierLeagueTeams = PremierLeagueTeams.sort_values(by="Team", ascending=True)

teams = PremierLeagueTeams["Team"]

st.title("Premier League Match Forecaster")
home_team = st.selectbox("Home Team", teams)
home = current_form.loc[home_team].add_prefix("home_")

remaining_teams = [t for t in teams if t != home_team]

away_team = st.selectbox("Away Team", remaining_teams)
away = current_form.loc[away_team].add_prefix("away_")

st.write("Selected Match:", home_team, "vs", away_team)

match = pd.concat([home, away]).to_frame().T
match = match[model.feature_names_in_]

chances = model.predict_proba(match)[0]

result = dict(zip(model.classes_, chances))

col1, col2, col3 = st.columns(3)
col1.metric(f"{home_team} win", f"{result['H']:.1%}")
col2.metric("Draw", f"{result['D']:.1%}")
col3.metric(f"{away_team} win", f"{result['A']:.1%}")

st.subheader("Recent form (average of last 5 matches)")

comparison = current_form.loc[[home_team, away_team]].T
comparison.index = ["Goals scored", "Goals conceded", "Points", "Shots", "Shots on target"]
st.table(comparison.style.format("{:.1f}"))

latest = pd.to_datetime(current_matches["Date"]).max().strftime("%B %d, %Y")
with open("../web-data/last_updated.txt", "w") as f:
    f.write(latest)

with open("../web-data/last_updated.txt") as f:
    last_updated = f.read()

st.caption(f"Form uses matches up to {last_updated}.")
st.caption("On 375 matches from the 2025-26 season, the model's top pick was right 46.4% of the time, "
           "compared with 42.4% for always picking the home team. "
           "It may be overconfident when it strongly favors the away team.")
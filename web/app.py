import streamlit as st
import pandas as pd

PremierLeagueTeams = pd.read_csv("../web-data/PremierLeague 2026-2027 Teams.csv")
PremierLeagueTeams = PremierLeagueTeams.sort_values(by="Team", ascending=True)

teams = PremierLeagueTeams["Team"]

st.title("Premier League Match Forecaster")
home_team = st.selectbox("Home Team", teams)

remaining_teams = [t for t in teams if t != home_team]

away_team = st.selectbox("Away Team", remaining_teams)

st.write("Selected Match:", home_team, "vs", away_team)
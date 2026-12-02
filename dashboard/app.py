
import streamlit as st
import pandas as pd

from utils import (
    load_match_data,
    load_league_table,
    load_player_contributions
)


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Football Intelligence | EPL Analytics",
    page_icon="⚽",
    layout="wide"
)


# ---------------- LOAD DATA ----------------

@st.cache_data
def get_data():
    return (
        load_match_data(),
        load_league_table(),
        load_player_contributions()
    )


epl, league_table, players = get_data()


# ---------------- SIDEBAR ----------------

st.sidebar.title("⚽ Football Intelligence")

st.sidebar.caption("Premier League Analytics Platform")

selected_season = st.sidebar.selectbox(
    "Select Season",
    sorted(epl["Season"].unique(), reverse=True)
)


# ---------------- FILTER DATA ----------------

season_matches = epl[
    epl["Season"] == selected_season
].copy()

season_table = league_table[
    league_table["Season"] == selected_season
].copy().sort_values("Position")

season_players = players[
    players["season"] == selected_season
].copy()


# ---------------- HEADER ----------------

st.title("Football Intelligence Platform")

st.markdown(
    f"### Premier League {selected_season}"
)

st.caption(
    "Performance analytics, player intelligence, "
    "club comparisons and scouting insights."
)

st.divider()


# ---------------- SEASON METRICS ----------------

total_matches = len(season_matches)

total_goals = (
    season_matches["FTHG"].sum()
    + season_matches["FTAG"].sum()
)

average_goals = (
    total_goals / total_matches
    if total_matches else 0
)

home_wins = (season_matches["FTR"] == "H").sum()
draws = (season_matches["FTR"] == "D").sum()
away_wins = (season_matches["FTR"] == "A").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Matches", f"{total_matches:,}")
col2.metric("Total Goals", f"{total_goals:,}")
col3.metric("Goals / Match", f"{average_goals:.2f}")
col4.metric("Home Wins", f"{home_wins:,}")


# ---------------- LEAGUE LEADERS ----------------

st.divider()
st.subheader("Season Leaders")

if not season_table.empty:

    champion = season_table.iloc[0]

    strongest_attack = season_table.loc[
        season_table["GF"].idxmax()
    ]

    strongest_defense = season_table.loc[
        season_table["GA"].idxmin()
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "League Champion",
        champion["Team"],
        f"{int(champion['Pts'])} points"
    )

    col2.metric(
        "Most Goals Scored",
        strongest_attack["Team"],
        f"{int(strongest_attack['GF'])} goals"
    )

    col3.metric(
        "Fewest Goals Conceded",
        strongest_defense["Team"],
        f"{int(strongest_defense['GA'])} goals"
    )



# ---------------- PLAYER LEADERS ----------------

st.divider()
st.subheader("Player Leaders")

if not season_players.empty:

    top_goals = season_players["goals"].max()
    top_assists = season_players["assists"].max()

    goal_leaders = season_players[
        season_players["goals"] == top_goals
    ]

    assist_leaders = season_players[
        season_players["assists"] == top_assists
    ]

    player_col1, player_col2 = st.columns(2)

    with player_col1:
        st.markdown("**Top Goal Scorer(s)**")

        for _, player in goal_leaders.iterrows():
            st.metric(
                player["player"],
                f"{int(player['goals'])} goals",
                player["team"]
            )

    with player_col2:
        st.markdown("**Top Assist Provider(s)**")

        for _, player in assist_leaders.iterrows():
            st.metric(
                player["player"],
                f"{int(player['assists'])} assists",
                player["team"]
            )



# ---------------- MATCH OUTCOMES ----------------

st.divider()
st.subheader("Match Outcomes")

outcome_col1, outcome_col2, outcome_col3 = st.columns(3)

outcome_col1.metric("Home Wins", int(home_wins))
outcome_col2.metric("Draws", int(draws))
outcome_col3.metric("Away Wins", int(away_wins))

outcome_data = pd.DataFrame({
    "Outcome": ["Home Wins", "Draws", "Away Wins"],
    "Matches": [home_wins, draws, away_wins]
})

st.bar_chart(
    outcome_data,
    x="Outcome",
    y="Matches"
)


# ---------------- GOAL DISTRIBUTION ----------------

st.divider()
st.subheader("Goal Distribution")

home_goals = season_matches["FTHG"].sum()
away_goals = season_matches["FTAG"].sum()

goal_data = pd.DataFrame({
    "Team Type": ["Home Goals", "Away Goals"],
    "Goals": [home_goals, away_goals]
})

st.bar_chart(
    goal_data,
    x="Team Type",
    y="Goals"
)


# ---------------- LEAGUE TABLE ----------------

st.divider()
st.subheader("League Standings")

st.dataframe(
    season_table[
        [
            "Position",
            "Team",
            "MP",
            "W",
            "D",
            "L",
            "GF",
            "GA",
            "GD",
            "Pts"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Football Intelligence Platform | "
    "Historical Premier League Data | "
    "2020–21 to 2025–26"
)

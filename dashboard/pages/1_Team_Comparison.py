
import streamlit as st
import pandas as pd

from utils import load_team_intelligence


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Team Comparison | EPL Analytics",
    page_icon="⚽",
    layout="wide"
)


# ---------------- LOAD DATA ----------------

@st.cache_data
def get_team_data():
    return load_team_intelligence()


teams_df = get_team_data()


# ---------------- HEADER ----------------

st.title("Team Intelligence")
st.caption(
    "Compare Premier League clubs using attacking "
    "and defensive performance across available seasons."
)

st.divider()


# ---------------- TEAM SELECTION ----------------

team_names = sorted(teams_df["team"].unique())

default_teams = (
    teams_df.nlargest(2, "xG_Per_Match")["team"].tolist()
)

selected_teams = st.multiselect(
    "Select two teams to compare",
    options=team_names,
    default=default_teams,
    max_selections=2
)

if len(selected_teams) != 2:
    st.info("Select exactly two teams to compare.")
    st.stop()


comparison = (
    teams_df[teams_df["team"].isin(selected_teams)]
    .set_index("team")
    .loc[selected_teams]
)


# ---------------- TEAM OVERVIEW ----------------

st.subheader("Team Overview")

team_cols = st.columns(2)

for index, team_name in enumerate(selected_teams):
    team = comparison.loc[team_name]

    with team_cols[index]:
        st.markdown(f"### {team_name}")

        st.metric(
            "Seasons in dataset",
            int(team["seasons_attack"])
        )

        st.metric(
            "Matches analysed",
            int(team["matches_attack"])
        )

        st.metric(
            "Total points",
            f"{team['total_points']:,.0f}"
        )


# ---------------- ATTACKING COMPARISON ----------------

st.divider()
st.subheader("Attacking Intelligence")

attack_cols = st.columns(2)

attack_metrics = [
    ("xG Per Match", "xG_Per_Match"),
    ("Shots Per Match", "Shots_Per_Match"),
    ("Tracked Goals Per Match", "Tracked_Goals_Per_Match"),
]

for index, (label, column) in enumerate(attack_metrics):
    with attack_cols[index % 2]:
        st.markdown(f"**{label}**")

        chart_data = (
            comparison[[column]]
            .rename(columns={column: label})
        )

        st.bar_chart(chart_data)


# ---------------- DEFENSIVE COMPARISON ----------------

st.divider()
st.subheader("Defensive Intelligence")

defense_metrics = [
    ("Opponent xG Per Match", "Opponent_xG_Per_Match"),
    ("Shots Faced Per Match", "Shots_Faced_Per_Match"),
    (
        "Tracked Goals Conceded Per Match",
        "Tracked_Goals_Conceded_Per_Match"
    ),
]

defense_cols = st.columns(2)

for index, (label, column) in enumerate(defense_metrics):
    with defense_cols[index % 2]:
        st.markdown(f"**{label}**")

        chart_data = (
            comparison[[column]]
            .rename(columns={column: label})
        )

        st.bar_chart(chart_data)


# ---------------- FINISHING COMPARISON ----------------

st.divider()
st.subheader("Finishing Performance")

st.caption(
    "Tracked goals and xG are taken from the tracked-shot dataset. "
    "The difference is provisional because tracked-shot event coverage "
    "does not fully reconcile with official match goals."
)

finishing_cols = st.columns(2)

for index, team_name in enumerate(selected_teams):
    team = comparison.loc[team_name]

    with finishing_cols[index]:
        st.markdown(f"**{team_name}**")

        st.metric(
            "Tracked Goals Above xG",
            f"{team['Goals_Above_xG']:+.2f}"
        )

        st.metric(
            "Attack Profile",
            team["Attack_Profile"]
        )


# ---------------- COMPARISON TABLE ----------------

st.divider()
st.subheader("Detailed Comparison")

display_columns = {
    "seasons_attack": "Seasons",
    "total_shots": "Total Shots",
    "total_xG": "Total xG",
    "tracked_goals": "Tracked Goals",
    "xG_Per_Match": "xG / Match",
    "Shots_Per_Match": "Shots / Match",
    "Opponent_xG_Per_Match": "Opponent xG / Match",
    "Shots_Faced_Per_Match": "Shots Faced / Match",
    "Tracked_Goals_Conceded_Per_Match": "Tracked Goals Conceded / Match",
}

display_table = (
    comparison[list(display_columns)]
    .rename(columns=display_columns)
    .reset_index()
    .rename(columns={"team": "Team"})
)

st.dataframe(
    display_table.round(3),
    use_container_width=True,
    hide_index=True
)


# ---------------- DATA NOTES ----------------

st.divider()

with st.expander("About this data"):
    st.markdown("""
    - Statistics are aggregated across the seasons available for each club.
    - Clubs may have different numbers of seasons due to promotion and relegation.
    - xG means Expected Goals.
    - Opponent xG measures the expected goals faced by a team.
    - Tracked-shot metrics exclude commentary-only shot records.
    - Goals above xG is a descriptive finishing indicator, not a
      definitive measure of individual finishing ability.
    """)

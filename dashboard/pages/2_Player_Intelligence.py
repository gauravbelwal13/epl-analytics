
import streamlit as st
import pandas as pd

from utils import load_player_contributions


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Player Intelligence | EPL Analytics",
    page_icon="👤",
    layout="wide"
)


# ---------------- LOAD DATA ----------------

@st.cache_data
def get_player_data():
    return load_player_contributions()


players_df = get_player_data()


# ---------------- HEADER ----------------

st.title("Player Intelligence")
st.caption(
    "Explore player performance, attacking contributions "
    "and finishing statistics."
)

st.divider()


# ---------------- FILTERS ----------------

seasons = sorted(players_df["season"].unique())

selected_season = st.selectbox(
    "Select Season",
    seasons,
    index=len(seasons) - 1
)

season_data = players_df[
    players_df["season"] == selected_season
].copy()

teams = ["All Teams"] + sorted(season_data["team"].unique())

selected_team = st.selectbox(
    "Select Team",
    teams
)

if selected_team != "All Teams":
    season_data = season_data[
        season_data["team"] == selected_team
    ].copy()


# ---------------- PLAYER THRESHOLD ----------------

ranking_options = {
    "All players": 0,
    "Minimum 450 minutes": 450,
    "Standard (900 minutes)": 900,
    "High confidence (1350 minutes)": 1350
}

selected_threshold = st.selectbox(
    "Ranking Eligibility",
    options=list(ranking_options.keys()),
    index=2
)

min_minutes = ranking_options[selected_threshold]


eligible_players = season_data[
    season_data["minutes"] >= min_minutes
].copy()


# ---------------- SEASON KPIs ----------------

st.divider()
st.subheader("Player Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Players",
    season_data["player_id"].nunique()
)

col2.metric(
    "Goals",
    int(season_data["goals"].sum())
)

col3.metric(
    "Assists",
    int(season_data["assists"].sum())
)

col4.metric(
    "Minutes Played",
    f"{season_data['minutes'].sum():,}"
)


# ---------------- TOP SCORERS ----------------

st.divider()
st.subheader("Top Goal Scorers")

top_scorers = (
    eligible_players
    .sort_values("Goals_Per_90", ascending=False)
    .head(10)
    [["player", "team", "goals", "minutes", "Goals_Per_90"]]
)

st.dataframe(
    top_scorers.round(3),
    use_container_width=True,
    hide_index=True
)


# ---------------- TOP PLAYMAKERS ----------------

st.divider()
st.subheader("Top Playmakers")

top_playmakers = (
    eligible_players
    .sort_values("Assists_Per_90", ascending=False)
    .head(10)
    [["player", "team", "assists", "minutes", "Assists_Per_90"]]
)

st.dataframe(
    top_playmakers.round(3),
    use_container_width=True,
    hide_index=True
)


# ---------------- GOAL CONTRIBUTIONS ----------------

st.divider()
st.subheader("Goal Contributions")

top_contributors = (
    eligible_players
    .sort_values("Goal_Contributions_Per_90", ascending=False)
    .head(10)
    [["player", "team", "goals", "assists",
      "goal_contributions", "Goal_Contributions_Per_90"]]
)

st.dataframe(
    top_contributors.round(3),
    use_container_width=True,
    hide_index=True
)


# ---------------- FINISHING ANALYSIS ----------------

st.divider()
st.subheader("Finishing Performance")

st.caption(
    "This section includes only players with tracked-shot xG data. "
    "Goals above xG is provisional because tracked-shot coverage "
    "does not fully reconcile with official match goals."
)

finishing_data = eligible_players[
    eligible_players["total_xg"].notna()
].copy()

if not finishing_data.empty:

    top_finishers = (
        finishing_data
        .sort_values("Goals_Above_xG", ascending=False)
        .head(10)
        [[
            "player",
            "team",
            "goals",
            "total_xg",
            "Goals_Above_xG",
            "total_shots"
        ]]
    )

    st.dataframe(
        top_finishers.round(3),
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No tracked-shot xG records for the selected filters.")


# ---------------- PLAYER PROFILE ----------------

st.divider()
st.subheader("Player Profile")

if not season_data.empty:

    player_options = (
        season_data[["player_id", "player", "team"]]
        .drop_duplicates("player_id")
        .sort_values("player")
    )

    selected_player_id = st.selectbox(
        "Choose a player",
        player_options["player_id"].tolist(),
        format_func=lambda player_id: (
            f"{player_options.loc[player_options['player_id'] == player_id, 'player'].iloc[0]} "
            f"({player_options.loc[player_options['player_id'] == player_id, 'team'].iloc[0]})"
        )
    )

    player = season_data[
        season_data["player_id"] == selected_player_id
    ].iloc[0]

    st.markdown(f"### {player['player']}")

    profile_col1, profile_col2, profile_col3, profile_col4 = (
        st.columns(4)
    )

    profile_col1.metric("Goals", int(player["goals"]))
    profile_col2.metric("Assists", int(player["assists"]))
    profile_col3.metric("Appearances", int(player["appearances"]))
    profile_col4.metric("Minutes", f"{int(player['minutes']):,}")

    st.markdown("**Performance Metrics**")

    metrics = pd.DataFrame({
        "Metric": [
            "Goals per 90",
            "Assists per 90",
            "Goal Contributions per 90",
            "xG per 90"
        ],
        "Value": [
            player["Goals_Per_90"],
            player["Assists_Per_90"],
            player["Goal_Contributions_Per_90"],
            player["xG_Per_90"]
        ]
    })

    st.dataframe(
        metrics.round(3),
        use_container_width=True,
        hide_index=True
    )

    if pd.notna(player["total_xg"]):
        st.metric(
            "Goals Above xG",
            f"{player['Goals_Above_xG']:+.2f}"
        )
    else:
        st.info("Tracked-shot xG data is unavailable for this player.")

    st.caption(
        f"Attacking profile: {player['Attacking_Profile']}"
    )

else:
    st.info("No players found for the selected filters.")


# ---------------- DATA NOTES ----------------

st.divider()

with st.expander("About Player Statistics"):
    st.markdown("""
    - Per-90 metrics normalize performance by minutes played.
    - Minimum minutes filtering helps reduce small-sample rankings.
    - Player identity uses player_id, not player name alone.
    - Missing xG values are not treated as zero.
    - Goals above xG is a provisional descriptive metric.
    """)


import streamlit as st
import pandas as pd

from utils import load_scouting_data


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Scouting Intelligence | EPL Analytics",
    page_icon="🔎",
    layout="wide"
)


# ---------------- LOAD DATA ----------------

@st.cache_data
def get_scouting_data():
    return load_scouting_data()

players = get_scouting_data()


# ---------------- HEADER ----------------

st.title("Scouting Intelligence")
st.caption(
    "Discover players through performance metrics, "
    "attacking output and expected goals."
)

st.divider()


# ---------------- FILTERS ----------------

st.subheader("Scouting Filters")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    selected_season = st.selectbox(
        "Season",
        ["All Seasons"] + sorted(players["season"].unique().tolist())
    )

    selected_team = st.selectbox(
        "Club",
        ["All Clubs"] + sorted(players["team"].unique().tolist())
    )

with filter_col2:
    selected_profile = st.selectbox(
        "Attacking Profile",
        ["All Profiles"] + sorted(
            players["Attacking_Profile"].dropna().unique().tolist()
        )
    )



# ---------------- POSITION FILTER ----------------

st.divider()
st.markdown("**Recruitment Filters**")

position_col, age_col = st.columns(2)

with position_col:
    position_options = (
        ["All Positions"]
        + sorted(players["position"].dropna().unique().tolist())
    )

    selected_position = st.selectbox(
        "Playing Position",
        position_options
    )

    include_unknown_position = st.checkbox(
        "Include players with unknown position",
        value=True
    )


with age_col:
    st.markdown("**Age Range**")

    age_min_col, age_max_col = st.columns(2)

    with age_min_col:
        selected_min_age = st.number_input(
            "Minimum age",
            min_value=15,
            max_value=45,
            value=18,
            step=1
        )

    with age_max_col:
        selected_max_age = st.number_input(
            "Maximum age",
            min_value=15,
            max_value=45,
            value=30,
            step=1
        )

    include_unknown_age = st.checkbox(
        "Include players with unknown age",
        value=False
    )

    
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



# ---------------- APPLY FILTERS ----------------


# ---------------- APPLY FILTERS ----------------

filtered = players.copy()

# Season filter
if selected_season != "All Seasons":
    filtered = filtered[
        filtered["season"] == selected_season
    ]

# Club filter
if selected_team != "All Clubs":
    filtered = filtered[
        filtered["team"] == selected_team
    ]

# Attacking profile filter
if selected_profile != "All Profiles":
    filtered = filtered[
        filtered["Attacking_Profile"] == selected_profile
    ]

# Position filter
if selected_position == "All Positions":
    if not include_unknown_position:
        filtered = filtered[
            filtered["position"].notna()
        ]
else:
    position_mask = (
        filtered["position"] == selected_position
    )

    if include_unknown_position:
        position_mask |= filtered["position"].isna()

    filtered = filtered[position_mask]

# Age validation
if selected_min_age > selected_max_age:
    st.error("Minimum age cannot be greater than maximum age.")
    st.stop()

# Age filter
age_mask = filtered["Age"].between(
    selected_min_age,
    selected_max_age
)

if include_unknown_age:
    age_mask |= filtered["Age"].isna()

filtered = filtered[age_mask]

# Minimum minutes filter
filtered = filtered[
    filtered["minutes"] >= min_minutes
].copy()

# ---------------- RANKING OPTIONS ----------------

ranking_options = {
    "Goals per 90": "Goals_Per_90",
    "Assists per 90": "Assists_Per_90",
    "Goal Contributions per 90": "Goal_Contributions_Per_90",
    "Expected Goals per 90": "xG_Per_90",
    "Goals Above xG": "Goals_Above_xG",
    "Total Goals": "goals",
    "Total Assists": "assists"
}

rank_col1, rank_col2 = st.columns(2)

with rank_col1:
    ranking_label = st.selectbox(
        "Rank Players By",
        list(ranking_options.keys())
    )

with rank_col2:
    minimum_appearances = st.number_input(
        "Minimum Appearances",
        min_value=0,
        max_value=38,
        value=5,
        step=1
    )


# ---------------- FINAL SCOUTING DATA ----------------

ranking_column = ranking_options[ranking_label]

scouting_results = filtered[
    filtered["appearances"] >= minimum_appearances
].copy()

scouting_results = scouting_results.dropna(
    subset=[ranking_column]
)

scouting_results = scouting_results.sort_values(
    ranking_column,
    ascending=False
)


# ---------------- OVERVIEW ----------------

st.divider()
st.subheader("Scouting Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Eligible Records",
    f"{len(scouting_results):,}"
)

col2.metric(
    "Unique Players",
    scouting_results["player_id"].nunique()
)

col3.metric(
    "Total Goals",
    f"{scouting_results['goals'].sum():,}"
)

col4.metric(
    "Total Assists",
    f"{scouting_results['assists'].sum():,}"
)


# ---------------- PLAYER RANKINGS ----------------

st.divider()
st.subheader(f"Player Rankings: {ranking_label}")

if not scouting_results.empty:

    ranking_display = scouting_results[
        [
            "player_id",
            "player",
            "team",
            "season",
            "appearances",
            "minutes",
            "goals",
            "assists",
            "Goals_Per_90",
            "Assists_Per_90",
            "Goal_Contributions_Per_90",
            "total_xg",
            "Goals_Above_xG",
            "Attacking_Profile"
        ]
    ].rename(columns={
        "player_id": "Player ID",
        "player": "Player",
        "team": "Club",
        "season": "Season",
        "appearances": "Appearances",
        "minutes": "Minutes",
        "goals": "Goals",
        "assists": "Assists",
        "Goals_Per_90": "Goals / 90",
        "Assists_Per_90": "Assists / 90",
        "Goal_Contributions_Per_90": "Contributions / 90",
        "total_xg": "Total xG",
        "Goals_Above_xG": "Goals Above xG",
        "Attacking_Profile": "Profile"
    })

    st.dataframe(
        ranking_display.round(3),
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No players match the selected scouting criteria.")


# ---------------- TOP 10 CHART ----------------

st.divider()
st.subheader("Top 10 Candidates")

if not scouting_results.empty:

    top_candidates = scouting_results.head(10).copy()

    chart_data = (
        top_candidates[
            ["player", ranking_column]
        ]
        .set_index("player")
        .sort_values(ranking_column)
    )

    st.bar_chart(chart_data)

    st.caption(
        f"Ranked by {ranking_label}. "
        "Only players matching the current filters are included."
    )


# ---------------- PLAYER DETAILS ----------------

st.divider()
st.subheader("Candidate Profile")

if not scouting_results.empty:

    candidate_options = (
        scouting_results[
            ["player_id", "player", "team", "season"]
        ]
        .drop_duplicates()
        .sort_values(["player", "season"])
    )

    candidate_ids = candidate_options.index.tolist()

    selected_index = st.selectbox(
        "Select a candidate",
        candidate_ids,
        format_func=lambda index: (
            f"{candidate_options.loc[index, 'player']} | "
            f"{candidate_options.loc[index, 'team']} | "
            f"{candidate_options.loc[index, 'season']}"
        )
    )

    candidate = scouting_results.loc[
        candidate_options.loc[selected_index].name
    ]

    st.markdown(f"### {candidate['player']}")

    st.caption(
        f"{candidate['team']} | {candidate['season']} | "
        f"Player ID: {candidate['player_id']}"
    )

    profile_col1, profile_col2, profile_col3, profile_col4 = (
        st.columns(4)
    )

    profile_col1.metric("Goals", int(candidate["goals"]))
    profile_col2.metric("Assists", int(candidate["assists"]))
    profile_col3.metric("Minutes", f"{int(candidate['minutes']):,}")
    profile_col4.metric("Appearances", int(candidate["appearances"]))

    metric_col1, metric_col2, metric_col3 = st.columns(3)

    metric_col1.metric(
        "Goals / 90",
        f"{candidate['Goals_Per_90']:.3f}"
    )

    metric_col2.metric(
        "Assists / 90",
        f"{candidate['Assists_Per_90']:.3f}"
    )

    metric_col3.metric(
        "Contributions / 90",
        f"{candidate['Goal_Contributions_Per_90']:.3f}"
    )

    if pd.notna(candidate["total_xg"]):
        xg_col1, xg_col2 = st.columns(2)

        xg_col1.metric(
            "Expected Goals",
            f"{candidate['total_xg']:.2f}"
        )

        xg_col2.metric(
            "Goals Above xG",
            f"{candidate['Goals_Above_xG']:+.2f}"
        )
    else:
        st.info("Tracked-shot xG data is unavailable for this player.")

    st.write(
        "Attacking Profile:",
        candidate["Attacking_Profile"]
    )


# ---------------- PLAYER COMPARISON ----------------

st.divider()
st.subheader("Player Comparison")

if len(scouting_results) >= 2:

    comparison_data = (
        scouting_results
        .drop_duplicates(["player_id", "season", "team"])
        .reset_index(drop=True)
    )

    comparison_col1, comparison_col2 = st.columns(2)

    def player_label(index):
        player = comparison_data.iloc[index]
        age = (
            f"{int(player['Age'])} years"
            if pd.notna(player["Age"])
            else "Age unknown"
        )

        return (
            f"{player['player']} | {player['team']} | "
            f"{player['season']} | {age}"
        )

    with comparison_col1:
        first_player_index = st.selectbox(
            "First Player",
            comparison_data.index.tolist(),
            format_func=player_label,
            key="comparison_player_one"
        )

    with comparison_col2:
        second_options = [
            i for i in comparison_data.index
            if i != first_player_index
        ]

        second_player_index = st.selectbox(
            "Second Player",
            second_options,
            format_func=player_label,
            key="comparison_player_two"
        )

    first_player = comparison_data.iloc[first_player_index]
    second_player = comparison_data.iloc[second_player_index]

    st.divider()

    metric_definitions = [
        ("Age", "Age", "years"),
        ("Goals", "goals", ""),
        ("Assists", "assists", ""),
        ("Goals / 90", "Goals_Per_90", ""),
        ("Assists / 90", "Assists_Per_90", ""),
        ("Contributions / 90", "Goal_Contributions_Per_90", ""),
        ("Expected Goals", "total_xg", ""),
        ("Minutes", "minutes", ""),
        ("Appearances", "appearances", "")
    ]

    st.markdown(
        f"### {first_player['player']} vs "
        f"{second_player['player']}"
    )

    header_col1, header_col2 = st.columns(2)

    header_col1.markdown(f"**{first_player['team']}**")
    header_col2.markdown(f"**{second_player['team']}**")

    for label, column, suffix in metric_definitions:

        value1 = first_player[column]
        value2 = second_player[column]

        metric_col1, metric_col2 = st.columns(2)

        def format_value(value, suffix):
            if pd.isna(value):
                return "N/A"

            if column in ["minutes", "appearances", "goals", "assists"]:
                return f"{int(value):,} {suffix}".strip()

            return f"{value:.2f} {suffix}".strip()

        metric_col1.metric(
            label,
            format_value(value1, suffix)
        )

        metric_col2.metric(
            label,
            format_value(value2, suffix)
        )

else:
    st.info(
        "At least two eligible player records are required for comparison."
    )


# ---------------- DATA LIMITATIONS ----------------

st.divider()

with st.expander("Scouting methodology and limitations"):
    st.markdown("""
    - Each record represents a player in a particular season and club.
    - Player ID is used to distinguish players with identical names.
    - Per-90 metrics normalize output by minutes played.
    - Minimum minutes and appearances help reduce small-sample rankings.
    - Missing xG is excluded from xG-based rankings, not treated as zero.
    - Attacking profiles use heuristic thresholds, not official scouting grades.
    - Age, position, contract status, wages and transfer values are not
      included in this dataset.
    - Goals above xG is provisional because tracked-shot coverage does
      not fully reconcile with official match goals.
    """)

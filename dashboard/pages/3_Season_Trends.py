
import streamlit as st
import pandas as pd

from utils import load_team_season_trends, load_team_trend_summary


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Season Trends | EPL Analytics",
    page_icon="📈",
    layout="wide"
)


# ---------------- LOAD DATA ----------------

@st.cache_data
def get_trend_data():
    return load_team_season_trends(), load_team_trend_summary()


team_trends, trend_summary = get_trend_data()


# ---------------- HEADER ----------------

st.title("Premier League Season Trends")
st.caption(
    "Track club performance, progress and decline "
    "across consecutive Premier League seasons."
)

st.divider()


# ---------------- TREND OVERVIEW ----------------

st.subheader("Club Trend Overview")

profile_counts = (
    trend_summary["Trend_Profile"]
    .value_counts()
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Improving Clubs",
    int(profile_counts.get("Improving", 0))
)

col2.metric(
    "Declining Clubs",
    int(profile_counts.get("Declining", 0))
)

col3.metric(
    "Mixed / Stable Clubs",
    int(profile_counts.get("Mixed / Stable", 0))
)


# ---------------- CLUB SELECTION ----------------

st.divider()
st.subheader("Individual Club Analysis")

team_names = sorted(team_trends["Team"].unique())

selected_team = st.selectbox(
    "Select a Club",
    team_names
)

club_data = (
    team_trends[
        team_trends["Team"] == selected_team
    ]
    .sort_values("Season_End_Year")
    .copy()
)

club_summary = trend_summary[
    trend_summary["Team"] == selected_team
]

if not club_summary.empty:
    summary = club_summary.iloc[0]

    st.markdown(f"### {selected_team}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Overall Trend",
        summary["Trend_Profile"]
    )

    col2.metric(
        "Average Points Change",
        f"{summary['average_points_change']:+.2f}"
    )

    col3.metric(
        "Consecutive Transitions",
        int(summary["consecutive_transitions"])
    )


# ---------------- POINTS TREND ----------------

st.divider()
st.subheader("Points Across Seasons")

points_chart = (
    club_data[["Season", "Pts"]]
    .set_index("Season")
)

st.line_chart(
    points_chart,
    y="Pts"
)


# ---------------- SEASON-TO-SEASON CHANGES ----------------

st.divider()
st.subheader("Season-to-Season Performance")

change_data = club_data[
    club_data["Points_Change"].notna()
].copy()

if not change_data.empty:

    change_col1, change_col2 = st.columns(2)

    with change_col1:
        st.markdown("**Points Change**")

        st.bar_chart(
            change_data.set_index("Season")[["Points_Change"]]
        )

    with change_col2:
        st.markdown("**League Position Improvement**")

        st.bar_chart(
            change_data.set_index("Season")[["Position_Improvement"]]
        )

    st.caption(
        "Positive position improvement means the club moved up "
        "the league table. Negative means it moved down."
    )

else:
    st.info(
        "No consecutive-season comparison is available "
        "for this club in the dataset."
    )


# ---------------- GOAL PERFORMANCE ----------------

st.divider()
st.subheader("Attacking and Defensive Trends")

goal_col1, goal_col2 = st.columns(2)

with goal_col1:
    st.markdown("**Goals Scored**")

    st.line_chart(
        club_data.set_index("Season")[["GF"]]
    )

with goal_col2:
    st.markdown("**Goals Conceded**")

    st.line_chart(
        club_data.set_index("Season")[["GA"]]
    )


# ---------------- SEASON HISTORY ----------------

st.divider()
st.subheader("Season History")

history_columns = [
    "Season",
    "Position",
    "MP",
    "W",
    "D",
    "L",
    "GF",
    "GA",
    "GD",
    "Pts",
    "Points_Change",
    "Position_Improvement"
]

st.dataframe(
    club_data[history_columns].round(2),
    use_container_width=True,
    hide_index=True
)


# ---------------- LEAGUE TREND RANKINGS ----------------

st.divider()
st.subheader("Club Progress Rankings")

ranking_col1, ranking_col2 = st.columns(2)

with ranking_col1:
    st.markdown("**Largest Points Improvements**")

    best_improvements = (
        team_trends[
            team_trends["Points_Change"].notna()
        ]
        .nlargest(10, "Points_Change")
        [["Team", "Season", "Points_Change"]]
    )

    st.dataframe(
        best_improvements,
        use_container_width=True,
        hide_index=True
    )

with ranking_col2:
    st.markdown("**Largest Points Declines**")

    biggest_declines = (
        team_trends[
            team_trends["Points_Change"].notna()
        ]
        .nsmallest(10, "Points_Change")
        [["Team", "Season", "Points_Change"]]
    )

    st.dataframe(
        biggest_declines,
        use_container_width=True,
        hide_index=True
    )


# ---------------- CLUB TREND SUMMARY ----------------

st.divider()
st.subheader("Overall Club Trend Classification")

summary_display = trend_summary.sort_values(
    "average_points_change",
    ascending=False
)

st.dataframe(
    summary_display,
    use_container_width=True,
    hide_index=True
)


# ---------------- DATA NOTES ----------------

with st.expander("How to interpret these trends"):
    st.markdown("""
    - Points change compares consecutive seasons only.
    - Clubs are not compared across gaps caused by promotion or relegation.
    - Positive position improvement means a better league position.
    - Improving / Declining classification is based on the number
      of improving versus declining transitions.
    - A club can be classified as Improving while its average
      points change is negative.
    - These are historical performance indicators, not predictions.
    """)

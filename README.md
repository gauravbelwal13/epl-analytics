# ⚽ Football Intelligence Platform

An interactive Premier League analytics platform built with Python, Pandas and Streamlit. Explore team performance, player statistics, attacking and defensive metrics, expected goals (xG), season trends and scouting insights.

## 🚀 Live Dashboard

Coming soon: Streamlit Community Cloud deployment.

## 📊 Features

### 1. League Overview
- Season-wise Premier League standings
- Points, wins, draws and losses
- Goals scored and conceded
- Top scorers and assist leaders
- Match outcome analysis

### 2. Team Comparison
- Compare two clubs across attacking and defensive metrics
- Expected goals (xG) per match
- Shots per match
- Opponent xG and shots faced
- Tracked goals versus tracked xG

### 3. Player Intelligence
- Player statistics and performance rankings
- Goals and assists per 90 minutes
- Goal contributions
- Player performance trends
- Finishing analysis using xG

### 4. Season Trends
- Club performance across seasons
- Points progression
- Improvements and declines
- Goals scored and conceded trends

### 5. Scouting Intelligence
- Filter players by club, season, position and age
- Minimum playing-time filters
- Attacking performance rankings
- Player comparison
- Scouting-oriented performance indicators

## 🛠️ Technology Stack

- Python
- Pandas
- Streamlit
- Matplotlib
- SQLite
- Jupyter Notebook
- Git and GitHub

## 📁 Project Structure

```text
epl-analytics/
├── dashboard/
│   ├── app.py
│   ├── utils.py
│   └── pages/
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
├── notebooks/
├── scripts/
├── src/
├── reports/
├── tests/
├── requirements.txt
└── README.md
```

## 💻 Run Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd epl-analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run dashboard/app.py
```

## 📈 Dataset

The project analyzes six Premier League seasons:

- 2020–21
- 2021–22
- 2022–23
- 2023–24
- 2024–25
- 2025–26

The analysis combines match-level results, player statistics, shot-level expected goals and team performance metrics.

## ⚠️ Data Limitations

- Some player records have missing birth dates or position information.
- xG coverage is incomplete for some player-season records.
- Tracked-shot events do not reconcile perfectly with official match goal totals.
- Goals-above-xG metrics should be interpreted with these coverage limitations in mind.
- Correlations describe associations, not causation.

## 📚 Data Attribution

The 11footy dataset is sourced from [FM DevLab's 11footy Dataset](https://github.com/fm-devlab/11footy-dataset).

The dataset is distributed under the Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) licence. Attribution is required, and commercial use requires separate permission.

Additional match data is sourced from the football-data.co.uk CSV datasets.

## 🎯 Project Goal

To build an accessible football intelligence platform that transforms football data into useful insights for fans, coaches, analysts, scouts and football professionals.

---

**Built with Python and Streamlit.**

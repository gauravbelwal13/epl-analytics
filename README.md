# ⚽ Football Intelligence Platform

An interactive **Premier League analytics and scouting platform** built with Python, Pandas and Streamlit.

Explore six seasons of Premier League football through team comparisons, player intelligence, expected goals (xG), performance trends and scouting insights.

<p align="center">
  <a href="https://epl-analytics.streamlit.app/">
    <img src="https://img.shields.io/badge/Live_Dashboard-Open_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Dashboard"/>
  </a>
  <a href="https://github.com/gauravbelwal13/epl-analytics">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository"/>
  </a>
</p>

---

## 🚀 Live Demo

**[Open Football Intelligence Platform](https://epl-analytics.streamlit.app/)**

Hosted free on Streamlit Community Cloud.

## 📊 Platform Features

### 1. League Overview
- Season-wise Premier League standings
- Points, wins, draws and losses
- Goals scored and conceded
- Top scorers and assist leaders
- Match outcome analysis

### 2. Team Intelligence
- Compare two Premier League clubs
- Expected goals (xG) per match
- Shots and tracked goals per match
- Opponent xG and defensive performance
- Attacking and defensive profiles

### 3. Player Intelligence
- Player statistics and performance rankings
- Goals and assists per 90 minutes
- Goal contributions
- Player performance trends across seasons
- Finishing analysis using xG

### 4. Season Trends
- Club performance across multiple seasons
- Points progression
- Biggest improvements and declines
- Goals scored and conceded trends
- Historical team performance

### 5. Scouting Intelligence
- Filter players by season and club
- Position and age-based filtering
- Minimum playing-time thresholds
- Attacking performance rankings
- Player comparison
- Scouting-oriented performance indicators

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Dashboard Framework | Streamlit 1.67.0 |
| Data Processing | Pandas 3.1.1, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| Data Exploration | Jupyter Notebook |
| Data Sources | 11footy, football-data.co.uk |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

### Architecture

```text
Football Data Sources
        |
        v
Data Extraction
(Python + SQLite)
        |
        v
Data Cleaning & Processing
(Pandas + NumPy)
        |
        v
Football Analytics
(Player, Team, xG, Trends)
        |
        v
Processed CSV Datasets
        |
        v
Streamlit Dashboard
        |
        v
Streamlit Community Cloud
```

---

## 📁 Project Structure

```text
epl-analytics/
│
├── dashboard/
│   ├── app.py
│   ├── utils.py
│   └── pages/
│       ├── 1_Team_Comparison.py
│       ├── 2_Player_Intelligence.py
│       ├── 3_Season_Trends.py
│       └── 4_Scouting.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── scripts/
├── src/
├── reports/
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Dataset Coverage

The platform analyzes six completed Premier League seasons:

| Season | Matches |
|---|---:|
| 2020–21 | 380 |
| 2021–22 | 380 |
| 2022–23 | 380 |
| 2023–24 | 380 |
| 2024–25 | 380 |
| 2025–26 | 380 |
| **Total** | **2,280** |

The analytics combine:
- Match-level results and statistics
- Player season statistics
- Shot-level expected goals (xG)
- Team attacking and defensive metrics
- Player performance and contribution metrics

---

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/gauravbelwal13/epl-analytics.git
cd epl-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dashboard dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run dashboard/app.py
```

The dashboard will open locally in your browser.

---

## ⚠️ Data Limitations

- Some player records have missing birth dates or position information.
- xG coverage is incomplete for some player-season records.
- Tracked-shot events do not reconcile perfectly with official match goal totals.
- Goals-above-xG metrics should be interpreted with these coverage limitations in mind.
- Some player identity anomalies require further source verification.
- Correlations describe statistical associations, not causation.

---

## 📚 Data Sources & Attribution

### 11footy Dataset

Player, match-event and shot-level data:

[FM DevLab - 11footy Dataset](https://github.com/fm-devlab/11footy-dataset)

Licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**.

Attribution is required. Commercial use requires separate permission from the rights holder.

### Football-Data.co.uk

Additional Premier League match data:

[Football-Data.co.uk](https://www.football-data.co.uk/)

Please refer to the original sources for their respective terms and conditions.

---

## 🎯 Project Vision

The goal is to build an accessible football intelligence platform that transforms raw football data into meaningful insights for:

- Football fans
- Coaches and analysts
- Talent scouts
- Club managers
- Football professionals

**Built with Python, Pandas and Streamlit.**

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="IPL Analytics Dashboard", layout="wide")

# Load data
df = pd.read_csv("data/IPL.csv")

st.title("🏏 IPL Performance Analytics Dashboard")

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.header("Filters")

team = st.sidebar.selectbox("Select Team", df["batting_team"].unique())
df["season"] = df["season"].astype(str).str.strip()

season = st.sidebar.selectbox(
    "Select Season",
    sorted(df["season"].unique())
)

filtered_df = df[(df["batting_team"] == team) & (df["season"] == season)]

# ---------------- KPIs ----------------
st.subheader("📊 Key Performance Indicators")

col1, col2, col3 = st.columns(3)

total_runs = filtered_df["runs_batter"].sum()
valid_balls = filtered_df["valid_ball"].sum()

sr = (total_runs / valid_balls) * 100 if valid_balls > 0 else 0

matches = filtered_df["match_id"].nunique()

col1.metric("Total Runs", f"{total_runs:,}")
col2.metric("Matches", matches)
col3.metric("Strike Rate", round(sr, 2))


# ---------------- TEAM PERFORMANCE ----------------
st.subheader("🏏 Team Performance")

team_runs = df.groupby("batting_team")["runs_batter"].sum().reset_index()

fig1 = px.bar(
    team_runs,
    x="batting_team",
    y="runs_batter",
    color="batting_team",
    title="Total Runs by Teams"
)

st.plotly_chart(fig1, use_container_width=True)
# ---------------- TOP BATSMEN ----------------
st.subheader("🔥 Top 10 Batsmen")

top_batsmen = df.groupby("batter")["runs_batter"].sum().reset_index()
top_batsmen = top_batsmen.sort_values("runs_batter", ascending=False).head(10)

fig2 = px.bar(
    top_batsmen,
    x="batter",
    y="runs_batter",
    color="batter",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
st.plotly_chart(fig2)

# ---------------- MATCH PHASE ----------------
st.subheader("⚡ Match Phase Analysis")

powerplay = df[df["over"] <= 6]["runs_total"].sum()
middle = df[(df["over"] > 6) & (df["over"] <= 15)]["runs_total"].sum()
death = df[df["over"] >= 16]["runs_total"].sum()

phase_df = pd.DataFrame({
    "Phase": ["Powerplay", "Middle", "Death"],
    "Runs": [powerplay, middle, death]
})

fig3 = px.bar(
    phase_df,
    x="Phase",
    y="Runs",
    color="Phase",
    color_discrete_sequence=px.colors.qualitative.Set1
)
st.plotly_chart(fig3)
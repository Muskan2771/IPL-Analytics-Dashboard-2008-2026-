# 🏏 IPL Performance Analytics (2008–2026)

## 📊 Project Overview

This project analyzes IPL ball-by-ball data from 2008 to 2026 to understand team performance, player effectiveness, and match dynamics.  

The goal is to identify patterns that influence:
- Match winning probability  
- Player performance consistency  
- Scoring trends across conditions  
- Strategic decision-making in IPL matches  

---

## 🎯 Business Problem

To analyze IPL ball-by-ball data (2008–2026) to understand team performance, player effectiveness, and match dynamics in order to identify patterns that influence winning, scoring, and overall match outcomes.

---

## 🎯 Project Objectives

We aim to answer the following questions:

👉 Why do teams win matches?  
👉 Which players perform consistently?  
👉 How do match conditions affect results?  
👉 What strategies work best in IPL?  

---

## 🧠 Domain Knowledge (Cricket Basics)

### 🏏 Innings
- 1st Innings: Team bats first  
- 2nd Innings: Team bats second  

---

### 🏏 Wide Ball
- Ball is too far from batter  
- +1 run to batting team  
- Ball does NOT count  

---

### 🏏 No Ball
- Bowler oversteps crease  
- +1 run  
- Ball does NOT count  
- Next ball = Free Hit  

---

### 🏏 Bye
- Batter misses ball  
- Ball does not hit bat or body  
- Runs taken = Bye runs  

---

### 🏏 Leg Bye
- Ball hits batter’s body (not bat)  
- Runs counted for team  

---

### 🏏 Non-Striker
- Two batters on pitch:
  - Striker = faces ball  
  - Non-striker = waits at other end  

---

## 📌 Problem Breakdown

### 🏏 Team Level
- Which teams dominate IPL?
- Is dominance due to skill or more matches played?

### 🧑 Player Level
- Who are most impactful batsmen?
- Who are most effective bowlers?
- Who performs consistently?

### 📊 Match Level
- Does toss affect winning?
- Does venue affect scoring?
- Which innings is easier to score in?

### ⚡ Strategy Level
- When are most runs scored?
- Powerplay vs death overs impact?

---

## ❓ Analysis Questions

### 🏏 Team Analysis
- Which IPL team scored the most runs?
- Which team has highest run rate?
- Which teams played most matches?
- Which teams dominate overall performance?

---

### 🧑 Player Analysis
- Who are top run scorers?
- Who has highest strike rate?
- Who is most consistent batsman?
- Who are top wicket takers?
- Who are most economical bowlers?

---

### 📊 Match Analysis
- Does batting first give advantage?
- Does toss influence match result?
- Which innings has higher scoring?
- Which venues are high scoring?

---

### ⚡ Game Phase Analysis
- When are most runs scored?
- Powerplay vs middle vs death overs comparison
- Which phase is most impactful?

---

### 🧠 Insight Questions
- What makes a team successful?
- What makes a player impactful?
- What conditions affect winning?

---

## 📊 Tools Used

- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Plotly  
- Streamlit  

---

## 🔍 Key Insights

- 🏆 Most successful team: Mumbai Indians  
- 🏏 Highest run scorer: Virat Kohli  
- 🪙 Toss has moderate impact (~50–55%) on match outcome  
- ⚡ Powerplay and death overs strongly influence match results  
- 🏟️ Venue conditions significantly affect scoring patterns  

---

## 📈 Project Features

✔ Team performance analysis  
✔ Player performance analysis  
✔ Match phase analysis  
✔ Toss impact analysis  
✔ Venue impact analysis  
✔ Interactive Streamlit dashboard  

---

## 🚀 How to Run This Project

```bash
pip install -r requirements.txt
streamlit run app.py
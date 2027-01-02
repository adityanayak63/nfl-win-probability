import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.joblib")

st.title("NFL Win Probability")

score = st.number_input("Score difference (team with ball minus opponent)", -50, 50, 0)
minutes = st.slider("Minutes left in game", 0, 60, 30)
down = st.selectbox("Down", [1, 2, 3, 4])
ydstogo = st.number_input("Yards to go", 1, 40, 10)
yardline = st.slider("Yards from opponent's end zone", 1, 99, 75)
off_to = st.selectbox("Offense timeouts", [3, 2, 1, 0])
def_to = st.selectbox("Defense timeouts", [3, 2, 1, 0])

play = pd.DataFrame([{
    "score_differential": score,
    "game_seconds_remaining": minutes * 60,
    "down": down,
    "ydstogo": ydstogo,
    "yardline_100": yardline,
    "posteam_timeouts_remaining": off_to,
    "defteam_timeouts_remaining": def_to,
}])

prob = model.predict_proba(play)[0, 1]
st.metric("Win probability for team with ball", f"{prob:.1%}")

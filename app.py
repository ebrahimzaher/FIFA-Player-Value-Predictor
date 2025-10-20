import streamlit as st
import joblib
import numpy as np

model = joblib.load("player_value_model.pkl")

st.title("⚽ FIFA Player Value Predictor")
st.write("Enter player stats below to estimate the market value (€).")

wage_eur = st.number_input("Wage (€ per week)", min_value=1000, max_value=1000000, step=1000)
international_reputation = st.slider("International Reputation", 1, 5)
overall = st.slider("Overall Rating", 40, 99)
potential = st.slider("Potential", 40, 99)
movement_reactions = st.slider("Reactions", 30, 99)
dribbling = st.slider("Dribbling", 30, 99)
passing = st.slider("Passing", 30, 99)
mentality_composure = st.slider("Composure", 30, 99)
mentality_vision = st.slider("Vision", 30, 99)
power_shot_power = st.slider("Shot Power", 30, 99)

if st.button("Predict Market Value"):
    features = np.array([[wage_eur, international_reputation, overall, potential,
                          movement_reactions, dribbling, passing,
                          mentality_composure, mentality_vision, power_shot_power]])
    predicted_value = model.predict(features)[0]
    st.success(f"💰 Estimated Market Value: €{predicted_value:,.0f}")

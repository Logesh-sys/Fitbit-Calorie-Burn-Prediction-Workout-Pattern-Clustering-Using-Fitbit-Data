import streamlit as st
import pandas as pd
import joblib

# =========================
# LOAD MODEL
# =========================
model = joblib.load("calorie_model.pkl")

st.set_page_config(page_title="Calories Burn Predictor", layout="centered")

st.title("🔥 Calories Burn Prediction App")
st.write("Enter your workout and body details")

# =========================
# INPUTS
# =========================
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", 10, 100, 25)

height_cm = st.number_input("Height (cm)", 100, 220, 170)
weight = st.number_input("Weight (kg)", 30, 150, 70)

workout_type = st.selectbox("Workout Type", ["Cardio", "Strength", "Yoga", "HIIT", "Mixed"])

# ✅ Experience Level (NUMERIC as per dataset)
experience = st.selectbox("Experience Level (0-3)", [0, 1, 2, 3])

workout_freq = st.number_input("Workout Frequency (days/week)", 1, 7, 3)
fat = st.number_input("Fat Percentage", 5.0, 50.0, 20.0)
water = st.number_input("Water Intake (liters)", 1.0, 5.0, 2.5)

duration_min = st.number_input("Workout Duration (minutes)", 5, 180, 30)

rest_bpm = st.number_input("Resting BPM", 40, 100, 70)
avg_bpm = st.number_input("Average BPM", 60, 200, 120)
max_bpm = st.number_input("Max BPM", 100, 220, 180)

# =========================
# FEATURE ENGINEERING
# =========================
height_m = height_cm / 100
bmi = weight / (height_m ** 2)
duration_hr = duration_min / 60

hr_intensity = avg_bpm / max_bpm if max_bpm != 0 else 0
base_met = 3.5
effective_met = base_met * hr_intensity

# =========================
# CREATE INPUT DATAFRAME
# =========================
input_data = pd.DataFrame({
    'Gender': [gender],
    'Age': [age],
    'Height (m)': [height_m],
    'Weight (kg)': [weight],
    'BMI': [bmi],
    'Workout_Type': [workout_type],
    'Experience_Level': [experience],  # ✅ numeric
    'Workout_Frequency (days/week)': [workout_freq],
    'Fat_Percentage': [fat],
    'Water_Intake (liters)': [water],
    'Session_Duration (hours)': [duration_hr],
    'Resting_BPM': [rest_bpm],
    'Avg_BPM': [avg_bpm],
    'Max_BPM': [max_bpm],
    'HR_Intensity': [hr_intensity],
    'Base_MET': [base_met],
    'Effective_MET': [effective_met]
})

# =========================
# MATCH TRAINING COLUMN ORDER
# =========================
try:
    input_data = input_data[model.feature_names_in_]
except:
    pass


# =========================
# PREDICTION
# =========================
if st.button("🔥 Predict Calories Burned"):
    try:
        prediction = model.predict(input_data)
        st.success(f"🔥 Estimated Calories Burned: {prediction[0]:.2f} kcal")
    except Exception as e:
        st.error(f"❌ Error: {e}")
import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()


GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")

# 3. Initialize the Client
if GOOGLE_API_KEY:
    client = genai.Client(api_key=GOOGLE_API_KEY)
else:
    st.error("API Key not found! Please check your .env file.")
    st.stop()

st.set_page_config(page_title="FitBuddy AI", page_icon="💪")
st.header("💪 FitBuddy: Gemini AI Fitness Trainer")

with st.sidebar:
    st.title("User Details")
    age = st.number_input("Age", 10, 100, 25)
    weight = st.number_input("Weight (kg)", 30, 200, 70)
    goal = st.selectbox("Your Goal", ["Weight Loss", "Muscle Gain", "Endurance", "Yoga"])
    equipment = st.text_input("Available Equipment", "None / Bodyweight")

if st.button("Generate My Custom Plan"):
    with st.spinner("FitBuddy is thinking..."):
        try:
            # Using the modern 2026 stable model: gemini-2.5-flash
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=f"Act as a pro trainer. Create a 7-day workout and meal plan for a {age} year old, {weight}kg, goal: {goal}. Equipment: {equipment}."
            )
            st.markdown(response.text)
            st.success("Plan Generated Successfully!")
        except Exception as e:
            st.error(f"An error occurred: {e}")

import streamlit as st
import requests
import json

# Orchestrator endpoint (from docker-compose)
ORCHESTRATOR_URL = "http://localhost:8000/run"

st.set_page_config(page_title="Personalized Health Assistant", layout="centered")

st.title("🩺 Personalized Health Agentic System")
st.write("Enter your symptoms or health concerns and the system will analyze, diagnose, and recommend treatment.")

# --------------------------
# Input Section
# --------------------------

user_input = st.text_input("Describe your health issue:", placeholder="Example: I have chest pain and feel very tired.")

if st.button("Run Health Analysis"):
    if not user_input.strip():
        st.error("Please enter your symptoms first.")
    else:
        with st.spinner("Analyzing using Multi-Agent System..."):
            try:
                response = requests.post(ORCHESTRATOR_URL, json={"input": user_input})
                result = response.json()

                # --------------------------
                # Display Results
                # --------------------------
                st.subheader("🔍 Extracted Symptoms")
                st.json(result.get("symptoms", "No symptoms extracted."))

                st.subheader("❤️ Diagnostic Risk Score")
                st.metric("Risk Score", result.get("risk", 0.0))

                st.subheader("💊 Recommended Treatment")
                st.success(result.get("treatment", "No treatment generated."))

                st.subheader("🧠 Full State Output (Debugging)")
                st.json(result)

            except Exception as e:
                st.error(f"Error contacting orchestrator: {e}")

import streamlit as st
import time

# --- App Configuration ---
st.set_page_config(page_title="The Decision Box", page_icon="⚡")

st.title("⚡ The Decision Box")
st.markdown("""
This device determines an outcome based on the **Strength of an Event** adjusted by your **Internal Bias**.
""")

st.divider()

# --- The Controls (Inputs) ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. The Input")
    # Input: 0 to 100 (0% to 100% intensity)
    input_val = st.slider("Degree of Event / Action", min_value=0, max_value=100, value=50)

with col2:
    st.subheader("2. The Bias")
    # Bias: -50 (Negative Bias) to +50 (Positive Bias)
    bias_val = st.slider("Degree of Bias / Predisposition", min_value=-50, max_value=50, value=0)

# --- The Logic Engine ---
# We set the "Threshold" to 50.
# If (Input + Bias) >= 50, the outcome happens.
threshold = 50
total_score = input_val + bias_val

# Ensure score stays within visual bounds (0-100) for the progress bar
display_score = max(0, min(100, total_score))

st.divider()

# --- The Output Display ---
st.subheader("Calculated Outcome")

# Visual Progress Bar
st.progress(display_score / 100)
st.caption(f"Total Score: {total_score} (Threshold needed: {threshold})")

# The Final Decision
if total_score >= threshold:
    st.success("### ✅ OUTCOME: POSITIVE")
    st.write("The event strength, combined with your positive bias, triggered the action.")
else:
    st.error("### ⛔ OUTCOME: NEGATIVE")
    st.write("The input was not strong enough to overcome the threshold or negative bias.")

# --- Sidebar for Context ---
with st.sidebar:
    st.header("How it works")
    st.write(f"**Input ({input_val})** + **Bias ({bias_val})**")
    st.write("If the result is **50 or higher**, the outcome occurs.")
    st.info("Think of Bias as 'Prejudice'. A high negative bias means the event must be incredibly strong to get a Yes result.")
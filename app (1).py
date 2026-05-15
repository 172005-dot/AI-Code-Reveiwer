import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")
model = genai.GenerativeModel("gemini-pro")

# Page config
st.set_page_config(page_title="AI Code Reviewer", page_icon="🤖")
st.title("🤖 AI Code Reviewer")
st.write("Paste your Python code below and get instant AI-powered feedback!")

# Input area
user_code = st.text_area("Enter your Python code here:", height=300, placeholder="# Paste your Python code here...")

# Review button
if st.button("Review Code"):
    if user_code.strip() == "":
        st.warning("Please enter some code to review.")
    else:
        with st.spinner("Reviewing your code..."):
            prompt = f"""
You are an expert Python code reviewer. Review the following Python code and provide:
1. A list of bugs or errors found
2. Suggestions for improvement
3. Best practices that are missing
4. An overall quality rating out of 10

Code to review:
{user_code}
"""
            response = model.generate_content(prompt)
            st.subheader("📋 Code Review Report")
            st.markdown(response.text)

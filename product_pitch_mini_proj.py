import streamlit as st
import google.generativeai as genai

# Configure Gemini with your API key
genai.configure(api_key="AIzaSyAdTcpxXXADYiXNqR9GurkMcQXbqwiVsaY")
    
model = genai.GenerativeModel('gemini-2.5-flash')

st.title("Bullet Points to Product Pitch")
features = st.text_area(
    "Enter product features (one per line):",
    "",
    height=200
)

st.write(f"You listed {len(features.splitlines())} features.")
prompt = f"Turn these bullet points into a compelling product pitch:\n\n{features}"
response = model.generate_content(prompt)
st.subheader("product Pitch:")
st.write(response.text)
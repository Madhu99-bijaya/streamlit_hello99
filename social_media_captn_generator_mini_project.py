import streamlit as st
import google.generativeai as genai

# Configure Gemini with your API key
genai.configure(api_key="AIzaSyAdTcpxXXADYiXNqR9GurkMcQXbqwiVsaY")
    
model = genai.GenerativeModel('gemini-2.5-flash')
    
# Social Media Caption Generator
st.title("Social Media Caption Generator")
description = st.text_input("Enter product/service description:")

tone = st.selectbox(
    "Select tone:",
    ("Witty", "Professional", "Casual", "Inspirational")
)

st.write("You selected:", tone)

if st.button("Generate Captions"):
    prompt = f"Write 3 social media captions under 30 words, tone: {tone}, about: {description}"
    response = model.generate_content(prompt)
    st.subheader("Generated Captions:")
    st.write(response.text)


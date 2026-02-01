import streamlit as st
import google.generativeai as genai

# Configure Gemini with your API key
genai.configure(api_key="AIzaSyAdTcpxXXADYiXNqR9GurkMcQXbqwiVsaY")
    
model = genai.GenerativeModel('gemini-2.5-flash')
    
# Email Summarizer
st.title("Email Summarizer")

email_body = st.text_area(
    "email body",
    "",
)

st.write(f"You wrote {len(email_body)} characters.")
prompt=f"Summarize this email into 3-5 bullet points: {email_body}";
response=model.generate_content(prompt)
st.subheader("Email Body:")
st.write(response.text)

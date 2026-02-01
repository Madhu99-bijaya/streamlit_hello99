import streamlit as st
import google.generativeai as genai

# Configure Gemini with your API key
genai.configure(api_key="AIzaSyAdTcpxXXADYiXNqR9GurkMcQXbqwiVsaY")
    
model = genai.GenerativeModel('gemini-2.5-flash')

st.title("Meeting Notes Summarizer")
meeting_details = st.text_area(
    "Enter meeting details:",
    "",
    height=200
)
st.write(f"meeting details {len(meeting_details.splitlines())} .")
prompt=f"Summarize this meeting with headings - Key Decisions, Action Items,Important Dates: {meeting_details}"
response = model.generate_content(prompt)
st.subheader("Meeting Summarize : ")
st.markdown(response.text);
import streamlit as st
from analyzer import analyze_meeting
from sheets import save_to_sheets

st.set_page_config(page_title="AI Meeting Summarizer")

st.title("🧠 AI Meeting Summarizer")

# Input box
transcript = st.text_area("Paste your meeting transcript here 👇", height=200)

# Debug: show input length
st.write("Input length:", len(transcript))

# Button
if st.button("🚀 Analyze"):
    if transcript.strip() == "":
        st.warning("Please enter some text")
    else:
        with st.spinner("Analyzing..."):
            result = analyze_meeting(transcript)

        st.json(result)

        # Save to Sheets
        save_to_sheets(
            result["actions"],
            result["summary"],
            "12-jRUtSjdpMF_QV4DyLaG4nsuk43q7udMqkUD4mz2Fo"
        )

        st.success("Saved to Google Sheets ✅")
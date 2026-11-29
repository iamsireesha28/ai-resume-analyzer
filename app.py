import streamlit as st
from google import genai

# 1. Connect to Gemini AI
client = genai.Client(api_key="YOUR_API_KEY")

st.title("AI Resume Analyzer & Job Match Assistant")
st.write("Paste your resume and job description below to check your ATS match score!")

# 2. Input boxes for Resume and Job Description
resume_text = st.text_area("Paste Your Resume Text Here:", height=200)
jd_text = st.text_area("Paste Job Description Here:", height=200)

# 3. Analyze Button
if st.button("Analyze Match"):
    if resume_text and jd_text:
        with st.spinner("Analyzing your resume..."):
            prompt = f"""
            You are an expert ATS and HR recruiter. Compare the Resume and Job Description below.
            Provide:
            1. Skill Match Percentage (0-100%)
            2. Matching Skills found
            3. Missing ATS Keywords
            4. 3 Short Resume Improvement Tips

            Resume:
            {resume_text}

            Job Description:
            {jd_text}
            """
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            st.subheader("Analysis Result:")
            st.write(response.text)
    else:
        st.warning("Please paste both Resume and Job Description!")
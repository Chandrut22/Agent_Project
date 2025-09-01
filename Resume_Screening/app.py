import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
)

def generate_evaluation(resume_file_path, job_description):
    resume_file = client.files.upload(file="temp/resume.pdf")
    text = f"""
    You are a professional resume screening assistant.
    Evaluate how well the attached resume matches the job description below.

    {job_description}

    Please return:
    1. Match percentage
    2. Matched skills/qualifications
    3. Missing or unmatched skills
    4. Comments on professionalism of the resume (formatting, language, clarity, etc.)
    """
    

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_uri(
                    file_uri=resume_file.uri,
                    mime_type=resume_file.mime_type,
                ),
                types.Part.from_text(text=text),
            ],
        ),
    ]

    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain",
    )

    results = []
    for chunk in client.models.generate_content_stream(
        model="gemini-2.0-flash",
        contents=contents,
        config=generate_content_config,
    ):
        results.append(chunk.text)

    return ''.join(results)

def save_uploaded_file(uploaded_file):
    """Save the uploaded file to a temporary location."""
    temp_dir = "temp"
    os.makedirs(temp_dir, exist_ok=True)
    temp_file_path = os.path.join(temp_dir, "resume.pdf")
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return temp_file_path

def main():
    st.title("Resume Screening Agent")

    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_description = st.text_area("Enter Job Description", height=200)

    if st.button("Evaluate"):
        if resume_file and job_description:
            with st.spinner("Evaluating resume..."):
                try:
                    temp_file_path = save_uploaded_file(resume_file)

                    evaluation_results = generate_evaluation(temp_file_path, job_description).replace("**","")

                    st.subheader("Evaluation Results")
                    st.text(evaluation_results)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please upload a resume and provide a job description.")

if __name__ == "__main__":
    main()
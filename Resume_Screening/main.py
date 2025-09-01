import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def generate():
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    resume_file = client.files.upload(file="Chandru_Resume.pdf")

    job_description = """
You are a professional resume screening assistant.
Evaluate how well the attached resume matches the job description below.

Job Description:
We are looking for a Full Stack Developer proficient in the MERN stack (MongoDB, Express.js, React, Node.js), 
with strong experience in REST APIs, authentication, and cloud deployment. 
Familiarity with CI/CD pipelines, testing frameworks, and Agile methodology is a plus.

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
                types.Part.from_text(text=job_description),
            ],
        ),
    ]

    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain",
    )

    for chunk in client.models.generate_content_stream(
        model="gemini-1.5-flash-8b",
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

if __name__ == "__main__":
    generate()

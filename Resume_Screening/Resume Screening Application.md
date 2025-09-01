# Resume Screening Application

This project is an AI-powered resume screening application that evaluates resumes against job descriptions to provide insights such as match percentage, matched skills, missing skills, and comments on professionalism.

## Features

- **Resume Upload:** Upload resumes in PDF format for evaluation.
- **Job Description Analysis:** Analyze resumes against a provided job description.
- **AI-Powered Evaluation:** Uses Google Gemini AI to:
  - Calculate match percentage.
  - Identify matched and unmatched skills/qualifications.
  - Provide feedback on resume professionalism (formatting, language, clarity, etc.).
- **Streamlined Output:** Displays results in a user-friendly format.

## How It Works

1. **Upload Resume:** The user uploads a resume in PDF format.
2. **Provide Job Description:** The user inputs a job description for evaluation.
3. **AI Analysis:** The application sends the resume and job description to the Gemini AI model for evaluation.
4. **Results:** The AI returns:
   - Match percentage.
   - Matched and unmatched skills.
   - Comments on resume professionalism.

## Technology Stack

- **Frontend:** Streamlit (for user interface).
- **Backend:** Google Gemini AI (for content generation and analysis).
- **Environment Management:** Python with `dotenv` for secure API key handling.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-repo/resume-screening.git
   cd resume-screening
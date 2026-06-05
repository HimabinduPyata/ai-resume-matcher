import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_resume(resume_text, job_description):

    prompt = f"""
You are an expert technical recruiter.

Compare the resume and job description below.

Return ONLY valid JSON. Do not include any explanation, markdown, or text outside JSON.

Use this exact format:
{
  "match_score": "number between 0 and 100",
  "matching_skills": [],
  "missing_skills": [],
  "strengths": [],
  "improvement_suggestions": []
}

Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a strict resume evaluation system."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
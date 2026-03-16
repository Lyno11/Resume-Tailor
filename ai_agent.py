import os
import json
import google.generativeai as genai
from typing import Dict, Any

def configure_gemini():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in the environment.")
    genai.configure(api_key=api_key)

def tailor_resume(job_description: str, resume_text: str) -> Dict[str, Any]:
    """
    Sends the resume and job description to Gemini and asks it to return a tailored
    version in a specific JSON structure.
    """
    configure_gemini()
    
    # Using gemini-2.5-flash which is fast and supports JSON output well
    model = genai.GenerativeModel('gemini-2.5-flash', generation_config={"response_mime_type": "application/json"})
    
    prompt = f"""
You are an expert resume writer and career coach. 
Your task is to tailor the provided Resume to best fit the provided Job Description.

Here are the strict rules for the JSON output format:
{{
  "matching_skills": ["Skill 1", "Skill 2"],
  "personal_info": {{
    "name": "Full Name",
    "address": "City, State Zip",
    "email": "Email Address",
    "phone": "Phone Number",
    "linkedin": "LinkedIn URL",
    "github": "Github URL"
  }},
  "education": [
    {{
      "school": "University Name",
      "location": "City, State",
      "degree": "Degree Earned",
      "date": "Month Year",
      "gpa": "GPA (optional)"
    }}
  ],
  "relevant_coursework": "String of comma separated courses",
  "technical_skills": {{
    "Languages": ["String", "String"],
    "Web": ["String", "String"],
    "Databases": ["String", "String"],
    "Tools": ["String", "String"],
    "Concepts": ["String", "String"],
    "Operating Systems": ["String", "String"],
    "Certifications": ["String", "String"]
  }},
  "projects": [
    {{
      "name": "Project Name",
      "date": "Month Year - Month Year",
      "bullets": ["Bullet 1", "Bullet 2"]
    }}
  ],
  "experience": [
    {{
      "company": "Company Name",
      "location": "City, State",
      "role": "Job Title",
      "date": "Month Year - Month Year",
      "bullets": ["Bullet 1", "Bullet 2"]
    }}
  ]
}}

Job Description:
{job_description}

Original Resume:
{resume_text}

Instructions:
1. Compare the Job Description with the Original Resume and extract a list of skills found in the Job Description that match the candidate's existing Resume. Put these in "matching_skills".
2. Extract the personal information exactly as it appears.
3. Filter or emphasize education, courses, and skills relevant to the job.
4. Rewrite the experience and projects bullet points to align with the keywords and requirements of the job description. Quantify results where possible.
5. BIG RULE for bullet points: Every single bullet point for experience and projects MUST strictly follow this formula: ACTION VERB + PRODUCT/TASK + OUTCOME/PURPOSE. Do not deviate from this formula.
6. Keep the bullet points concise but impactful.
7. Do NOT hallucinate experiences or skills that the candidate does not have.
Return ONLY the JSON object conforming to the schema.
"""
    
    response = model.generate_content(prompt)
    try:
        # Geminni might return markdown block inside the response, though response_mime_type usually prevents this.
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:-3]
        elif text.startswith("```"):
            text = text[3:-3]
            
        return json.loads(text.strip())
    except json.JSONDecodeError as e:
        raise Exception(f"Failed to parse Gemini response as JSON. Response was: {{response.text}}\nError: {{e}}")

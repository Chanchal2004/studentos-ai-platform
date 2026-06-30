"""AI service wrapper around Google Gemini."""



import os
import json
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
import google.generativeai as genai

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env", override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

print("ENV FILE:", ROOT_DIR / ".env")
print("AI SERVICE KEY:", GOOGLE_API_KEY)

genai.configure(api_key=GOOGLE_API_KEY)

from pathlib import Path
import os

print("AI FILE:", __file__)
print("AI CWD:", os.getcwd())
print("AI ENV EXISTS:", (Path(__file__).parent / ".env").exists())




MODEL_NAME = "gemini-2.5-flash"



MODEL_NAME = "gemini-2.5-flash"


def get_model(system_message: str):
    return genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=system_message,
    )


def _extract_json(text: str) -> Any:
    """Extract first JSON object/array from a model response."""

    if not text:
        return None

    try:
        return json.loads(text)
    except Exception:
        pass

    cleaned = re.sub(r"```(?:json)?", "", text)
    cleaned = cleaned.replace("```", "").strip()

    try:
        return json.loads(cleaned)
    except Exception:
        pass

    match = re.search(r"(\{[\s\S]*\}|\[[\s\S]*\])", cleaned)

    if match:
        try:
            return json.loads(match.group(1))
        except Exception:
            return None

    return None


async def parse_resume(resume_text: str) -> dict:

    system = (
        "You are an expert resume parser. "
        "Extract structured information from resumes. "
        "Return ONLY valid JSON."
    )

    model = get_model(system)

    prompt = f"""
Parse this resume.

Return ONLY JSON.

Resume:

{resume_text[:12000]}
"""

    response = model.generate_content(prompt)

    data = _extract_json(response.text) or {}

    defaults = {
        "name": "",
        "email": "",
        "phone": "",
        "headline": "",
        "location": "",
        "graduation_year": None,
        "cgpa": None,
        "university": "",
        "degree": "",
        "skills": [],
        "projects": [],
        "experience": [],
        "certifications": [],
        "interests": [],
        "target_roles": [],
    }

    for k, v in defaults.items():
        data.setdefault(k, v)

    return data


async def match_score(profile: dict, opportunity: dict) -> dict:

    system = (
        "You are an AI career matcher."
        "Return ONLY JSON."
    )

    model = get_model(system)

    prompt = f"""
Compare this profile with this opportunity.

Profile:
{json.dumps(profile)}

Opportunity:
{json.dumps(opportunity)}

Return ONLY JSON.
"""

    response = model.generate_content(prompt)

    data = _extract_json(response.text) or {}

    data.setdefault("overall_score", 0)
    data.setdefault("skill_breakdown", [])
    data.setdefault("strong_areas", [])
    data.setdefault("improvement_areas", [])
    data.setdefault("recommendation", "skip")
    data.setdefault("reason", "")

    return data
async def analyze_jd(profile: dict, jd_text: str) -> dict:

    system = (
        "You are an ATS resume analyzer. "
        "Compare the resume with the Job Description. "
        "Return ONLY valid JSON."
    )

    model = get_model(system)

    prompt = f"""
Analyze the following resume against the job description.

Profile:
{json.dumps(profile)}

Job Description:
{jd_text[:8000]}

Return ONLY JSON in this format:

{{
    "resume_match_score": 0,
    "missing_skills": [],
    "missing_keywords": [],
    "ats_suggestions": [],
    "resume_improvements": [],
    "strong_points": []
}}
"""

    response = model.generate_content(prompt)

    data = _extract_json(response.text) or {}

    data.setdefault("resume_match_score", 0)
    data.setdefault("missing_skills", [])
    data.setdefault("missing_keywords", [])
    data.setdefault("ats_suggestions", [])
    data.setdefault("resume_improvements", [])
    data.setdefault("strong_points", [])

    return data


async def generate_interview_questions(profile: dict, opportunity: dict) -> dict:

    system = (
        "You are a senior technical interviewer. "
        "Generate interview questions. "
        "Return ONLY JSON."
    )

    model = get_model(system)

    prompt = f"""
Candidate Profile:

{json.dumps(profile)}

Opportunity:

{json.dumps(opportunity)}

Return ONLY JSON in this format:

{{
    "technical": [],
    "hr": [],
    "resume": [],
    "project": []
}}
"""

    response = model.generate_content(prompt)

    data = _extract_json(response.text) or {}

    data.setdefault("technical", [])
    data.setdefault("hr", [])
    data.setdefault("resume", [])
    data.setdefault("project", [])

    return data
async def career_chat(profile: dict, history: list, user_message: str) -> str:

    system = (
        "You are StudentOS Career Copilot. "
        "You help students with internships, placements, resume improvement, "
        "career guidance and interview preparation. "
        "Always give practical and concise answers."
    )

    model = get_model(system)

    conversation = ""

    for item in history[-6:]:

        role = item.get("role", "")
        content = item.get("content", "")

        if role == "user":
            conversation += f"User: {content}\n"

        elif role == "assistant":
            conversation += f"Assistant: {content}\n"

    prompt = f"""
Student Profile:

{json.dumps(profile, indent=2)}

Conversation:

{conversation}

User:

{user_message}

Assistant:
"""

    response = model.generate_content(prompt)

    if hasattr(response, "text"):
        return response.text.strip()

    return "Sorry, I couldn't generate a response."


async def today_priorities(profile: dict, applications: list, top_opportunities: list) -> dict:

    system = (
        "You are an AI productivity assistant for students. "
        "Generate today's priorities. "
        "Return ONLY valid JSON."
    )

    model = get_model(system)

    payload = {
        "profile": profile,
        "applications": applications,
        "top_opportunities": top_opportunities,
    }

    prompt = f"""
Generate today's priorities.

Return ONLY JSON in this format:

{{
    "priorities": [
        {{
            "title": "",
            "reason": "",
            "urgency": "high"
        }}
    ]
}}

Data:

{json.dumps(payload, indent=2)}
"""

    response = model.generate_content(prompt)

    data = _extract_json(response.text) or {}

    data.setdefault("priorities", [])

    return data
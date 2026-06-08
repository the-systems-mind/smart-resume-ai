from google import genai 
from app.core.config import settings 

import json 

client = genai.Client(api_key=settings.GEMINI_API_KEY) 

def analyze_resume_with_llm(text: str) -> dict: 
    prompt = f""" 
    You are an expert career consultant. 
    Analyze the resume and return ONLY valid JSON. 
    Provide: 
    - Resume score (0-100) 
    - Eligible job roles with confidence and reason 
    - Improvement suggestions 
    - Structured resume data 

    Format: 

    {{ 

      "score": {{ 
        "overall": 0%, 
        "skills": 0%, 
        "experience": 0%, 
        "education": 0%
      }}, 

      "eligible_roles": [ 
        {{ 
          "role": "", 
          "confidence": 0.0%, 
          "reason": "" 
        }} 
      ], 

      "improvements": [], 

      "structured_resume": {{ 
        "name": "", 
        "skills": [], 
        "experience": [], 
        "education": [] 
      }} 
    }} 

    Resume: 
    {text} 

    """ 

    response = client.models.generate_content( 
        model="gemini-2.5-flash", 
        contents=prompt 
    ) 

    content = response.text.strip() 

    if content.startswith("```"): 
        content = content.replace("```json", "").replace("```", "").strip() 
    return json.loads(content) 
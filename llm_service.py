import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def analyze_resume(resume_text):

    prompt = f"""
You are an expert HR recruiter.

Analyze this resume:

{resume_text}

Provide:
1. Strengths
2. Weaknesses
3. ATS score (out of 100)
4. Suggestions to improve

Keep it clear and structured.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"
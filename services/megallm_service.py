import requests
from config import Config

def call_megallm(prompt):
    response = requests.post(
        "https://api.megallm.ai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {Config.MEGALLM_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "megallm-pro",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    return response.json()

def parse_guidelines(raw_text):

    prompt = f"""
Extract eligibility criteria from the scholarship text.

Return JSON:
{{
  "min_income": "",
  "max_income": "",
  "eligible_categories": [],
  "states_allowed": [],
  "min_cgpa": "",
  "degree_level": "",
  "other_conditions": []
}}

TEXT:
{raw_text}
"""

    return call_megallm(prompt)

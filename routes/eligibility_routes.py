from flask import Blueprint, request, jsonify
from services.supabase_service import supabase
from services.megallm_service import call_megallm
import json

eligibility_bp = Blueprint("eligibility", __name__)

@eligibility_bp.route("/check-eligibility", methods=["POST"])
def check_eligibility():

    data = request.json
    user_id = data["user_id"]
    scholarship_id = data["scholarship_id"]

    # Fetch user
    user_response = supabase.table("users").select("*").eq("id", user_id).execute()
    user = user_response.data[0]

    # Fetch scholarship
    scholarship_response = supabase.table("scholarships").select("*").eq("id", scholarship_id).execute()
    scholarship = scholarship_response.data[0]

    prompt = f"""
Scholarship Criteria:
{scholarship["structured_criteria"]}

User Profile:
{user}

Return JSON:
{{
  "eligible": true/false,
  "reasoning": "",
  "confidence": 0.0
}}
"""

    llm_response = call_megallm(prompt)

    # Extract content from MegaLLM response
    content = llm_response["choices"][0]["message"]["content"]

    result = json.loads(content)

    # Store result
    supabase.table("eligibility_results").insert({
        "user_id": user_id,
        "scholarship_id": scholarship_id,
        "eligible": result["eligible"],
        "explanation": result["reasoning"],
        "confidence_score": result["confidence"]
    }).execute()

    return jsonify(result)

@eligibility_bp.route("/recommend", methods=["POST"])
def recommend_scholarships():

        data = request.json
        user_id = data["user_id"]

        # Fetch user
        user = supabase.table("users").select("*").eq("id", user_id).execute().data[0]

        # Fetch all scholarships
        scholarships = supabase.table("scholarships").select("*").execute().data

        eligible_list = []

        #Loop through scholarships
        for scholarship in scholarships:

            prompt = f"""
    Scholarship Criteria:
    {scholarship["structured_criteria"]}

    User Profile:
    {user}

    Return JSON:
    {{
    "eligible": true/false,
    "confidence": 0.0
    }}
    """

            response = call_megallm(prompt)
            content = response["choices"][0]["message"]["content"]
            result = json.loads(content)

            if result["eligible"]:
                eligible_list.append({
                    "scholarship_id": scholarship["id"],
                    "title": scholarship["title"],
                    "confidence": result["confidence"]
                })

        return jsonify(eligible_list)
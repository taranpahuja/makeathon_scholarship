from flask import Blueprint, request, jsonify
from services.supabase_service import supabase
from services.megallm_service import parse_guidelines
import json


scholarship_bp = Blueprint("scholarships", __name__)

@scholarship_bp.route("/add-scholarship", methods=["POST"])
def add_scholarship():
    data = request.json
    raw_text = data["guidelines"]

    #raw text sent to megallm, extracts eligibility conditions, returns structured json
    structured = parse_guidelines(raw_text)

    #inserting in database 
    supabase.table("scholarships").insert({
        "title": data["title"],
        "provider": data["provider"],
        "type": data["type"],
        "raw_guidelines": raw_text,
        "structured_criteria": structured
    }).execute()

    return jsonify({"message": "Scholarship added"})


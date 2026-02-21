from flask import Blueprint, request, jsonify
from services.supabase_service import supabase

user_bp = Blueprint("users", __name__)

#accepts json, inserts into supabase and retunrs created record 
@user_bp.route("/create-user", methods=["POST"])
def create_user():
    data = request.json
    response = supabase.table("users").insert(data).execute()
    return jsonify(response.data)

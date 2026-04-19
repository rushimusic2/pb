from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token 
from extensions import mongo

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    email = data.get("email")

    # ✅ Email validation (IMPORTANT)
    pattern = r'^[^@]+@[^@]+\.[^@]+$'
    if not re.match(pattern, email):
        return jsonify({"message": "Invalid email format"}), 400

    # ✅ Check if user exists
    if mongo.db.users.find_one({"email": email}):
        return jsonify({"message": "User already exists"}), 400

    # ✅ Insert user
    mongo.db.users.insert_one({
        "name": data.get("name"),
        "email": email,
        "password": generate_password_hash(data.get("password")),
        "role": data.get("role")
    })

    return jsonify({"message": "Registration successful"}), 201






# LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    user = mongo.db.users.find_one({"email": data["email"]})

    if not user or not check_password_hash(user["password"], data["password"]):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user["_id"]))

    return jsonify({
        "token": token,
        "role": user["role"]
    }), 200

from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

from extensions import init_extensions
from routes.auth import auth_bp
from routes.snippet import snippet_bp

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Config
app.config["MONGO_URI"] = os.getenv("MONGO_URI")
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")

# Initialize extensions (Mongo, JWT etc.)
init_extensions(app)

# Register routes
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(snippet_bp, url_prefix="/api/snippet")

# Test route
@app.route("/")
def home():
    return jsonify({"message": "Backend is running"})

# Run app (IMPORTANT for Railway)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
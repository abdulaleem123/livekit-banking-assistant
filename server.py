# D:\medical\call\server.py
import os
import uuid
import asyncio
from livekit import api
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

async def generate_room_name():
    """Generate a unique room name"""
    name = "banking-room-" + str(uuid.uuid4())[:8]
    return name

@app.route("/getToken", methods=["GET", "POST"])
def get_token():
    """Generate LiveKit access token for client connection"""
    try:
        # Get parameters from request
        if request.method == "POST":
            data = request.get_json() or {}
            name = data.get("name", "Banking Customer")
            room = data.get("room", None)
        else:
            name = request.args.get("name", "Banking Customer")
            room = request.args.get("room", None)
        
        # Generate room name if not provided
        if not room:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            room = loop.run_until_complete(generate_room_name())
            loop.close()
        
        # Create access token
        token = api.AccessToken(
            api_key=os.getenv("LIVEKIT_API_KEY"),
            api_secret=os.getenv("LIVEKIT_API_SECRET")
        ) \
        .with_identity(name) \
        .with_name(name) \
        .with_grants(api.VideoGrants(
            room_join=True,
            room=room,
            can_publish=True,
            can_subscribe=True
        ))
        
        jwt_token = token.to_jwt()
        
        return jsonify({
            "token": jwt_token,
            "room": room,
            "name": name,
            "url": os.getenv("LIVEKIT_URL", "wss://localhost:7880")
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "banking-agent-server"})

@app.route("/", methods=["GET"])
def index():
    """Root endpoint with basic info"""
    return jsonify({
        "service": "Banking Agent Server",
        "version": "1.0.0",
        "endpoints": {
            "/getToken": "Get LiveKit access token",
            "/health": "Health check"
        }
    })

if __name__ == "__main__":
    print("Starting Banking Agent Server...")
    print(f"LiveKit URL: {os.getenv('LIVEKIT_URL', 'Not configured')}")
    print(f"API Key configured: {'Yes' if os.getenv('LIVEKIT_API_KEY') else 'No'}")
    
    app.run(
        host="0.0.0.0", 
        port=int(os.getenv("PORT", 5001)), 
        debug=True
    )
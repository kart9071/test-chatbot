from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import requests
import os
import uuid, logging

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for sessions

# Enable CORS for all routes (React runs on different port, e.g., 5173)
CORS(app, supports_credentials=True)

# n8n webhook endpoint
N8N_WEBHOOK = os.environ.get(
    "N8N_WEBHOOK",
    "http://localhost:5678/webhook/8a455308-728b-4bf0-ac31-b58605f11ba8/chat"
)

logger=logging.basicConfig(
    level=logging.DEBUG,  # log debug and above
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("app.log"),  # log to file
        logging.StreamHandler()          # also log to console
    ]
)

logger = logging.getLogger()

@app.route('/api/chat', methods=['POST'])
def proxy_chat():
    try:
        data = request.get_json(force=True)
        chatinput = data.get("chatinput", "")
        logger.debug(f"got the user query {chatinput}")
        # Generate or retrieve session_id
        if "session_id" not in session:
            session["session_id"] = str(uuid.uuid4())
        session_id = session["session_id"]
        logger.debug(f"got the session id {session_id}")
        payload = {
            "chatInput": chatinput,
            "sessionId": session_id,
            "action": "sendMessage"
        }

        # Forward request to n8n webhook
        resp = requests.post(N8N_WEBHOOK, json=payload, timeout=15)

        # Return response back to frontend
        if "application/json" in resp.headers.get("Content-Type", ""):
            return jsonify(resp.json()), resp.status_code
        else:
            return jsonify({"body": resp.text}), resp.status_code

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=8000, debug=True)

import os
import json
from urllib import error, parse, request as url_request

from flask import Flask, render_template, request, jsonify, send_from_directory
from hrxgpt import ask_ai

app = Flask(__name__)

FIREBASE_API_KEY = os.getenv(
    "FIREBASE_API_KEY",
    "AIzaSyDjzLyXn0CODg9IEfzAQpjQwVk5MGmFdZA",
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(os.path.join(app.root_path, "assets"), filename)


@app.route("/api/chat", methods=["POST"])
def chat():
    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Bearer "):
        return jsonify({"error": "Please sign in with Google to use StudySaathi."}), 401

    id_token = auth_header.removeprefix("Bearer ").strip()

    lookup_url = "https://identitytoolkit.googleapis.com/v1/accounts:lookup?%s" % (
        parse.urlencode({"key": FIREBASE_API_KEY})
    )
    auth_request = url_request.Request(
        lookup_url,
        data=json.dumps({"idToken": id_token}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with url_request.urlopen(auth_request, timeout=8) as auth_response:
            auth_data = json.loads(auth_response.read().decode("utf-8"))
    except (error.URLError, json.JSONDecodeError):
        return jsonify({"error": "Your Google sign-in could not be verified."}), 401

    if not auth_data.get("users"):
        return jsonify({"error": "Your Google sign-in could not be verified."}), 401

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Message is required"}), 400

    user_prompt = data.get("message", "").strip()

    if not user_prompt:
        return jsonify({"error": "Message is required"}), 400

    try:
        response = ask_ai(user_prompt)

        return jsonify({
            "response": response
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)

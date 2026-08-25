from flask import Flask, render_template, request, jsonify
from hrxgpt import ask_ai

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()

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
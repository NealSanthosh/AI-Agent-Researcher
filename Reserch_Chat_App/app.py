import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from agent_orchestrator import ResearchAgent

load_dotenv()

app = Flask(__name__)
agent = ResearchAgent()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Frontend sends:
    {
      "message": "your question",
      "history": [ {"role": "user", "content": "..."}, {"role": "assistant", "content": "..."} ]
    }
    """
    data = request.get_json(force=True) or {}
    user_message = data.get("message", "").strip()
    history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "topic is required"}), 400

    try:
        result = agent.handle_chat(
            user_message=user_message,
            conversation_history=history,
        )
        return jsonify({
            "reply": result["answer"],
            "debug": result.get("debug", {}),
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

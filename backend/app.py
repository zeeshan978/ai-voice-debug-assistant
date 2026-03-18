from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from gtts import gTTS
import ollama

from screenshot_analyzer import analyze_screenshot

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOADS = os.path.join(BASE_DIR, "../uploads")
OUTPUTS = os.path.join(BASE_DIR, "../outputs")

os.makedirs(UPLOADS, exist_ok=True)
os.makedirs(OUTPUTS, exist_ok=True)

@app.route("/")
def home():
    return "Backend working"


@app.route("/audio")
def get_audio():
    path = os.path.join(OUTPUTS, "output.mp3")
    if os.path.exists(path):
        return send_file(path, mimetype="audio/mpeg")
    return "No audio", 404


# ---------------- TEXT ----------------
@app.route("/analyze-text", methods=["POST"])
def analyze_text():
    print("📝 TEXT REQUEST RECEIVED")

    try:
        data = request.get_json()
        code = data.get("code", "")

        if not code.strip():
            return jsonify({"result": "No code provided", "audio": None})

        response = ollama.chat(
            model="gemma:2b",
            messages=[
                {
                    "role": "user",
                    "content": f"Find error in this Python code and explain simply:\n{code}"
                }
            ]
        )

        result = response["message"]["content"]
        result = result.replace("`", "")

        print("🧠 RESULT:", result)

        if "error" in result.lower():
            tts = gTTS(result)
            tts.save(os.path.join(OUTPUTS, "output.mp3"))

            return jsonify({
                "result": result,
                "audio": "http://127.0.0.1:5000/audio"
            })

        return jsonify({"result": result, "audio": None})

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({
            "result": "Error: Make sure 'ollama run gemma:2b' is running",
            "audio": None
        })


# ---------------- IMAGE ----------------
@app.route("/analyze-image", methods=["POST"])
def analyze_image():
    print("📸 IMAGE REQUEST RECEIVED")

    try:
        file = request.files.get("image")

        if not file:
            return jsonify({"result": "No image uploaded", "audio": None})

        path = os.path.join(UPLOADS, "screenshot.png")
        file.save(path)

        result = analyze_screenshot(path)
        result = result.replace("`", "")

        if "error" in result.lower():
            tts = gTTS(result)
            tts.save(os.path.join(OUTPUTS, "output.mp3"))

            return jsonify({
                "result": result,
                "audio": "http://127.0.0.1:5000/audio"
            })

        return jsonify({"result": result, "audio": None})

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"result": "Image analysis error", "audio": None})


if __name__ == "__main__":
    app.run(debug=True)
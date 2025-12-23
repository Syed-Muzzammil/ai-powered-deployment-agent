from flask import Flask, request, jsonify, send_from_directory
import subprocess
import re

app = Flask(__name__, static_folder="ui")

@app.route("/")
def index():
    return send_from_directory("ui", "index.html")


@app.route("/deploy", methods=["POST"])
def deploy():
    data = request.json
    user_input = data.get("command")

    process = subprocess.Popen(
        ["python", "agent.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    stdout, stderr = process.communicate(user_input + "\n")

    # ✅ Extract LIVE_URL printed by agent
    url_match = re.search(r"LIVE_URL:\s*(https://[^\s]+)", stdout)
    live_url = url_match.group(1) if url_match else None

    return jsonify({
        "output": stdout,
        "error": stderr,
        "live_url": live_url
    })


if __name__ == "__main__":
    app.run(debug=True)


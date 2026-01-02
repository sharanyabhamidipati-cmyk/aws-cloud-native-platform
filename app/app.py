from flask import Flask, jsonify
import time, os

app = Flask(__name__)
START_TIME = time.time()

@app.route("/")
def home():
    return jsonify({
        "service": "profile-service",
        "env": os.getenv("ENV", "dev")
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "uptime_seconds": int(time.time() - START_TIME)
    })

@app.route("/ready")
def ready():
    return jsonify({"ready": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)


from flask import Flask
import os, time

app = Flask(__name__)
START = time.time()

@app.route("/")
def home():
    return f"DB_HOST={os.getenv('DB_HOST')} | ENV={os.getenv('APP_ENV')}"
@app.route("/live")
def live():
    return "alive", 200
@app.route("/ready")
def ready():
# simulate not ready for first 15s after start (to prove readiness gating works)
    if time.time() - START < 15:
        return "not ready", 503
    return "ready", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

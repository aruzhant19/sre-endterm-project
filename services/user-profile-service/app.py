from flask import Flask, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

requests_total = Counter("user_profile_requests_total", "Total requests to user profile service")

@app.route("/")
def home():
    requests_total.inc()
    return jsonify({"service": "user-profile-service", "status": "running"})

@app.route("/profile")
def profile():
    requests_total.inc()
    return jsonify({
        "user": {
            "id": 1,
            "name": "Test User",
            "role": "customer"
        }
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5006)
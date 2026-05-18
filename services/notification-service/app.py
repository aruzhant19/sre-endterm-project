from flask import Flask, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

requests_total = Counter("notification_requests_total", "Total requests to notification service")

@app.route("/")
def home():
    requests_total.inc()
    return jsonify({"service": "notification-service", "status": "running"})

@app.route("/notify")
def notify():
    requests_total.inc()
    return jsonify({"message": "Notification sent successfully"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
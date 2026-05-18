from flask import Flask, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import os

app = Flask(__name__)

requests_total = Counter("order_requests_total", "Total requests to order service")
errors_total = Counter("order_errors_total", "Total errors in order service")

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://db:5432/orders")

@app.route("/")
def home():
    requests_total.inc()
    return jsonify({"service": "order-service", "status": "running"})

@app.route("/orders")
def orders():
    requests_total.inc()

    if DATABASE_URL == "wrong-config":
        errors_total.inc()
        return jsonify({"error": "Database configuration error"}), 500

    return jsonify({
        "orders": [
            {"id": 1, "product": "Laptop", "status": "created"}
        ]
    })

@app.route("/health")
def health():
    if DATABASE_URL == "wrong-config":
        return jsonify({"status": "unhealthy"}), 500
    return jsonify({"status": "healthy"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
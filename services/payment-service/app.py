from flask import Flask, jsonify, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

requests_total = Counter("payment_requests_total", "Total requests to payment service")

@app.route("/")
def home():
    requests_total.inc()
    return jsonify({"service": "payment-service", "status": "running"})

@app.route("/payment")
def payment():
    requests_total.inc()
    return jsonify({"message": "Payment processed successfully"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004)
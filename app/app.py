from flask import Flask, jsonify, Response
import time
import random
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# ---- Metrik dasar untuk Prometheus (Latihan 3) ----
REQUEST_COUNT = Counter(
    "app_requests_total", "Total jumlah request yang diterima", ["endpoint"]
)
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds", "Latency response dalam detik", ["endpoint"]
)


@app.route("/")
def index():
    start = time.time()
    REQUEST_COUNT.labels(endpoint="/").inc()
    time.sleep(random.uniform(0.01, 0.15))  # simulasi beban kerja
    REQUEST_LATENCY.labels(endpoint="/").observe(time.time() - start)
    return jsonify(
        message="Hello, DevOps!",
        status="ok",
        timestamp=time.time(),
    )


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

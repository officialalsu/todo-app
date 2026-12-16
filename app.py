import json, logging, time
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

STUDENT = "MOHAMED MAHGOUB MOHAMD  - 2021022234"

class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "time": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "student": STUDENT,
        })

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
log = logging.getLogger("todo")
log.addHandler(handler)
log.setLevel(logging.INFO)

app = Flask(__name__)
tasks = []

REQUESTS = Counter("app_requests_total", "Total requests", ["endpoint", "status"])
LATENCY = Histogram("app_request_seconds", "Request time", ["endpoint"])

@app.before_request
def start_timer():
    request.start = time.time()

@app.after_request
def record(response):
    if request.path != "/metrics":
        REQUESTS.labels(request.path, response.status_code).inc()
        LATENCY.labels(request.path).observe(time.time() - request.start)
    return response

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/tasks")
def list_tasks():
    log.info("Listing %d tasks", len(tasks))
    return jsonify(tasks)

@app.post("/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not title:
        log.warning("Task rejected: missing title")
        return jsonify(error="title is required"), 400
    tasks.append({"id": len(tasks) + 1, "title": title})
    log.info("Task added: %s", title)
    return jsonify(tasks[-1]), 201

@app.get("/fail")
def fail():
    log.error("Simulated error for demo")
    return jsonify(error="something went wrong"), 500

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

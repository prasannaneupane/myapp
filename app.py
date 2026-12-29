
from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Enable Prometheus monitoring
metrics = PrometheusMetrics(app)

@app.route("/")
def home():
    return "Hello everyone! This is test for Flask application."

@app.route("/login")
def login():
    return "This is login page."

@app.route("/api")
def api():
    return {"message": "API working"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

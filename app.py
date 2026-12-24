from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello everyone!This is test for Flask application."
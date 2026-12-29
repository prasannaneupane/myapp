from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello everyone!This is test for Flask application."

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)


@app.route("/login")
def login():
    return "This is login page."


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)         
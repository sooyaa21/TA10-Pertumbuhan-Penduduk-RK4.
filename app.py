from flask import Flask, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/dataset.csv")
def dataset():
    return send_from_directory(BASE_DIR, "dataset.csv")


if __name__ == "__main__":
    print("NUSA Population Intelligence is starting...")
    app.run(host="0.0.0.0", port=8000, debug=True)
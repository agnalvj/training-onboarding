import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    training_day = os.getenv("TRAINING_DAY", "not set")
    return f"Host: {socket.gethostname()} | TRAINING_DAY: {training_day}\n"


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

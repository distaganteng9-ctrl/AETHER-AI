
from flask import Flask, send_file
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

@app.route("/")
def home():
    return send_file(
        os.path.join(BASE_DIR, "AETHER-AI.html")
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=6300,
        debug=True
    )

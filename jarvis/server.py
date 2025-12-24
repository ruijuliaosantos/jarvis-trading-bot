from flask import Flask, jsonify, render_template
from state import STATE
import threading
from engine import engine_loop

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/state")
def state():
    return jsonify(STATE)

def start_engine():
    t = threading.Thread(target=engine_loop, daemon=True)
    t.start()

if __name__ == "__main__":
    start_engine()
    app.run(host="127.0.0.1", port=8000, debug=False)
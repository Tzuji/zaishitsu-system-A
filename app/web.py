import json
from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def api_status():
    with open('../data/data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("在室人数：", data["count"], " 更新時刻：", data["timestamp"])
    
    state = "present" if data["count"] > 0 else "absent"
    return jsonify({"state": state, "count": data["count"], "timestamp": data["timestamp"]})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
    
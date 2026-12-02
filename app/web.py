import json
from flask import Flask, jsonify, render_template

# Webサーバー構築
app = Flask(__name__)

# http://127.0.0.1:8000/にアクセスしたらindex.htmlを表示する
@app.route("/")
def index():
    return render_template("index.html")

# /api/statusにアクセスしたらこの関数を動かす
@app.route("/api/status")
def api_status():
    with open('../data/data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    state = "present" if data["count"] > 0 else "absent"
    # ｛｝の内容をJSONにして返す
    return jsonify({"count": data["count"], "timestamp": data["timestamp"]})

# /api/historyにアクセスしたらこの関数を動かす
@app.route("/api/history")
def api_history():
    with open('../data/history.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    return jsonify(data)

# python web.pyで実行したときにサーバーを起動する
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
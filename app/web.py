from datetime import datetime

from flask import Flask, jsonify, render_template, request
from mysql.connector import Error

try:
    from .detabase import get_db_connection
except ImportError:
    from detabase import get_db_connection

# Webサーバー構築
app = Flask(__name__)

# http://127.0.0.1:8000/にアクセスしたらindex.htmlを表示する
@app.route("/")
def index():
    return render_template("index.html")

# /api/statusにアクセスしたらこの関数を動かす
@app.route("/api/status")
def api_status():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT people_count, update_time "
            "FROM current_status WHERE id = 1"
        )
        row = cursor.fetchone()
        cursor.close()
        connection.close()

        if row is None:
            return jsonify({"count": 0, "timestamp": None})

        return jsonify({
            "count": row["people_count"],
            "timestamp": format_timestamp(row["update_time"]),
        })
    except Error as error:
        app.logger.error("Failed to read current status: %s", error)
        return jsonify({"error": "データベースに接続できません"}), 503

# /api/historyにアクセスしたらこの関数を動かす
@app.route("/api/history")
def api_history():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT people_count, log_time "
            "FROM attendance_logs "
            "ORDER BY log_time DESC, id DESC LIMIT 100"
        )
        rows = cursor.fetchall()
        cursor.close()
        connection.close()

        return jsonify([
            {
                "count": row["people_count"],
                "timestamp": format_timestamp(row["log_time"]),
            }
            for row in rows
        ])
    except Error as error:
        app.logger.error("Failed to read attendance history: %s", error)
        return jsonify({"error": "データベースに接続できません"}), 503


@app.route("/api/status", methods=["POST"])
def update_status():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "JSONリクエストが必要です"}), 400

    count = payload.get("count")
    if isinstance(count, bool) or not isinstance(count, int) or count < 0:
        return jsonify({"error": "count は0以上の整数で指定してください"}), 400

    now = datetime.now()
    connection = None
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO current_status (id, people_count, update_time) "
            "VALUES (1, %s, %s) "
            "ON DUPLICATE KEY UPDATE "
            "people_count = VALUES(people_count), "
            "update_time = VALUES(update_time)",
            (count, now),
        )
        cursor.execute(
            "INSERT INTO attendance_logs (people_count, log_time) "
            "VALUES (%s, %s)",
            (count, now),
        )
        connection.commit()
        cursor.close()
        connection.close()

        return jsonify({"count": count, "timestamp": format_timestamp(now)})
    except Error as error:
        if connection is not None:
            connection.rollback()
            connection.close()
        app.logger.error("Failed to update status: %s", error)
        return jsonify({"error": "データベースに接続できません"}), 503


def format_timestamp(value):
    if isinstance(value, datetime):
        return value.isoformat(timespec="seconds")
    return str(value) if value is not None else None

# python web.pyで実行したときにサーバーを起動する
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
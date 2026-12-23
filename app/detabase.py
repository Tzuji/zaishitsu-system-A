import os

import mysql.connector


def get_db_connection():
    return mysql.connector.connect(
        # MySQLが動いているPCのIPアドレス
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        # MySQLが通信に使用するポート番号
        port=int(os.getenv("MYSQL_PORT", "3306")),
        # MySQLのユーザ名
        user=os.getenv("MYSQL_USER", "root"),
        # MySQLパスワード
        password=os.getenv("MYSQL_PASSWORD", ""),
        # データベース名
        database=os.getenv("MYSQL_DATABASE", "lab1"),
        charset="utf8mb4",
    )
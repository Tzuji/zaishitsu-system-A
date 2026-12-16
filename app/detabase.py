import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host=, # MySQLが動いているPCのIPアドレス
        port=, # MySQLが通信に使用するポート番号
        user=, # MySQLのユーザ名
        password=, # MySQLパスワード
        database= # データベース名
    )
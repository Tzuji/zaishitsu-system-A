-- データベース名：lab1
-- データベースの作成
CREATE DATABASE lab1
CHARACTER SET utf8mb4
COLLATE utf8mb4_general_ci;

-- 使用するデータベースを指定
USE lab1;


-- current_status：現在の在室人数を管理
CREATE TABLE IF NOT EXISTS current_status (
    id INT PRIMARY KEY,         -- 識別用ID
    people_count INT NOT NULL,  -- 現在の在室人数
    update_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP -- 登録日時
);

-- attendance_logs：在室人数の履歴を管理
CREATE TABLE IF NOT EXISTS attendance_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,  -- 履歴の識別用ID
    people_count INT NOT NULL,          -- 記録時点の在室人数
    log_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP    -- 記録日時
);

-- 現在値が存在しない場合に備えて初期行を登録
INSERT INTO current_status (id, people_count, update_time)
VALUES (1, 0, CURRENT_TIMESTAMP)
ON DUPLICATE KEY UPDATE id = id;

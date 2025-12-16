import sqlite3
import os

# DB 경로 (WSL에서 Windows 경로 접근)
BASE_PATH = "/mnt/c/Users/User/databases"
DB_NAME = "meal.db"
DB_PATH = os.path.join(BASE_PATH, DB_NAME)

# DB 연결 (with 사용 → 자동 close)
with sqlite3.connect(DB_PATH) as conn:
    cur = conn.cursor()

    # food 테이블 생성
    create_food_table = """
    CREATE TABLE IF NOT EXISTS food (
        food_id        INTEGER PRIMARY KEY,
        food_name      TEXT NOT NULL,
        calorie_kcal   INTEGER,
        sodium_mg      INTEGER,
        protein_g      REAL,
        carb_g         REAL,
        fat_g          REAL
    );
    """
    cur.execute(create_food_table)

    # meal_log 테이블 생성
    create_meal_log_table = """
    CREATE TABLE IF NOT EXISTS meal_log (
        log_id    INTEGER PRIMARY KEY,
        food_id   INTEGER,
        eat_date  TEXT NOT NULL,
        meal_type TEXT,
        quantity  REAL,
        FOREIGN KEY(food_id) REFERENCES food(food_id)
    );
    """
    cur.execute(create_meal_log_table)

    # meal_log 테이블 생성
    create_meal_log_table = """
        CREATE TABLE daily_goal (
        goal_date TEXT PRIMARY KEY,
        calorie_goal INTEGER,
        protein_goal INTEGER
    );
    """
    cur.execute(create_meal_log_table)
    conn.commit()

print("food, meal_log 테이블 생성 완료")

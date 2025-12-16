from db.connection import get_connection

class StatRepository:

    def daily_summary(self, date):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
        SELECT
            SUM(f.calorie_kcal * m.quantity),
            SUM(f.protein_g * m.quantity),
            SUM(f.carb_g * m.quantity),
            SUM(f.fat_g * m.quantity)
        FROM meal_log m
        JOIN food f ON m.food_id = f.food_id
        WHERE m.eat_date = ?
        """, (date,))

        result = cur.fetchone()
        conn.close()

        return {
            "calorie": result[0] or 0,
            "protein": result[1] or 0,
            "carb": result[2] or 0,
            "fat": result[3] or 0
        }

def weekly_calorie(self, start_date, end_date):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT
        m.eat_date,
        SUM(f.calorie_kcal * m.quantity)
    FROM meal_log m
    JOIN food f ON m.food_id = f.food_id
    WHERE m.eat_date BETWEEN ? AND ?
    GROUP BY m.eat_date
    ORDER BY m.eat_date
    """, (start_date, end_date))

    rows = cur.fetchall()
    conn.close()

    return rows

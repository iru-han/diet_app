from db.connection import get_connection
from entities.meal_log import MealLog

class MealLogRepository:

    def save(self, log: MealLog):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO meal_log (food_id, eat_date, meal_type, quantity)
        VALUES (?, ?, ?, ?)
        """, (
            log.food_id,
            log.eat_date,
            log.meal_type,
            log.quantity
        ))

        conn.commit()
        conn.close()

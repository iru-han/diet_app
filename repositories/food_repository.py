from db.connection import get_connection
from entities.food import Food

class FoodRepository:

    def save(self, food: Food):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO food (food_name, calorie_kcal, sodium_mg,
                          protein_g, carb_g, fat_g)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            food.food_name,
            food.calorie_kcal,
            food.sodium_mg,
            food.protein_g,
            food.carb_g,
            food.fat_g
        ))

        conn.commit()
        conn.close()

    def find_all(self):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM food")
        rows = cur.fetchall()

        conn.close()

        return [Food(*row) for row in rows]

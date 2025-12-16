from repositories.meal_log_repository import MealLogRepository
from entities.meal_log import MealLog

class MealLogService:

    def __init__(self):
        self.repo = MealLogRepository()

    def log_meal(self, food_id, date, meal_type, quantity):
        log = MealLog(
            food_id=food_id,
            eat_date=date,
            meal_type=meal_type,
            quantity=quantity
        )
        self.repo.save(log)

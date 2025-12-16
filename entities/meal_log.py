class MealLog:
    def __init__(self, log_id=None, food_id=None,
                 eat_date=None, meal_type=None, quantity=1.0):
        self.log_id = log_id
        self.food_id = food_id
        self.eat_date = eat_date
        self.meal_type = meal_type
        self.quantity = quantity

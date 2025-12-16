from repositories.food_repository import FoodRepository
from entities.food import Food

class FoodService:

    def __init__(self):
        self.repo = FoodRepository()

    def register_food(self, name, kcal, sodium, protein, carb, fat):
        food = Food(
            food_name=name,
            calorie_kcal=kcal,
            sodium_mg=sodium,
            protein_g=protein,
            carb_g=carb,
            fat_g=fat
        )
        self.repo.save(food)

    def list_foods(self):
        return self.repo.find_all()

class Food:
    def __init__(self, food_id=None, food_name=None,
                 calorie_kcal=None, sodium_mg=None,
                 protein_g=None, carb_g=None, fat_g=None):
        self.food_id = food_id
        self.food_name = food_name
        self.calorie_kcal = calorie_kcal
        self.sodium_mg = sodium_mg
        self.protein_g = protein_g
        self.carb_g = carb_g
        self.fat_g = fat_g

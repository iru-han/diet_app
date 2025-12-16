import csv
from services.food_service import FoodService

def import_food_csv(path):
    service = FoodService()
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            service.register_food(
                row["name"],
                int(row["kcal"]),
                int(row["sodium"]),
                float(row["protein"]),
                float(row["carb"]),
                float(row["fat"])
            )

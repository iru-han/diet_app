from services.food_service import FoodService

def test_food_insert():
    service = FoodService()
    service.register_food(
        "닭가슴살",
        120,
        80,
        23,
        1,
        2
    )

    foods = service.list_foods()
    assert len(foods) > 0

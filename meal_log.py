from repositories.meal_log_repository import MealLogRepository
from repositories.food_repository import FoodRepository
from datetime import date

meal_repo = MealLogRepository()
food_repo = FoodRepository()

# from crawlers.fatsecret_crawler import FatSecretCrawler

# crawler = FatSecretCrawler()
# crawler.search_and_save("현미밥")


def add_meal():
    foods = food_repo.find_all()
    for f in foods:
        print(f"{f[0]} : {f[1]}")

    food_id = int(input("food_id: "))
    eat_date = input(f"날짜 (기본 {date.today()}): ").strip()
    if not eat_date:
        eat_date = str(date.today())

    meal_type = input("끼니: ")
    quantity = float(input("수량: "))

    meal_repo.save(food_id, eat_date, meal_type, quantity)
    print("✅ 식단 기록 완료")


def show_by_date():
    d = input("날짜 (YYYY-MM-DD): ")
    rows = meal_repo.find_by_date(d)

    total = 0
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]}인분 | {r[4]} kcal")
        total += r[4]

    print(f"총 섭취 칼로리: {total} kcal")


def main():
    while True:
        print("\n=== 식단 기록 ===")
        print("1. 기록 추가")
        print("2. 날짜 조회")
        print("0. 종료")

        c = input("선택: ")
        if c == "1":
            add_meal()
        elif c == "2":
            show_by_date()
        elif c == "0":
            break


if __name__ == "__main__":
    main()

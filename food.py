from repositories.food_repository import FoodRepository

repo = FoodRepository()


def add_food():
    name = input("음식명: ").strip()
    calorie = input("칼로리: ").strip()
    sodium = input("나트륨: ").strip()

    calorie = int(calorie) if calorie else None
    sodium = int(sodium) if sodium else None

    repo.save(name, calorie, sodium)
    print("✅ 음식 등록 완료")


def list_food():
    foods = repo.find_all()
    print("\n[ 음식 목록 ]")
    for f in foods:
        print(f"ID:{f[0]} | {f[1]} | {f[2]} kcal | Na:{f[3]} mg")


def main():
    while True:
        print("\n=== Food 관리 ===")
        print("1. 음식 등록")
        print("2. 음식 목록")
        print("0. 종료")

        c = input("선택: ").strip()
        if c == "1":
            add_food()
        elif c == "2":
            list_food()
        elif c == "0":
            break


if __name__ == "__main__":
    main()

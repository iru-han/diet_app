import requests
from bs4 import BeautifulSoup
from services.food_service import FoodService
import time

class FatSecretCrawler:
    BASE_URL = "https://www.fatsecret.kr/칼로리-영양소/search"

    def __init__(self):
        self.food_service = FoodService()

    def search_and_save(self, query, max_results=5, delay=1):
        """
        query: 검색어
        max_results: 최대 등록 수
        delay: 요청 사이 딜레이 (초)
        """
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        params = {"q": query}
        res = requests.get(self.BASE_URL, params=params, headers=headers)
        res.raise_for_status()

        soup = BeautifulSoup(res.text, "html.parser")

        foods = []

        # 실제 사이트 HTML 구조에 따라 CSS 선택자 조정 필요
        for item in soup.select(".generic.searchResults .food")[:max_results]:
            name_tag = item.select_one(".title")
            calorie_tag = item.select_one(".calories")

            if not name_tag or not calorie_tag:
                continue

            name = name_tag.get_text(strip=True)
            calorie_text = calorie_tag.get_text(strip=True)
            calorie = int(''.join(filter(str.isdigit, calorie_text)))

            foods.append({"name": name, "calorie": calorie})

        # DB 저장
        for f in foods:
            print(f"등록: {f['name']} ({f['calorie']} kcal)")
            self.food_service.register_food(
                f['name'],
                f['calorie'],
                sodium=0,   # 기본값 0
                protein=0,
                carb=0,
                fat=0
            )
            time.sleep(delay)  # 요청 딜레이

        return foods

from repositories.stat_repository import StatRepository

class StatService:

    def __init__(self):
        self.repo = StatRepository()

    def get_daily_summary(self, date):
        return self.repo.daily_summary(date)

    def get_weekly_calorie(self, start, end):
        return self.repo.weekly_calorie(start, end)

from fastapi import FastAPI
from services.stat_service import StatService

app = FastAPI()

@app.get("/stats/daily")
def daily(date: str):
    return StatService().get_daily_summary(date)

import json

from fastapi import FastAPI
from contextlib import asynccontextmanager
# from apscheduler.schedulers.background import BackgroundScheduler
# from apscheduler.triggers.cron import CronTrigger

from app.core.config import settings
from app.api.router import router as main_router
from app.core.bin_data import fetch_bins_data

# Auto update / sync with the website for bins collection datas
# def update_data():
#     fetch_bins_data()
#     print("data updated")

# scheduler = BackgroundScheduler()
# trigger = CronTrigger(hour=3, minute=00)
# scheduler.add_job(update_data, trigger)
# scheduler.start()
#
# scheduler_2 = BackgroundScheduler()
# trigger_2 = CronTrigger(hour=11, minute=00)
# scheduler_2.add_job(update_data, trigger_2)
# scheduler_2.start()
#
# scheduler_3 = BackgroundScheduler()
# trigger_3 = CronTrigger(hour=19, minute=00)
# scheduler_3.add_job(update_data, trigger_3)
# scheduler_3.start()

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        test = json.load(open('./app/data/bins_collection.json'))
        if test:
            print("data found")
            yield
            # scheduler.shutdown()
            # scheduler_2.shutdown()
            # scheduler_3.shutdown()
    except FileNotFoundError:
        fetch_bins_data()
        print("data not found, \nwaiting for data")
        yield
        # scheduler.shutdown()
        # scheduler_2.shutdown()
        # scheduler_3.shutdown()


app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)

@app.get("/")
@app.head("/")
def root():
    return {"Application": "Bin Collection Dates"}

app.include_router(main_router, prefix="/api")

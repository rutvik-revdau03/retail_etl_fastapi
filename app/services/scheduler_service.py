from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.config import CRON_HOUR, CRON_MINUTE
from app.services.etl_service import run_etl

scheduler = AsyncIOScheduler()

def start_scheduler():
    # Schedule the ETL job to run daily at the specified hour and minute
    scheduler.add_job(
        run_etl, 
        trigger='cron', 
        hour=int(CRON_HOUR), 
        minute=int(CRON_MINUTE), 
        id='daily_etl_job', 
        replace_existing=True
    )
    
    scheduler.start()
    print(f"Scheduler started! ETL mapped to run daily at {CRON_HOUR}:{CRON_MINUTE}.")

def stop_scheduler():
    scheduler.shutdown()
    print("Scheduler shutdown.")

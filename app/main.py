from fastapi import FastAPI
from app.services.startup_service import startup_process
from app.services.scheduler_service import start_scheduler, stop_scheduler
from app.routers import users, products, orders, reports, order_items

app = FastAPI()

@app.on_event("startup")
def startup_event():
    startup_process()
    start_scheduler()

@app.on_event("shutdown")
def shutdown_event():
    stop_scheduler()


app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(reports.router)
app.include_router(order_items.router)
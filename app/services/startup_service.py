import pymysql
from sqlalchemy import create_engine
from app.config import *
from app.database import Base
from app.services.etl_service import run_etl


def create_database_if_not_exists():

    conn = pymysql.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        port=int(MYSQL_PORT)
    )

    cursor = conn.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB}")

    conn.close()


def create_tables():

    from app.models.user_model import User
    from app.models.product_model import Product
    from app.models.order_model import Order
    from app.models.order_item_model import OrderItem

    engine = create_engine(DATABASE_URL)

    Base.metadata.create_all(engine)


def startup_process():

    print("Checking database...")

    create_database_if_not_exists()

    print("Checking tables...")

    create_tables()

    print("Running ETL...")

    run_etl()

    print("Startup process completed.")
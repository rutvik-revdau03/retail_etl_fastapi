import pandas as pd
from sqlalchemy import create_engine, text
from app.config import DATABASE_URL, CSV_FILE

engine = create_engine(DATABASE_URL)

def run_etl():

    df = pd.read_csv(CSV_FILE)

    df.drop_duplicates(inplace=True)

    users = df[['user_id','user_name','email','country','city']].drop_duplicates(subset=['user_id'])

    products = df[['product_id','product_name','category','price_usd']].drop_duplicates(subset=['product_id'])

    orders = df[['order_id','user_id','order_datetime','payment_method','order_status']].drop_duplicates(subset=['order_id'])

    order_items = df[['order_id','product_id','quantity','price_usd','total_amount_usd']]

    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
        conn.execute(text("TRUNCATE TABLE order_items;"))
        conn.execute(text("TRUNCATE TABLE orders;"))
        conn.execute(text("TRUNCATE TABLE products;"))
        conn.execute(text("TRUNCATE TABLE users;"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

    users.to_sql("users", engine, if_exists="append", index=False)
    products.to_sql("products", engine, if_exists="append", index=False)
    orders.to_sql("orders", engine, if_exists="append", index=False)
    order_items.to_sql("order_items", engine, if_exists="append", index=False)

    print("ETL completed")
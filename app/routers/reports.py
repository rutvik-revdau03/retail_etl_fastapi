from fastapi import APIRouter, Query
from fastapi.responses import FileResponse
from sqlalchemy import create_engine, text
import pandas as pd
from typing import Optional
from app.config import DATABASE_URL

router = APIRouter(prefix="/reports", tags=["Reports"])

engine = create_engine(DATABASE_URL)

@router.get("/sales", summary="Download sales report as CSV", description="Returns a downloadable CSV file of sales data. Join across orders, order_items, users, and products. All filter parameters are optional - combine any of them.")
def download_sales_report(
    date_from: Optional[str] = Query(None, description="Filter from date (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)"),
    date_to: Optional[str] = Query(None, description="Filter to date (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)"),
    username: Optional[str] = Query(None, description="Filter by user name (partial match)"),
    product: Optional[str] = Query(None, description="Filter by product name (partial match)"),
    category: Optional[str] = Query(None, description="Filter by product category"),
    country: Optional[str] = Query(None, description="Filter by user country"),
    city: Optional[str] = Query(None, description="Filter by user city"),
    status: Optional[str] = Query(None, description="Filter by order status"),
    payment_method: Optional[str] = Query(None, description="Filter by payment method")
):
    query = """
    SELECT 
        o.order_id, 
        o.order_datetime, 
        o.order_status, 
        o.payment_method,
        u.user_name, 
        u.country, 
        u.city, 
        p.product_name, 
        p.category, 
        oi.quantity, 
        oi.price_usd as item_price, 
        oi.total_amount_usd
    FROM orders o
    LEFT JOIN users u ON o.user_id = u.user_id
    LEFT JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.product_id
    WHERE 1=1
    """
    params = {}

    if date_from:
        query += " AND o.order_datetime >= :date_from"
        params['date_from'] = date_from
    if date_to:
        query += " AND o.order_datetime <= :date_to"
        params['date_to'] = date_to
    if username:
        query += " AND u.user_name LIKE :username"
        params['username'] = f"%{username}%"
    if product:
        query += " AND p.product_name LIKE :product"
        params['product'] = f"%{product}%"
    if category:
        query += " AND p.category = :category"
        params['category'] = category
    if country:
        query += " AND u.country = :country"
        params['country'] = country
    if city:
        query += " AND u.city = :city"
        params['city'] = city
    if status:
        query += " AND o.order_status = :status"
        params['status'] = status
    if payment_method:
        query += " AND o.payment_method = :payment_method"
        params['payment_method'] = payment_method

    with engine.connect() as conn:
        df = pd.read_sql(text(query), conn, params=params)

    file = "sales_report.csv"
    df.to_csv(file, index=False)

    return FileResponse(file, media_type='text/csv', filename=file)
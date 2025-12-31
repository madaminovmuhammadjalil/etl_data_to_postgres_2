from sqlalchemy import create_engine
from transform import dim_product,dim_date,dim_customer,fact_sales
engine = create_engine(
    "postgresql://postgres:postgres@localhost:5432/data_werehouse"
)

dim_customer.to_sql(
    "dim_customer",
    engine,
    schema="analytics",
    if_exists="replace",
    index=False
)

dim_product.to_sql(
    "dim_product",
    engine,
    schema="analytics",
    if_exists="replace",
    index=False
)

dim_date.to_sql(
    "dim_date",
    engine,
    schema="analytics",
    if_exists="replace",
    index=False
)

fact_sales.to_sql(
    "fact_sales",
    engine,
    schema="analytics",
    if_exists="replace",
    index=False
)

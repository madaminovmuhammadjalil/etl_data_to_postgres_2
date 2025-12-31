from main import data

data = data.drop_duplicates()
data["city"] = data["city"].fillna("unknown")

dim_customer = (
    data[["customer", "city"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_customer["customer_id"] = dim_customer.index + 1
# ---------------------------------
dim_product = (
    data[["product", "price"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_product["product_id"] = dim_product.index + 1
#------------------------------------
dim_date = (
    data[["order_date"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

dim_date["date_id"] = dim_date.index + 1
# -----------------------------------------------
data = data.merge(
    dim_customer,
    on=["customer", "city"],
    how="left"
)

data = data.merge(
    dim_product,
    on=["product", "price"],
    how="left"
)

data = data.merge(
    dim_date,
    on=["order_date"],
    how="left"
)
fact_sales = data[[
    "order_id",
    "customer_id",
    "product_id",
    "date_id",
    "quantity"
]]
# -------------------------------------------

print(dim_product)

import json
import pandas as pd
import duckdb
import logging

logging.basicConfig(filename="errors.log", level=logging.INFO)

# load json
with open("sales_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.json_normalize(data, sep="_")

# ensure required columns exist
cols = [
    "transaction_id", "customer_id", "product_id", "product_name",
    "product_category", "product_price", "quantity",
    "discount", "date", "region"
]

for c in cols:
    if c not in df.columns:
        df[c] = None

# clean numeric fields
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["discount"] = pd.to_numeric(df["discount"], errors="coerce").fillna(0)
df["product_price"] = pd.to_numeric(df["product_price"], errors="coerce").fillna(0)

# filter invalid rows
df = df[df["transaction_id"].notna()]
df = df[df["quantity"].notna()]
df = df[df["quantity"] >= 0]

# date fix
df["date"] = pd.to_datetime(df["date"], errors="coerce").astype(str)
df["date"] = df["date"].replace("NaT", None)

# log invalid rows
for _, row in df[df["quantity"] < 0].iterrows():
    logging.info(f"Invalid quantity: {row.get('transaction_id')}")

# total value
df["total_value"] = df["product_price"] * df["quantity"] * (1 - df["discount"])

# duckdb connection
con = duckdb.connect("assessment.duckdb")

# create table
con.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id VARCHAR,
    customer_id VARCHAR,
    product_id VARCHAR,
    product_name VARCHAR,
    product_category VARCHAR,
    product_price DOUBLE,
    quantity DOUBLE,
    discount DOUBLE,
    date VARCHAR,
    region VARCHAR,
    total_value DOUBLE
)
""")

# register dataframe
con.register("t", df)

# explicit column insert
con.execute("""
INSERT INTO transactions
SELECT
    transaction_id,
    customer_id,
    product_id,
    product_name,
    product_category,
    product_price,
    quantity,
    discount,
    date,
    region,
    total_value
FROM t
""")

print("ETL completed successfully. Rows:", len(df))

con.close()
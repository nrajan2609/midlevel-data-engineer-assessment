import pandas as pd

df = pd.read_json("customer_data.json")
df.to_csv("customer_data.csv", index=False)

print("CSV created successfully")

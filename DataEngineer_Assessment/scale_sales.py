import json
import copy

# load original data
with open("sales_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

scaled_data = []

# scale to 700 records
target_size = 700

for i in range(target_size):
    for row in data:
        new_row = copy.deepcopy(row)

        # modify key fields safely
        new_row["transaction_id"] = f"{row.get('transaction_id','TX')}_{i}"
        new_row["customer_id"] = f"{row.get('customer_id','CUST')}_{i}"

        if "date" in new_row and new_row["date"]:
            new_row["date"] = str(new_row["date"])

        scaled_data.append(new_row)

        if len(scaled_data) >= target_size:
            break
    if len(scaled_data) >= target_size:
        break

# save new dataset
with open("sales_data_large.json", "w", encoding="utf-8") as f:
    json.dump(scaled_data, f, indent=2)

print("Created sales_data_large.json with rows:", len(scaled_data))

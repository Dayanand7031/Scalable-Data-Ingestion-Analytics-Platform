# import pandas as pd

# df = pd.read_csv("data/customers.csv")

# print("Rows:", len(df))
# print("Columns:", df.columns.tolist())

# duplicates = df["email"].duplicated().sum()

# print("Duplicate emails:", duplicates)




# import pandas as pd

# df = pd.read_csv("data/orders.csv")

# print("Rows:", len(df))
# print("Columns:", df.columns.tolist())

# print("\nStatus Distribution:")
# print(df["status"].value_counts())

# print("\nRevenue:")
# print(df["amount"].describe())

# print("\nCustomer IDs:")
# print(df["customer_id"].min())
# print(df["customer_id"].max())

import pandas as pd

df = pd.read_csv("data/orders.csv")

customer_orders = (
    df.groupby("customer_id")
      .size()
)

print(
    "Customers with >1 order:",
    (customer_orders > 1).sum()
)

print(
    "Average orders per customer:",
    customer_orders.mean()
)
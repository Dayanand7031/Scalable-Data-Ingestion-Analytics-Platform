import pandas as pd

customers_df = None
orders_df = None
refunds_df = None


def load_data():
    global customers_df
    global orders_df
    global refunds_df

    customers_df = pd.read_csv("data/customers.csv")
    orders_df = pd.read_csv("data/orders.csv")
    refunds_df = pd.read_csv("data/refunds.csv")

    print("Data loaded successfully")
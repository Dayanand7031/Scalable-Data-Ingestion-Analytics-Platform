import os
import time
import random

import pandas as pd
from faker import Faker


# ======================
# Reproducible Seed
# ======================

SEED = 42

random.seed(SEED)
Faker.seed(SEED)

fake = Faker()


# ======================
# Configuration
# ======================

TOTAL_ORDERS = 1_000_000
TOTAL_CUSTOMERS = 100_000

CHUNK_SIZE = 10_000

OUTPUT_FILE = "data/orders.csv"


# ======================
# Setup
# ======================

os.makedirs("data", exist_ok=True)

if os.path.exists(OUTPUT_FILE):
    os.remove(OUTPUT_FILE)

start_time = time.time()


# ======================
# Generate Orders
# ======================

for start in range(1,TOTAL_ORDERS + 1,CHUNK_SIZE):

    end = min(
        start + CHUNK_SIZE,
        TOTAL_ORDERS + 1
    )

    orders = []

    for order_id in range(start, end):

        orders.append(
            {
                "id": order_id,

                "customer_id":
                    random.randint(
                        1,
                        TOTAL_CUSTOMERS
                    ),

                "amount":
                    round(
                        random.uniform(20, 500),
                        2
                    ),

                "status": random.choices(
                    ["completed", "cancelled"],
                    weights=[95, 5]
                        )[0],

                "created_at":
                    fake.date_between(
                        start_date="-2y",
                        end_date="today"
                    )
            }
        )

    df = pd.DataFrame(orders)

    if start == 1:

        df.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

    else:

        df.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    processed = end - 1

    percent = round(
        (processed / TOTAL_ORDERS) * 100,
        2
    )

    print(
        f"Generated Orders "
        f"{start} to {end-1} "
        f"({percent}%)"
    )


# ======================
# Summary
# ======================

end_time = time.time()

print(
    f"\nFinished generating "
    f"{TOTAL_ORDERS:,} orders "
    f"in {end_time - start_time:.2f} seconds"
)




# How did you design the Orders schema?

# "I started from the analytics requirements and worked backward."
# " The schema includes order_id, customer_id, amount, status, and created_at."
# " These fields are sufficient to support revenue calculations, "
# "repeat customer analysis, time-series revenue trends, customer "
# "spend aggregation, and refund reconciliation while keeping the dataset "
# "compact and query-efficient."


# "I modeled a small percentage of cancelled orders"
# " to better reflect real-world transaction datasets."
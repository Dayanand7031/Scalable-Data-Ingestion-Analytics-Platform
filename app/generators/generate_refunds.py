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

TOTAL_REFUNDS = 200_000

REFUND_REASONS = [
    "Customer Request",
    "Damaged Item",
    "Wrong Product",
    "Duplicate Order"
]

OUTPUT_FILE = "data/refunds.csv"


# ======================
# Setup
# ======================

os.makedirs("data", exist_ok=True)

if os.path.exists(OUTPUT_FILE):
    os.remove(OUTPUT_FILE)

start_time = time.time()


# ======================
# Load Orders
# ======================

print("Loading orders...")

orders = pd.read_csv(
    "data/orders.csv",
    usecols=[
        "id",
        "amount",
        "status"
    ]
)

print(f"Loaded {len(orders):,} orders")


# ======================
# Completed Orders Only
# ======================

completed_orders = orders[
    orders["status"] == "completed"
]

print(
    f"Completed Orders: "
    f"{len(completed_orders):,}"
)


# ======================
# Sample Orders
# ======================

refund_orders = completed_orders.sample(
    n=TOTAL_REFUNDS,
    random_state=SEED
)

print(
    f"Selected "
    f"{len(refund_orders):,} "
    f"orders for refunds"
)


# ======================
# Generate Refunds
# ======================

refunds = []

for refund_id, (_, order) in enumerate(
    refund_orders.iterrows(),
    start=1
):

    refund_amount = round(
        random.uniform(
            1,
            float(order["amount"])
        ),
        2
    )

    refunds.append(
        {
            "id": refund_id,

            "order_id":
                int(order["id"]),

            "refund_amount":
                refund_amount,

            "reason":
                random.choice(
                    REFUND_REASONS
                ),

            "created_at":
                fake.date_between(
                    start_date="-1y",
                    end_date="today"
                )
        }
    )

    if refund_id % 10000 == 0:

        print(
            f"Generated "
            f"{refund_id:,} refunds"
        )


# ======================
# Save CSV
# ======================

refunds_df = pd.DataFrame(refunds)

refunds_df.to_csv(
    OUTPUT_FILE,
    index=False
)


# ======================
# Summary
# ======================

end_time = time.time()

print(
    f"\nFinished generating "
    f"{TOTAL_REFUNDS:,} refunds "
    f"in {end_time - start_time:.2f} seconds"
)




# If asked:

# How did you ensure refund data quality?

# Answer:

# Refunds are generated only from completed orders.
# Each refund references a valid order ID and the refund amount 
# is constrained to be less than or equal to the original order value. 
# This preserves referential integrity and ensures downstream analytics 
# such as net revenue remain accurate.
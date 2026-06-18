import random
import pandas as pd
from faker import Faker
import os
import time


start_time = time.time()
# Reproducible seed
SEED = 42

random.seed(SEED)
Faker.seed(SEED)

fake = Faker()


os.makedirs("data", exist_ok=True)
TOTAL_CUSTOMERS = 100_000
CHUNK_SIZE = 5_000



OUTPUT_FILE = "data/customers.csv"

if os.path.exists(OUTPUT_FILE):
    os.remove(OUTPUT_FILE)

for start in range(1, TOTAL_CUSTOMERS + 1, CHUNK_SIZE):

    end = min(start + CHUNK_SIZE, TOTAL_CUSTOMERS + 1)

    customers = []

    for customer_id in range(start, end):

        customers.append(
            {
                "id": customer_id,
                "name": fake.name(),
                "email": fake.unique.email(),
                "created_at": fake.date_between(
                    start_date="-2y",
                    end_date="today"
                )
            }
        )

    df = pd.DataFrame(customers)

    # First chunk creates file
    if start == 1:
        df.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="w"
        )

    # Remaining chunks append
    else:
        df.to_csv(
            OUTPUT_FILE,
            index=False,
            mode="a",
            header=False
        )

    print(
        f"Generated customers {start} to {end-1}"
    )

end_time = time.time()

print( f"Finished generating 100,000 customers "
    f"in {end_time - start_time:.2f} seconds")



# I generated customer records in batches of 5,000 and streamed 
# them directly to CSV instead of holding all 100,000 records in memory.
# This keeps memory usage predictable and demonstrates a scalable approach that
# can easily be extended to millions of records.



# Why did you choose 5000 as the chunk size?

# I chose a chunk size of 5000 as a balance between memory usage 
# and disk I/O. Smaller chunks increase write operations, while larger chunks 
# consume more memory. For 100k records, 5000 provides predictable 
# memory usage and good throughput.
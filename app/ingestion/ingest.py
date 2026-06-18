import time
import requests

from sqlalchemy.dialects.postgresql import insert

from app.db.session import SessionLocal
from app.db.models import (
    Customer,
    Order,
    Refund
)

BASE_URL = "http://127.0.0.1:8050/mock"
PAGE_SIZE = 5000


def ingest_endpoint(endpoint: str, model):

    db = SessionLocal()

    page = 1

    total_processed = 0

    start_time = time.time()

    try:

        while True:

            print(
                f"Fetching {endpoint} page {page}"
            )

            response = requests.get(
                f"{BASE_URL}/{endpoint}",
                params={
                    "page": page,
                    "size": PAGE_SIZE
                }
            )

            response.raise_for_status()

            payload = response.json()

            records = payload["data"]

            if not records:
                break

            stmt = insert(model).values(records)

            pk_column = list(
                model.__table__.primary_key.columns
            )[0].name

            stmt = stmt.on_conflict_do_nothing(
                index_elements=[pk_column]
)

            result = db.execute(stmt)

            db.commit()

            total_processed += len(records)

            print(
                f"Processed {len(records)} records "
                f"(Total Processed: {total_processed})"
            )

            if not payload["has_next"]:
                break

            page += 1

        elapsed = time.time() - start_time

        print(
            f"\nFinished {endpoint}: "
            f"{total_processed:,} records "
            f"in {elapsed:.2f} seconds"
        )

    except Exception as e:

        db.rollback()

        print(
            f"Error ingesting {endpoint}: {e}"
        )

    finally:

        db.close()


if __name__ == "__main__":

    # ingest_endpoint(
    #     "customers",
    #     Customer
    # )

    # ingest_endpoint(
    #     "orders",
    #     Order
    # )

    ingest_endpoint(
        "refunds",
        Refund
    )


# import requests

# from app.db.session import SessionLocal
# from app.db.models import Customer


# BASE_URL = "http://127.0.0.1:8050/mock/customers"

# PAGE_SIZE = 5000


# def ingest_customers():

#     db = SessionLocal()

#     page = 1

#     total_inserted = 0

#     try:

#         while True:

#             print(f"Fetching page {page}")

#             response = requests.get(
#                 BASE_URL,
#                 params={
#                     "page": page,
#                     "size": PAGE_SIZE
#                 }
#             )

#             response.raise_for_status()

#             payload = response.json()

#             records = payload["data"]

#             if not records:
#                 break

#             db.bulk_insert_mappings(
#                 Customer,
#                 records
#             )

#             db.commit()

#             total_inserted += len(records)

#             print(
#                 f"Inserted {len(records)} customers "
#                 f"(Total: {total_inserted})"
#             )

#             if not payload.get("has_next"):
#                 break

#             page += 1

#         print(
#             f"\nFinished ingesting "
#             f"{total_inserted:,} customers"
#         )

#     except Exception as e:

#         db.rollback()

#         print(f"Error: {e}")

#     finally:

#         db.close()


# if __name__ == "__main__":

#     ingest_customers()



# I would mention:

# The ingestion pipeline should be idempotent. In production I would use
# PostgreSQL upsert semantics (ON CONFLICT DO NOTHING or ON CONFLICT DO UPDATE)
# to prevent duplicate records when ingestion jobs are re-run.
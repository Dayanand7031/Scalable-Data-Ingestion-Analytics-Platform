from fastapi import APIRouter
from app.db.session import SessionLocal
from fastapi import Query
from app.services.analytics_service import (
    get_summary,
    get_revenue_trends,
    get_top_customers
)

router = APIRouter()

@router.get("/summary")
def analytics_summary():

    db = SessionLocal()

    try:

        return get_summary(db)

    finally:

        db.close()


@router.get("/revenue-trends")
def revenue_trends():

    db = SessionLocal()

    try:

        return get_revenue_trends(db)

    finally:

        db.close()


@router.get("/top-customers")
def top_customers(
    limit: int = Query(
        10,
        ge=1,
        le=100
    )
):

    db = SessionLocal()

    try:

        return get_top_customers(
            db,
            limit
        )

    finally:

        db.close()
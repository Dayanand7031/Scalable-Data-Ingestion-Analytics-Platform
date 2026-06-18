from fastapi import APIRouter, Query
from app.services import data_loader
from app.services.mock_api_pagination_service import paginate

router = APIRouter()


@router.get("/customers")
def get_customers(
    page: int = 1,
    size: int = Query(100, ge=1, le=5000)
):
    return paginate(
        data_loader.customers_df,
        page,
        size
    )
    
@router.get("/orders")
def get_orders(
    page: int = 1,
    size: int = Query(100, ge=1, le=5000)
):

    return paginate(
        data_loader.orders_df,
        page, 
        size
    )
    
@router.get("/refunds")
def get_refunds(
    page: int = 1,
    size: int = Query(100, ge=1, le=5000)
):

    return paginate(
        data_loader.refunds_df,
        page,
        size
    )
    
    


# I started by analyzing the assignment requirements and broke the solution into four 
# milestones. The first milestone focuses on generating reproducible datasets and
# exposing them through paginated mock APIs. I generated 100k customers, 1M orders,
# and 200k refunds using chunk-based processing to keep memory usage predictable. 
# The APIs simulate external systems that will later be consumed by the ingestion service.
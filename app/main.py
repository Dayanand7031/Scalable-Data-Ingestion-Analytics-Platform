from fastapi import FastAPI

from app.api.mock_api import router

from app.services.data_loader import (
    load_data
)
from app.middleware.timing import (
    timing_middleware
)
from app.api.analytics import (
    router as analytics_router
)

app = FastAPI(
    title="Backend Engineering Assignment"
)


@app.on_event("startup")
def startup():

    load_data()
    
    
app.include_router(
    router,
    prefix="/mock",
    tags=["Mock APIs"]
)


app.include_router(
    analytics_router,
    prefix="/analytics",
    tags=["Analytics"]
)

app.middleware("http")(
    timing_middleware
)



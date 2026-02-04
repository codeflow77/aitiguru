from fastapi import FastAPI

from api_service.routers import orders_router

app = FastAPI(title="AITI Guru Task 3")

app.include_router(orders_router, prefix="/orders")


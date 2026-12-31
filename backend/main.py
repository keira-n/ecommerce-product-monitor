from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from backend.database.connection import engine

app = FastAPI(
    title="E-Commerce Product Monitor",
    description="Product scraping, price comparison, and authenticity assessment",
    version="0.1.0",
)


@app.get("/", tags=["General"])
def root():
    return {
        "application": "E-Commerce Product Monitor",
        "version": "0.1.0",
        "status": "running",
    }


@app.get("/health", tags=["Health"])
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except SQLAlchemyError:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "database": "unavailable",
            },
        )
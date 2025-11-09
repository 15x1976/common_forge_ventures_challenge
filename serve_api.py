from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from utils.logger import setup_logger
import pandas as pd
import os
from contextlib import asynccontextmanager

logger = setup_logger()

DATA_PATH = "data/enriched/people_enriched.csv"

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan handler for startup and shutdown logs.
    """
    logger.info("Starting FastAPI service...")
    yield
    logger.info("Shutting down FastAPI service...")

app = FastAPI(lifespan=lifespan)

@app.get("/")
def root():
    """
    Root endpoint for service status check.
    """
    return {"message": "Star Wars Data API is running."}

@app.get("/health")
def health_check():
    """
    Health check endpoint.
    """
    return {"status": "ok"}

@app.get("/enriched")
def get_enriched_data(limit: int = 100):
    """
    Returns enriched Star Wars character data.
    Optional query param 'limit' to restrict result size.
    """
    if not os.path.exists(DATA_PATH):
        logger.error(f"File not found: {DATA_PATH}")
        raise HTTPException(status_code=404, detail="Enriched data not found")

    try:
        df = pd.read_csv(DATA_PATH)
        df = df.fillna("Unknown")
        records = df.head(limit).to_dict(orient="records")
        logger.info(f"Returning {len(records)} enriched records.")
        return JSONResponse(content=records)
    except Exception as e:
        logger.error(f"Error reading enriched data: {e}")
        raise HTTPException(status_code=500, detail="Error reading enriched data")

if __name__ == "__main__":
    import uvicorn
    logger.info("Launching Uvicorn server on http://0.0.0.0:8000 ...")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

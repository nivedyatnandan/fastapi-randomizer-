from fastapi import FastAPI
from app.routers.random import router as random_router #--- from the folder path import router as this

app = FastAPI(title="Randomizer API")

app.include_router(random_router)
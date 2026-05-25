from fastapi import FastAPI
from app.routes.search import router as search_router
from app.routes.health import router as health_router

app = FastAPI(
    title="MedMitra ML/Search API"
)

app.include_router(search_router)
app.include_router(health_router)
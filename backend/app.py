from fastapi import FastAPI
from backend.routes.generate import router

app = FastAPI(title="AI Product Ideation API")

app.include_router(router)
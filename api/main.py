from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.health import router as health_router
from api.v1.router import router as api_v1_router

app = FastAPI(title='Flight Checker API', version='0.0.1')

app.include_router(health_router, prefix='/health', tags=['health'])

app.include_router(api_v1_router, prefix='/api/v1')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],  # TODO: add prod URL
    allow_credentials=True,
    allow_methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
    allow_headers=['*'],
)

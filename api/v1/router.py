from fastapi import APIRouter

from api.v1.airports import router as airports_router
from api.v1.availabilities import router as availabilities_router
from api.v1.destinations import router as destinations_router
from api.v1.fares import router as fares_router

router = APIRouter()
router.include_router(airports_router, prefix='/airports', tags=['airports'])
router.include_router(availabilities_router, prefix='/availabilities', tags=['availabilities'])
router.include_router(destinations_router, prefix='/destinations', tags=['destinations'])
router.include_router(fares_router, prefix='/fares', tags=['fares'])

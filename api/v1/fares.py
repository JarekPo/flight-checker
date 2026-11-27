from fastapi import APIRouter

from services.fares import get_fares, get_routes

router = APIRouter()


@router.get('')
async def fares(origin: str, destination: str, month: str):
    return await get_fares(origin, destination, month)


@router.get('/routes')
async def routes():
    return await get_routes()

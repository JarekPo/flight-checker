from fastapi import APIRouter

from services.airports import get_active_airports, get_all_airports

router = APIRouter()


@router.get('')
def all_airports():
    return get_all_airports()


@router.get('/active')
def active_airports():
    return get_active_airports()

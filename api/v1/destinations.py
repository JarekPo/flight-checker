from fastapi import APIRouter

router = APIRouter()


@router.get('')
async def get_destinations(airport_code: str):
    return {'airport_code': airport_code, 'destinations': ['JFK', 'LAX', 'ORD']}

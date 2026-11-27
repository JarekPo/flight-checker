from fastapi import APIRouter

router = APIRouter()


@router.get('')
async def get_availabilities(airport_code: str):
    return {'airport_code': airport_code, 'availabilities': []}

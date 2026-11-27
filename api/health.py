from fastapi import APIRouter

from services.health import get_health, get_readiness

router = APIRouter()


@router.get('', tags=['health'])
async def health():
    return get_health()


@router.get('/ready', tags=['health'])
async def readiness() -> dict[str, str]:
    return get_readiness()

from fastapi import APIRouter

router = APIRouter(tags=['Healthcheck'])

@router.get('/health')
async def healthcheck():
    return {
        'status': 'ok',
    }
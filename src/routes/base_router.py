from fastapi  import FastAPI, APIRouter, Depends
from core.config import Settings, get_settings

base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)


@base_router.get("/")
async def home(app_settings:Settings = Depends(get_settings)):
    return {
        "App-Name": app_settings.APP_NAME,
        "App-Version": app_settings.APP_VERSION
    }




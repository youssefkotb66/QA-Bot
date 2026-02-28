from fastapi import FastAPI, APIRouter, Depends, UploadFile, status
from core.config import Settings, get_settings
from controllers.DataController import DataController
from fastapi.responses import JSONResponse

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1"],
)

@data_router.post("/upload/{project_id}")
async def upload_file(project_id: str, file: UploadFile,
                      app_settings:Settings = Depends(get_settings)):
    data_controller = DataController()

    is_valid, validation_response = await data_controller.upload_file(file, project_id, app_settings.FILE_CHUNK_SIZE)


    if (not is_valid):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": validation_response}
        )
    

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": validation_response}
    )



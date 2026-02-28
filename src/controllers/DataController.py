import aiofiles

from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseEnum
from .ProjectController import ProjectController
from models import ResponseEnum
import os

class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def validate_file(self, file: UploadFile):

        if (file.content_type not in self.settings.FILE_ALLOWED_EXTENSIONS):
            return False, ResponseEnum.FILE_TYPE_NOT_SUPPORTED.value
        
        if (file.size > self.settings.FILE_MAX_SIZE):
            return False, ResponseEnum.FILE_SIZE_EXCEEDED.value
        
        return True, ResponseEnum.FILE_VALIDATED_SUCCESS.value
    
    
    async def save_file(self, file: UploadFile, project_id: str, chunk_size: int):
        project_path = ProjectController().get_project_path(project_id)

        file_path = os.path.join(project_path, file.filename)
    
        try:
            async with aiofiles.open(file_path, "wb") as f:
                while chunk := await file.read(chunk_size):
                    await f.write(chunk)
        except Exception as e:
            return False, ResponseEnum.FILE_UPLOAD_FAILED.value

        return True, ResponseEnum.FILE_UPLOAD_SUCCESS.value
    

    async def upload_file(self, file: UploadFile, project_id: str, chunk_size: int):

        is_valid, validation_response = self.validate_file(file)

        if (not is_valid):
            return False, validation_response
    
        is_saved, save_response = await self.save_file(file, project_id, chunk_size)
        return is_saved, save_response
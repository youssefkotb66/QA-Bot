from .BaseController import BaseController
import os
import random
import string

class ProjectController(BaseController):

    def __init__(self):
        super().__init__()
        self.base_dir = os.path.dirname( os.path.dirname(__file__) )
       
        self.files_dir = os.path.join(
            self.base_dir,
            "assets/files"
        )


    def generate_random_string(self, length: int=12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    

    def get_project_path(self, project_id: str):
        project_path = os.path.join(
            self.files_dir,
            project_id
        )

        if not os.path.exists(project_path):
           os.makedirs(project_path)
        
        return project_path
    
import fastapi
from services.info_service import InfoService


class InfoController:

    def __init__(self, app: fastapi.FastAPI, service: InfoService):
        self.app = app
        self.service = service 


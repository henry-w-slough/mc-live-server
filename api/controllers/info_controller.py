import fastapi
from services.info_service import InfoService
from models.server_properties import ServerProperties


class InfoController:

    def __init__(self, app: fastapi.FastAPI, service: InfoService):
        
        self.service = service
        app.add_api_route("/properties", self.get_server_properties, methods=["GET"])


    async def get_server_properties(self) -> ServerProperties:

        return await self.service.get_server_properties()

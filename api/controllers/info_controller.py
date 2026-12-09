import fastapi
from services.info_service import InfoService
from models.server_properties import ServerProperties
from models.responses.server_properties_response import ServerPropertiesResponse


class InfoController:

    def __init__(self, app: fastapi.FastAPI, service: InfoService):
        
        self.service = service
        app.add_api_route("/properties", self.get_server_properties, methods=["GET"])
        app.add_api_route("/authentication", self.check_authentication, methods=["GET"])


    async def check_authentication(self) -> fastapi.Response:
        return fastapi.Response(status_code=204)


    async def get_server_properties(self) -> ServerPropertiesResponse:

        properties = await self.service.get_server_properties()
        
        return ServerPropertiesResponse(
            level_seed = properties.level_seed,
            gamemode = properties.gamemode,
            motd = properties.motd,
            max_players = properties.max_players
        )

from repositories.info_repository import InfoRepository
from models.container_properties import ContainerProperties
from models.server_properties import ServerProperties


class InfoService:

    def __init__(self, repository: InfoRepository):
        self.repository = repository


    async def get_container_properties(self) -> ContainerProperties:

        return await self.repository.get_container_properties()


    async def get_server_properties(self) -> ServerProperties:

        return await self.repository.get_server_properties()
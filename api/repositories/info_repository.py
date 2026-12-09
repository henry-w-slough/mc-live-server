import docker
from models.container_properties import ContainerProperties
from models.server_properties import ServerProperties
import tarfile
import io


class InfoRepository:

    def __init__(self, docker_client: docker.DockerClient, minecraft_container_name: str):

        self._docker_client = docker_client
        self._minecraft_container_name = minecraft_container_name


    async def get_container_properties(self) -> ContainerProperties:

        container = self._docker_client.containers.get(self._minecraft_container_name)
        attributes = container.attrs

        return ContainerProperties(
            id=attributes["Id"],
            name=attributes["Name"].lstrip("/"),
            image=attributes["Config"]["Image"],
            created=attributes["Created"],
            status=attributes["State"]["Status"],
        )


    async def get_server_properties(self) -> ServerProperties:

        container = self._docker_client.containers.get(self._minecraft_container_name)

        #getting server.properties as a docker-returned tar file
        bits, _ = container.get_archive("/data/server.properties")

        with tarfile.open(fileobj=io.BytesIO(b"".join(bits))) as tar:
            properties_file = tar.extractfile("server.properties")

            if properties_file is None:
                raise FileNotFoundError("The requested server did not contain a server.properties.")

            #getting the properties separated by '=' indicator
            properties_text = {}
            for line in properties_file.read().decode().splitlines():
                if "=" in line:
                    key, value = line.split("=", 1)
                    properties_text[key] = value

        #if I ever need to reference properties through keys again,
        #Ill just seperate it into a class-level dict so it doesn't get uncontrollable
        return ServerProperties(
            level_seed = properties_text["level-seed"],
            gamemode = properties_text["gamemode"],
            motd = properties_text["motd"],
            max_players = int(properties_text["max-players"])
        )
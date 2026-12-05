import docker

from models.server_properties import ServerProperties



class InfoRepository:

    def __init__(self, docker_client: docker.DockerClient, minecraft_container_name: str):

        self._docker_client = docker_client

        self._minecraft_container_name = minecraft_container_name


    def get_server_properties(self) -> ServerProperties:

        container = self._docker_client.containers.get(self._minecraft_container_name)
        status_attrs = container.attrs["Status"]
        config_attrs = container.attrs["Config"]
        name: str = "No name found for the Minecraft docker container."

        if container.name:
            name = container.name

        return ServerProperties(
            name = name,
            status = status_attrs[""]
        )
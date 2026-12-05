import docker

from models.server_properties import ServerProperties



class InfoRepository:

    def __init__(self, docker_client: docker.DockerClient, minecraft_container_name: str):

        self._docker_client = docker_client
        self._minecraft_container_name = minecraft_container_name


    def get_server_properties(self) -> ServerProperties:

        container = self._docker_client.containers.get(self._minecraft_container_name)

        #env is just the specified features of the server on definition of the container
        env = dict(
            item.split("=", 1)
            for item in container.attrs["Config"]["Env"]
            if "=" in item
        )

        max_players = env.get("MAX_PLAYERS")

        return ServerProperties(
            version = env.get("VERSION"),
            motd = env.get("MOTD"),
            max_players = int(max_players) if max_players else None,
            difficulty = env.get("DIFFICULTY"),
            mode = env.get("MODE"),
        )
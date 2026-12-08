from pydantic import BaseModel


class ServerPropertiesResponse(BaseModel):

    level_seed: str
    gamemode: str
    motd: str
    max_players: int
from pydantic import BaseModel


class ServerProperties(BaseModel):

    level_seed: str
    gamemode: str
    motd: str
    max_players: int



